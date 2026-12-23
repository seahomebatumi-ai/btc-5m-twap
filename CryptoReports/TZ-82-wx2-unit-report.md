# TZ-82 report — WX2's unit: Polymarket's lowest-temperature markets bought live by the stations' own reports, ten shares a purchase — **WX2 RUNS**

**For the Boss, first:**
1. **WX2 runs** on the Kalshi host since **2026-12-23 07:04:42 UTC** (`since=1798009482`, 11:04 in Batumi), from the bot's own wallet, which held **47.738288 pUSD** (`47,74`) at G-READY, before the prove's one purchase; KM1 and GF1 run on beside it, the same processes before and after.
2. **Its first twenty minutes:** `G-LIVE PASS: 5 of 5` — `1066` reads of the books, `0.1` s at the median, no error, no stop, no hold; by the rule one purchase filled, `10.037308` shares for `2.51` pUSD, and one order that met nothing.
3. **Your next action:** none — «Auto redeem your wins» reads on. Watch WX2's chat: results at 10:00, 16:00 and 22:00 Batumi, «Статус» and «Сделки» on your ask, «Стоп» stops it. Then send `DONE TZ-82` to the Architect; pull request #81 waits for his verdict.

**Canonical filename:** `TZ-82-wx2-unit-report.md`, from the TZ's `TZ-82-wx2-unit.md`. **Executed** 2026-12-23 from 06:27 UTC on the capture host and the Kalshi host, by the model the TZ names, as this session's own record gives it at its start; the host's Claude Code reads `2.1.332`, under the `2.1.354` the TZ's header states for that model (§6 item 1). Every figure is quoted from a line the unit, the instrument or a block printed.

## 0. Fingerprint

**Map revision read:** `2026-12-23-a`. **Anchors read from map §0:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3` — each the TZ's.

```
[2026-12-23T06:27:59Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-23T06:27:59Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-23T06:27:59Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-23T06:27:59Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-23T06:27:59Z] SYSTEM-MAP.md 1382 lines 623787 bytes sha256 d74ceb2da62bbe8d152a345f4469cb05bd6d54bc77feecd81e67b6fe8356635e
[2026-12-23T06:27:59Z] FINGERPRINT PASS: revision 2026-12-23-a; anchors 6 of 6, 4 re-derived; rows 110: frozen 107 of 107 equal, tracked 2, reported 1
[2026-12-23T06:27:59Z] PEAK 30912512 bytes; refused by the hook 0; exit 0
```

**Every row of map §0's table**, `110`, as `I0 fingerprint` printed it at `main` `eed9881`:

| path | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,382 | 623,787 | `d74ceb2da62bbe8d152a345f4469cb05bd6d54bc77feecd81e67b6fe8356635e` | reported |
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
| `engine/gf1-bot.py` | 2,086 | 125,219 | `00eae5c8e13a52d0e2d7ca15dbc62d3812e0621e66b687644f4381cb620523cc` | frozen equal |
| `engine/kalshi-attest.py` | 409 | 18,997 | `2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1` | frozen equal |
| `research/tz64-km1-unit.py` | 1,027 | 57,219 | `eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0` | frozen equal |
| `research/tz71a-km1-v2.py` | 1,046 | 58,211 | `eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110` | frozen equal |
| `research/tz72-km1-v3.py` | 1,063 | 59,536 | `3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34` | frozen equal |
| `deploy/systemd/km1-bot.service` | 32 | 1,329 | `4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6` | frozen equal |
| `deploy/systemd/gf1-bot.service` | 33 | 1,402 | `013eac0d1d4d5414a214c76fc683aba33f9bdac0f97ce3ecc98dc0ad5b77d1e2` | frozen equal |
| `deploy/systemd/wx1-paper.service` | 30 | 1,116 | `7c4b8fd8b1d17d4f8d7a9c2dd9f5e8d8075552c2c34bbbdd1f1f6d65a3a05f3a` | frozen equal |
| `deploy/systemd/kalshi-attest.service` | 24 | 1,069 | `068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642` | frozen equal |
| `deploy/systemd/kalshi-attest.timer` | 14 | 447 | `64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367` | frozen equal |
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` | frozen equal |
| `advisor/adv3.py` | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` | frozen equal |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` | frozen equal |
| `advisor/selftest-adv3.py` | 256 | 19,111 | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` | frozen equal |
| `.gitignore` | 5 | 252 | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` | tracked |

## 1. Input

Read: the TZ and the map on `main` at `eed9881`; the seven committed files copied into `engine/` and the three beside them, by §0.1's script; on the Kalshi host the `35` wheels, `14427952` bytes, from `files.pythonhosted.org`, each kept at its size and SHA-256. The run publishes no dataset and **nothing was re-collected**. No file of the credentials, of WX2's record or of another unit's was printed.

§0.0 (`logs/00-ready.log`) and §0.1 (`logs/01-stage.log`):

```
ready=1 ; map ['2026-12-23-a']; 8264491008 bytes free on /var/lib, 5661691000 needed; MemAvailable 170094592, 157499106 needed; 2026-12-23T06:27:50Z
```

```
/root/tz82-work/stage/b-deploy.sh 104 5666 82e52e69b916fba35b9943e04872e2ff4e292327aaadd3c6efc593b4abbe7bd9
/root/tz82-work/stage/b-env.sh 90 5317 8650f569436520b49b6fe63b586cf073c02310fd99b1d61e1e01ff1bd1eac645
/root/tz82-work/stage/b-owner.sh 8 936 cefa421cda4122728e566e13e1d59442b994b47321c51518ebd0d0a4ef6a8561
/root/tz82-work/stage/deploy/systemd/wx2-bot.service 33 1444 38ccb99fd50da0245fbc7ecd182c06f353b208092e33fa7f21e79a865702f1ad
/root/tz82-work/stage/engine/k2-bot.py 3012 160168 bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906
/root/tz82-work/stage/engine/km1-bot.py 4127 249043 184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2
/root/tz82-work/stage/engine/l1-bot.py 3656 188968 98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214
/root/tz82-work/stage/engine/tz53-l1-account.py 3324 188378 e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94
/root/tz82-work/stage/engine/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07
/root/tz82-work/stage/engine/wx1-model.txt 390 47185 73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e
/root/tz82-work/stage/engine/wx1-paper.py 1609 88672 1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578
/root/tz82-work/stage/engine/wx2-bot.py 2648 157419 14b3fedb541ac25b5437141f4a00b64d9eb589c7c9cadf54cc3c8d8426faae6f
/root/tz82-work/stage/engine/wx2-bot.service 33 1444 38ccb99fd50da0245fbc7ecd182c06f353b208092e33fa7f21e79a865702f1ad
/root/tz82-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz82-work/stage/research/tz72-km1-v3.py 1063 59536 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34
/root/tz82-work/stage/research/tz79-gf1-unit.py 209 9191 83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9
/root/tz82-work/stage/research/tz82-wx2-unit.py 61 2950 0119bd0bd6d405bf6af9704fbe1ed3ab57b3328cc2e1f399479709c5da026b2e
```


**The run's logs**, cited below by name; each, and the scripts beside them, kept in the capture host's forensic store as `tz82-work--<path with / as -->`:

| file | lines | bytes | SHA-256 |
|---|---|---|---|
| `logs/00-ready.log` | 1 | 149 | `03bbf3603250e64edea406d989bf5f156ed416da407f4f3cfb60c2ee9bd21dcf` |
| `logs/01-selftest.log` | 18 | 1,885 | `0e64a25b45e30f03f477f2afc538b74d5706c0e50052494de3928b870374ec4d` |
| `logs/01-stage.log` | 17 | 2,007 | `9c73f0bca65b83ec43dfe510cb399c39f5a83c76c2d667d740103e34127ce718` |
| `logs/02-fingerprint.log` | 117 | 20,301 | `7e4817c9b13231f9e67b9c318868796d96b3f10a36033c5971070b97cbffbbdb` |
| `logs/03-host-gate.log` | 41 | 1,222 | `d382208435d2647526e4c4f5b3f07088ab74ff22c6cc8bcdc0bb5c3feb6c554a` |
| `logs/05-number.log` | 3 | 301 | `4e3932542dbe73afd40ac0e2b24455340a98b801ee60f1e43eca4df9c4431d91` |
| `logs/05-refs.log` | 1 | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/06-access.log` | 57 | 2,725 | `cdf67266f9f93d2588a267d4da0a1011e4a4172da2f35b828a08145ac7362dab` |
| `logs/06-logins.log` | 705 | 93,222 | `be9efb8d2cb957d8fc8a463d7fe48a8fcb253a1b81ead8fd42d454bd063dfee6` |
| `logs/06-studio.log` | 30 | 3,955 | `0b101e1dc1bbcc883d5073d2eef4a831708afffd28bc3cb28c21e2cae5849c0f` |
| `logs/31-branch.log` | 37 | 1,911 | `5619352935be04316c290928d178877365b3553ed803cd234ca1c6e2ad35d987` |
| `logs/31-pr.log` | 2 | 66 | `eeb19eda742e8d3e3ff5097371903518fe6d6c0584dfeb6e7a8d2d9bdee86ffb` |
| `logs/32-env.log` | 183 | 14,991 | `09631d87d9e2500d9f14254c1e0efeeb5498e53fe12967ad94e1ce3705148e7c` |
| `logs/32-start.log` | 3 | 137 | `c117c79c436e13e174f9996319aa31eb25bd37d13fb50eaac0165ac4ed250673` |
| `logs/33-owner.log` | 11 | 924 | `de632c597a5b92c358ebcf039c957343c160dd849a6b9f325a6eef25c2825720` |
| `logs/33-wait.log` | 2 | 75 | `5267d38602b68cff926e206bc921a65d6509f47b92e071bc0a588ff6374b4f2c` |
| `logs/34-deploy.log` | 68 | 6,327 | `c070885a4271ca5a08492f955d2dcf42370feb3a2ebe213b2163dc355c2d7efd` |
| `logs/34-start.log` | 3 | 140 | `760943056fb06bf22d7258f7274ff0ecd31286c2a0727e40062602b92e0e957b` |
| `logs/35-reclaim-scratch.log` | 6 | 539 | `ea68fef2bc229f17523ed1d06b72caf33a1a46ace38736f37f83666e387cd5c7` |
| `logs/35-scratch.log` | 20 | 2,198 | `ab8f6caaecbdd22780465e045d9b820dcc8a72bee0a35383fc02bf9f59c19463` |
| `logs/36-live.log` | 44 | 5,754 | `745f84bdadf7004f73051e531a2849ef24c0c86ded12ef0e75a28186e3b93618` |
| `logs/37-host.log` | 33 | 691 | `c3af11373189e04d7f462ad15b7b18ca1e0459d3c801e46d05ec95f75cf61a33` |
| `logs/37-print.log` | 3 | 89 | `08c3d2549a293e729f8a1810451507cbb74b8e45001f33d600c12a7008e4e65d` |
| `logs/37-refs.log` | 1 | 67 | `afbc7a17971636b96a9778f47df153eb50ccf742b8a9fc06924c78abcaa7eb03` |
| `logs/9-kalshi.log` | 1 | 24 | `48810d49a7e5cc9cc2ccd5b5638462b1c0cce7ad0c96fe3aa4495aaee6827aee` |
| `logs/9-tmux.log` | 3 | 56 | `641d31e3c4656dd17ddacf01045a217c84515af312c958157bd543707da838f0` |

`logs/32-env.log`, `33-owner.log` and `34-deploy.log` equal `40-env.log`, `50-owner.log` and `60-deploy.log` on the Kalshi host by SHA-256, read there before that host's tree was removed.

## 2. Measurements

### 2.1 §0.3 — the capture host (`logs/03-host-gate.log`)

```
Wed Dec 23 06:28:00 AM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     170604 kB
SwapTotal:       3174396 kB
SwapFree:        2403040 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8262942720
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
4009
1
tmux 3.4
btc-l1 socket exit=1
/root/btc-5m-twap       eed9881 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/7f5b4bea-73f5-5b2f-add0-955fe5fc2f58/scratchpad
total 36
drwx------  7 root root  4096 Dec 23 06:26 .
drwx------ 57 root root 12288 Dec 23 06:26 ..
drwx------  3 root root  4096 Dec 23 06:26 0807cce8-6592-48c9-abe4-89f994f63a27
drwx------  5 root root  4096 Dec 22 21:44 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7
drwx------  5 root root  4096 Dec 23 06:26 7f5b4bea-73f5-5b2f-add0-955fe5fc2f58
drwx------  3 root root  4096 Dec 21 21:30 82ce2cfe-ef6b-4607-b58f-46c5e471d556
drwx------  3 root root  4096 Dec 23 06:24 918ac4e6-65df-4fcd-ad37-bde4653a8f3f
```

### 2.2 §0.6 — the Kalshi host (`logs/06-access.log`, whole)

```
access exit=0
256 SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II btc-5m-twap executor, capture host to kalshi host (ED25519)
# Host kalshi-host found: line 9 
kalshi-host ED25519 SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI
# Host kalshi-host found: line 10 
kalshi-host RSA SHA256:WYqdFYGglAlX5Nqh2MiEQ+Q8Lc7q/JmgQpH6OZ2D5ek
# Host kalshi-host found: line 11 
kalshi-host ECDSA SHA256:SRLxTT3E4WSu/hoIbcjLo50SKEvxdcTMWyo4vGMxMr8
vultr
root
/root/tz82-work exit=1
/root/wx2-env exit=1
/root/wx2-bot-svc exit=1
/var/lib/wx2-bot exit=1
/etc/wx2-bot exit=1
/etc/systemd/system/wx2-bot.service exit=1
/usr/bin/curl
/usr/bin/file
/usr/bin/systemd-run
tools exit=0
184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2  /root/km1-bot-svc/km1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  /root/km1-bot-svc/k2-bot.py
00eae5c8e13a52d0e2d7ca15dbc62d3812e0621e66b687644f4381cb620523cc  /root/gf1-bot-svc/gf1-bot.py
MainPID=1583591
NRestarts=0
Id=km1-bot.service
ActiveState=active
UnitFileState=enabled

MainPID=1943428
NRestarts=0
Id=gf1-bot.service
ActiveState=active
UnitFileState=enabled
mkdir exit=0
copy exit=0
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  engine/k2-bot.py
184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2  engine/km1-bot.py
98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214  engine/l1-bot.py
e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94  engine/tz53-l1-account.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  engine/tz58-kalshi-host.py
73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e  engine/wx1-model.txt
1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578  engine/wx1-paper.py
14b3fedb541ac25b5437141f4a00b64d9eb589c7c9cadf54cc3c8d8426faae6f  engine/wx2-bot.py
38ccb99fd50da0245fbc7ecd182c06f353b208092e33fa7f21e79a865702f1ad  engine/wx2-bot.service
8650f569436520b49b6fe63b586cf073c02310fd99b1d61e1e01ff1bd1eac645  b-env.sh
82e52e69b916fba35b9943e04872e2ff4e292327aaadd3c6efc593b4abbe7bd9  b-deploy.sh
0119bd0bd6d405bf6af9704fbe1ed3ab57b3328cc2e1f399479709c5da026b2e  tz82-wx2-unit.py
83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9  tz79-gf1-unit.py
3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34  tz72-km1-v3.py
[2026-12-23T06:28:14Z] KH1 Ubuntu 24.04 PASS
[2026-12-23T06:28:14Z] KH2 Python 3.12 PASS
[2026-12-23T06:28:14Z] KH3 not the capture host PASS
[2026-12-23T06:28:14Z] KH4 not the live host in Sofia PASS
[2026-12-23T06:28:14Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-12-23T06:28:14Z] KH PASS: 5 of 5
KH exit=0
```

G-LOGINS (`logs/06-logins.log`: `L1` to `L5`, the `ACCOUNT` lines, the last two alone):

```
[2026-12-23T06:28:27Z] ACCOUNT linuxuser can log in; authorized keys none
[2026-12-23T06:28:27Z] ACCOUNT root can log in; authorized keys ['SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II']
[2026-12-23T06:28:27Z] L1 the journal holds this boot from its first minute PASS
[2026-12-23T06:28:27Z] L2 every acceptance root's from the capture host, by the Executor's key or B-ACCESS's password, or the Boss's own at 15:07:03 PASS
[2026-12-23T06:28:27Z] L3 wtmp read, every network session of this boot from the capture host or the Boss's own login PASS
[2026-12-23T06:28:27Z] L4 root's one authorized key the Executor's PASS
[2026-12-23T06:28:27Z] L5 no other account holds a key PASS
logins exit=0
sessions of another address but the Boss's own of 2026-11-28: 0
```

The host read (`logs/06-studio.log`, whole):

```
[2026-12-23T06:28:21Z] SELFTEST PASS: 4 checks
[2026-12-23T06:28:21Z] PEAK 22282240 bytes; refused by the hook 0; exit 0
[2026-12-23T06:28:22Z] HOST `/`: 24566575104 bytes, 7308230656 available
[2026-12-23T06:28:22Z] HOST memory: MemTotal=1002115072 MemAvailable=370364416 SwapTotal=2516578304 SwapFree=2032644096
[2026-12-23T06:28:22Z] HOST km1-bot.service: MainPID=1583591 NRestarts=0 MemoryPeak=184991744 ActiveState=active UnitFileState=enabled
[2026-12-23T06:28:22Z] HOST gf1-bot.service: MainPID=1943428 NRestarts=0 MemoryPeak=46628864 ActiveState=active UnitFileState=enabled
[2026-12-23T06:28:22Z] HOST k2-bot.service: MainPID=0 NRestarts=0 MemoryPeak=0 ActiveState=failed UnitFileState=disabled
[2026-12-23T06:28:22Z] HOST kalshi-attest.timer: ActiveState=active UnitFileState=enabled
[2026-12-23T06:28:22Z] HOST wx2-bot.service: MainPID=0 NRestarts=0 MemoryPeak=[not set] ActiveState=inactive UnitFileState=
[2026-12-23T06:28:22Z] STUDIO installed True: studio-* users 8; units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']; trees ['/srv/studio', '/etc/studio', '/var/lib/studio', '/usr/local/libexec/studio']; Docker True
[2026-12-23T06:28:22Z] STUDIO PASS (1) studio-app.slice's limits, each at or under item 233's: MemoryHigh=419430400 MemoryMax=471859200 MemorySwapMax=1610612736 CPUWeight=20 IOWeight=20
[2026-12-23T06:28:22Z] STUDIO PASS (1) Docker and containerd in it: containerd.service=studio-app.slice docker.service=studio-app.slice
[2026-12-23T06:28:22Z] STUDIO FAIL (2) Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio
[2026-12-23T06:28:22Z] STUDIO PASS (2) / keeps 6 GB: 7308230656 bytes available
[2026-12-23T06:28:22Z] STUDIO PASS (4) no studio-* user in docker: docker: 
[2026-12-23T06:28:22Z] STUDIO PASS (4) Docker's socket root:docker 0660: [432, 0, 'docker']
[2026-12-23T06:28:22Z] STUDIO PASS (4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount outside the studio's paths: 3 containers
[2026-12-23T06:28:22Z] STUDIO PASS (4) one container published, on 80 and 443 alone: studio-caddy-1:[80, 443]
[2026-12-23T06:28:22Z] STUDIO PASS (4) listening beyond loopback: 22, 80 and 443 alone: ports [22, 80, 443]
[2026-12-23T06:28:22Z] STUDIO PASS (5) studio-* users: system, nologin, no SSH key, no sudo: users 8; breaching []; sudoers naming them []
[2026-12-23T06:28:22Z] STUDIO PASS (6) no apt upgrade since 2026-11-28: 78 commands, upgrades []
[2026-12-23T06:28:22Z] STUDIO PASS (6) nothing pip-installed into the system Python: 0 entries []
[2026-12-23T06:28:22Z] STUDIO PASS (7) our drop-ins and K2's unit file byte for byte: 00-btc-5m-twap.conf equal zz-btc-5m-twap-limits.conf equal zz-btc-5m-twap-swap.conf equal k2-bot.service equal
[2026-12-23T06:28:22Z] STUDIO PASS (7) the swap and vm.swappiness: ['/swapfile', 2516582400, True] swappiness 10
[2026-12-23T06:28:22Z] STUDIO PASS (7) time synchronized, the automatic reboot unset: synchronized True, automatic reboot []
[2026-12-23T06:28:22Z] STUDIO read, not judged: boot 2026-11-28T13:23:40Z; uninstall []; the studio's units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']
[2026-12-23T06:28:22Z] G-STUDIO FAIL: 14 of 15 conditions hold - reported to the Boss, not a gate of this run (TZ-72 section 0.6)
[2026-12-23T06:28:22Z] STUDIO READ: a report, which the run goes on past; TZ-72's reader ended 4
[2026-12-23T06:28:22Z] PEAK 22413312 bytes; refused by the hook 0; exit 0
studio exit=0
```

### 2.3 B-ENV (`logs/32-start.log` and `logs/32-env.log`, whole)

The FAIL lines between `G-ENV PASS` and `SELFTEST PASS` are the self-test's own scenes over its stand-ins, no reading of the venue.

```
Wed Dec 23 06:28:55 AM UTC 2026
Running as unit: tz82-env-1798007335.service; invocation ID: 978597f00c1d40ef85a183b13eeaccd0
run exit=0
```

```
2026-12-23T06:28:55.724Z B-ENV BEGIN pid 2608834
wx2-bot.py: OK
wx1-paper.py: OK
wx1-model.txt: OK
l1-bot.py: OK
tz53-l1-account.py: OK
k2-bot.py: OK
km1-bot.py: OK
tz58-kalshi-host.py: OK
wx2-bot.service: OK
[2026-12-23T06:28:56Z] KH1 Ubuntu 24.04 PASS
[2026-12-23T06:28:56Z] KH2 Python 3.12 PASS
[2026-12-23T06:28:56Z] KH3 not the capture host PASS
[2026-12-23T06:28:56Z] KH4 not the live host in Sofia PASS
[2026-12-23T06:28:56Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-12-23T06:28:56Z] KH PASS: 5 of 5
2026-12-23T06:29:01.378Z B-ENV 35 wheels, 14427952 bytes
[2026-12-23T06:29:10Z] E1 the interpreter of /root/wx2-env PASS
[2026-12-23T06:29:10Z] E2 34 distributions at their pins: missing [], extra [], another version [] PASS
[2026-12-23T06:29:10Z] E3 1366 files at their RECORDs' hashes: absent 0, another hash 0 PASS
[2026-12-23T06:29:10Z] E4 the client 0.24.0, its contracts, hosts and terms this file's PASS
[2026-12-23T06:29:10Z] G-ENV PASS: 4 of 4
2026-12-23T06:29:10.236Z B-ENV G-ENV PASS: 55487978 bytes
[2026-12-23T06:29:12Z] G-KEY PASS: made; file mode 0600 uid 0 bytes 67
[2026-12-23T06:29:12Z] OWNER the token and the chat in place: file mode 0600 uid 0 bytes 46; file mode 0600 uid 0 bytes 7
[2026-12-23T06:29:12Z] OWNER authorize: refused: invalid api key; the relayer key and its address forgotten
[2026-12-23T06:29:12Z] G-AUTH authorize FAIL: no signature of the owner's
[2026-12-23T06:29:12Z] OWNER the token and the chat in place: file mode 0600 uid 0 bytes 46; file mode 0600 uid 0 bytes 7
[2026-12-23T06:29:12Z] OWNER authorize: refused: BLOCKED: the owner's Deposit Wallet is not deployed; the relayer key and its address forgotten
[2026-12-23T06:29:12Z] G-AUTH authorize FAIL: no signature of the owner's
[2026-12-23T06:29:12Z] OWNER the token and the chat in place: file mode 0600 uid 0 bytes 46; file mode 0600 uid 0 bytes 7
[2026-12-23T06:29:12Z] OWNER authorize: the owner's Deposit Wallet derived (beacon) and deployed; the addresses withheld
[2026-12-23T06:29:12Z] OWNER authorize link 1: the owner's signature, recovered to the owner under the client's own typed data
[2026-12-23T06:29:12Z] OWNER authorize: refused: deadline too soon; another link
[2026-12-23T06:29:12Z] OWNER authorize: the owner's Deposit Wallet derived (beacon) and deployed; the addresses withheld
[2026-12-23T06:29:12Z] OWNER authorize link 1: the owner's signature, recovered to the owner under the client's own typed data
[2026-12-23T06:29:12Z] OWNER authorize: the relayer accepted the request, status SUBMITTED
[2026-12-23T06:29:12Z] OWNER authorize: the relayer's transaction confirmed
[2026-12-23T06:29:12Z] KEY read 1: the session key lists the wallet's orders - 0 on the first page
[2026-12-23T06:29:12Z] G-AUTH authorize PASS: the key acts for the wallet; the relayer key absent
[2026-12-23T06:29:12Z] KEY read 1: the session key lists the wallet's orders - 0 on the first page
[2026-12-23T06:29:12Z] OWNER the token and the chat in place: file mode 0600 uid 0 bytes 46; file mode 0600 uid 0 bytes 7
[2026-12-23T06:29:13Z] G-AUTH authorize PASS: kept - the key acts for the wallet; nothing signed
[2026-12-23T06:29:13Z] CHILD 0 0
[2026-12-23T06:29:13Z] OWNER revoke: the typed address is not the account's owner; the relayer key and its address forgotten
[2026-12-23T06:29:13Z] OWNER revoke: the owner's Deposit Wallet derived (beacon) and deployed; the addresses withheld
[2026-12-23T06:29:13Z] OWNER revoke link 1: the owner's signature, recovered to the owner under the client's own typed data
[2026-12-23T06:29:13Z] OWNER revoke: the relayer accepted the request, status PENDING
[2026-12-23T06:29:13Z] OWNER revoke: the relayer's transaction confirmed
[2026-12-23T06:29:13Z] KEY read 1: refused, status 401: Unauthorized/Invalid api key
[2026-12-23T06:29:13Z] G-AUTH revoke PASS: the key does not act for the wallet; the relayer key absent
[2026-12-23T06:29:13Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:21Z] SERVE exit 0; peak 93622272 bytes; refused 0; lookups 0, requests 402
[2026-12-23T06:29:21Z] SERVE start: 5 orders, 5 bought
[2026-12-23T06:29:33Z] STATUS started 2026-12-24T14:50:00Z; orders {'rule/filled': 8}; settled 8, money +30,33 pUSD; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; hold None; stop None
[2026-12-23T06:29:33Z] SELFTEST day: 30 checks so far, 19.5 s
[2026-12-23T06:29:33Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:34Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:36Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:36Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:38Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:39Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:40Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:41Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:43Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:45Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:46Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:48Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:48Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:50Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:51Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:52Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:52Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:52Z] SERVE start: 1 orders, 0 bought
[2026-12-23T06:29:52Z] SELFTEST orders: 47 checks so far, 19.8 s
[2026-12-23T06:29:53Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:56Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:29:57Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:00Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:02Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:02Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:05Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:06Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:06Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:07Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:08Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:08Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:09Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:10Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:11Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:14Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:18Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:23Z] SERVE start: 1 orders, 1 bought
[2026-12-23T06:30:24Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:24Z] SERVE the stop record stands: GEO at 2026-12-24T16:58:01Z; peak 116166656 bytes; refused 0; lookups 0, requests 2718
[2026-12-23T06:30:25Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:30:27Z] SERVE start: 1 orders, 1 bought
[2026-12-23T06:30:27Z] SERVE the stop record stands: Стоп at 2026-12-24T18:05:03Z; peak 116166656 bytes; refused 0; lookups 0, requests 2793
[2026-12-23T06:30:27Z] CLEARED the stop record Стоп into /tmp/wx2-selftest-2609347/s-button/var/stops/1-stop.json; the chat read past 2 update(s)
[2026-12-23T06:30:27Z] SERVE start: 1 orders, 1 bought
[2026-12-23T06:30:59Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:31:00Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:31:00Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:31:04Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:31:05Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:31:06Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:31:33Z] SERVE start: 0 orders, 0 bought
[2026-12-23T06:31:35Z] SELFTEST states: 73 checks so far, 103.0 s
[2026-12-23T06:31:36Z] SERVE start: 5 orders, 5 bought
[2026-12-23T06:31:37Z] SERVE start: 5 orders, 5 bought
[2026-12-23T06:31:38Z] SERVE start: 74 orders, 74 bought
[2026-12-23T06:31:39Z] SERVE start: 70 orders, 70 bought
[2026-12-23T06:31:40Z] SERVE start: 70 orders, 70 bought
[2026-12-23T06:31:42Z] SELFTEST reading: 86 checks so far, 6.7 s
[2026-12-23T06:31:43Z] ACCOUNT {'country': 'SE', 'session': True, 'closed_only': False, 'cash': 60000000, 'resting': 0, 'allowance': 'max', 'redeemer': True, 'days': 181, 'events': 2, 'bot': True}
[2026-12-23T06:31:43Z] AUTO-REDEEM on: the venue pays a won position by itself
[2026-12-23T06:31:43Z] R1 the venue reads this host's address not blocked: SE PASS
[2026-12-23T06:31:43Z] R2 a Deposit Wallet signed for by the session key, outside closed-only mode PASS
[2026-12-23T06:31:43Z] R3 the key authorized 30 days ahead at least: 181 PASS
[2026-12-23T06:31:43Z] R4 the wallet's pUSD on chain at least 20: 60,00 PASS
[2026-12-23T06:31:43Z] R5 the V2 exchange's pUSD allowance the maximum PASS
[2026-12-23T06:31:43Z] R6 nothing of the key's resting PASS
[2026-12-23T06:31:43Z] R7 at least 10 events tradable: 2 FAIL
[2026-12-23T06:31:43Z] R8 the bot answers, its chat pinned PASS
[2026-12-23T06:31:43Z] G-READY FAIL: 7 of 8
[2026-12-23T06:31:44Z] R1 the venue reads this host's address not blocked: SE PASS
[2026-12-23T06:31:44Z] R2 a Deposit Wallet signed for by the session key, outside closed-only mode PASS
[2026-12-23T06:31:44Z] R3 the key authorized 30 days ahead at least: 180 PASS
[2026-12-23T06:31:44Z] R4 the wallet's pUSD on chain at least 20: 60,00 PASS
[2026-12-23T06:31:44Z] R5 the V2 exchange's pUSD allowance the maximum PASS
[2026-12-23T06:31:44Z] R6 nothing of the key's resting PASS
[2026-12-23T06:31:44Z] R7 at least 2 events tradable: 2 PASS
[2026-12-23T06:31:44Z] R8 the bot answers, its chat pinned PASS
[2026-12-23T06:31:44Z] G-READY PASS: 8 of 8
[2026-12-23T06:31:44Z] ASK the Boss in Telegram: WX2 · проверка кнопки: нажмите «Стоп» здесь в течение 30 минут. Бот запишет остановку, и его запустят снова — уже работать.
[2026-12-23T06:31:44Z] G-TRIP PASS
[2026-12-23T06:31:44Z] G-NONE PASS
[2026-12-23T06:31:44Z] G-BUY PASS
[2026-12-23T06:31:44Z] G-FEE PASS
[2026-12-23T06:31:44Z] G-EYES PASS
[2026-12-23T06:31:44Z] G-STOP PASS
[2026-12-23T06:31:44Z] PROVE record prove-1.json: the round trip {"market": "lowest-temperature-in-london-on-december-24-2026", "placements": [{"outcome": 0, "result": "live", "ms": 13, "words": null}], "seen_reads": 1, "cancel": {"canceled": true, "not_canceled": 0, "words": []}, "gone_reads": 1, "balance": {"before": 60000000, "after": 60000000}, "checks": {"placed live": true, "seen in the wallet's open orders": true, "cancelled by its id": true, "seen gone from them": true, "no fill in its trades": true, "the wallet's pUSD on chain unchanged": true}}
[2026-12-23T06:31:44Z] PROVE a dollar bid nothing meets: {'kind': 'none', 'why': '400 no orders found to match with FAK order. FAK orders are partially filled or killed if no match is found.', 'ms': 8}; markets near a dollar 1; bought {'slug': 'lowest-temperature-in-london-on-december-24-2026', 'limit': 450000, 'usd': 2250000, 'fill': 5000000, 'cost': 2250000, 'ms': 9, 'confirmed': True, 'fee': 12375, 'fee_most': 12375.0}; the eyes {'window': 1, 'odds': 1, 'reads': 180, 'blind': False}; drill 180.0 s; stop None
[2026-12-23T06:31:44Z] G-PROVE PASS
[2026-12-23T06:31:44Z] CLEARED the stop record drill into /tmp/wx2-selftest-2609347/p-good/var/stops/1-drill.json; the chat read past 2 update(s)
[2026-12-23T06:31:45Z] SERVE start: 1 orders, 0 bought
[2026-12-23T06:32:19Z] R1 the venue reads this host's address not blocked: SE PASS
[2026-12-23T06:32:19Z] R2 a Deposit Wallet signed for by the session key, outside closed-only mode PASS
[2026-12-23T06:32:19Z] R3 the key authorized 30 days ahead at least: 180 PASS
[2026-12-23T06:32:19Z] R4 the wallet's pUSD on chain at least 20: 60,00 PASS
[2026-12-23T06:32:19Z] R5 the V2 exchange's pUSD allowance the maximum PASS
[2026-12-23T06:32:19Z] R6 nothing of the key's resting PASS
[2026-12-23T06:32:19Z] R7 at least 2 events tradable: 2 PASS
[2026-12-23T06:32:19Z] R8 the bot answers, its chat pinned PASS
[2026-12-23T06:32:19Z] G-READY PASS: 8 of 8
[2026-12-23T06:32:19Z] ASK the Boss in Telegram: WX2 · проверка кнопки: нажмите «Стоп» здесь в течение 30 минут. Бот запишет остановку, и его запустят снова — уже работать.
[2026-12-23T06:32:19Z] G-TRIP PASS
[2026-12-23T06:32:19Z] G-NONE PASS
[2026-12-23T06:32:19Z] G-BUY PASS
[2026-12-23T06:32:19Z] G-FEE PASS
[2026-12-23T06:32:19Z] G-EYES PASS
[2026-12-23T06:32:19Z] G-STOP FAIL
[2026-12-23T06:32:19Z] PROVE record prove-1.json: the round trip {"market": "lowest-temperature-in-london-on-december-24-2026", "placements": [{"outcome": 0, "result": "live", "ms": 19, "words": null}], "seen_reads": 1, "cancel": {"canceled": true, "not_canceled": 0, "words": []}, "gone_reads": 1, "balance": {"before": 60000000, "after": 60000000}, "checks": {"placed live": true, "seen in the wallet's open orders": true, "cancelled by its id": true, "seen gone from them": true, "no fill in its trades": true, "the wallet's pUSD on chain unchanged": true}}
[2026-12-23T06:32:19Z] PROVE a dollar bid nothing meets: {'kind': 'none', 'why': '400 no orders found to match with FAK order. FAK orders are partially filled or killed if no match is found.', 'ms': 9}; markets near a dollar 1; bought {'slug': 'lowest-temperature-in-london-on-december-24-2026', 'limit': 450000, 'usd': 2250000, 'fill': 5000000, 'cost': 2250000, 'ms': 10, 'confirmed': True, 'fee': 12375, 'fee_most': 12375.0}; the eyes {'window': 1, 'odds': 1, 'reads': 400, 'blind': False}; drill 400.0 s; stop None
[2026-12-23T06:32:19Z] G-PROVE FAIL
[2026-12-23T06:32:20Z] ACCOUNT {'country': 'SE', 'session': True, 'closed_only': False, 'cash': 19000000, 'resting': 0, 'allowance': 5000000, 'redeemer': False, 'days': 181, 'events': 2, 'bot': True}
[2026-12-23T06:32:20Z] AUTO-REDEEM OFF: a won position waits for the Boss's own Claim - Settings, Trading, Auto redeem
[2026-12-23T06:32:20Z] R1 the venue reads this host's address not blocked: SE PASS
[2026-12-23T06:32:20Z] R2 a Deposit Wallet signed for by the session key, outside closed-only mode PASS
[2026-12-23T06:32:20Z] R3 the key authorized 30 days ahead at least: 181 PASS
[2026-12-23T06:32:20Z] R4 the wallet's pUSD on chain at least 20: 19,00 FAIL
[2026-12-23T06:32:20Z] R5 the V2 exchange's pUSD allowance the maximum FAIL
[2026-12-23T06:32:20Z] R6 nothing of the key's resting PASS
[2026-12-23T06:32:20Z] R7 at least 2 events tradable: 2 PASS
[2026-12-23T06:32:20Z] R8 the bot answers, its chat pinned PASS
[2026-12-23T06:32:20Z] G-READY FAIL: 6 of 8
[2026-12-23T06:32:20Z] SELFTEST prove: 94 checks so far, 37.5 s
[2026-12-23T06:32:20Z] SELFTEST PASS: 94 checks; peak 119574528 bytes; refused 0; lookups 0, requests 9544
2026-12-23T06:32:21.423Z B-ENV INSTALL PASS: 9 files in /root/wx2-bot-svc, the unit loaded and disabled
[2026-12-23T06:32:22Z] MemAvailable read 1: 391704576 bytes, floor 179850000
[2026-12-23T06:32:22Z] available on /: 7230214144 bytes, floor 2247483648
[2026-12-23T06:32:22Z] G-KEY PASS: made; file mode 0600 uid 0 bytes 67
2026-12-23T06:32:22.476Z B-ENV END exit=0
```

### 2.4 B-OWNER (`logs/33-wait.log` and `logs/33-owner.log`, whole)

```
Wed Dec 23 06:32:41 AM UTC 2026
runs of B-OWNER ended: 1; the last: exit=0
```

```
2026-12-23T06:50:20.741263717Z
[2026-12-23T06:50:21Z] MemAvailable read 1: 392028160 bytes, floor 179850000
[2026-12-23T06:50:21Z] available on /: 7230038016 bytes, floor 2247483648
[2026-12-23T06:55:29Z] OWNER the token and the chat in place: file mode 0600 uid 0 bytes 47; file mode 0600 uid 0 bytes 10
[2026-12-23T06:58:32Z] OWNER authorize: the owner's Deposit Wallet derived (beacon) and deployed; the addresses withheld
[2026-12-23T07:00:07Z] OWNER authorize link 1: the owner's signature, recovered to the owner under the client's own typed data
[2026-12-23T07:00:07Z] OWNER authorize: the relayer accepted the request, status SUBMITTED
[2026-12-23T07:00:14Z] OWNER authorize: the relayer's transaction confirmed
[2026-12-23T07:00:15Z] KEY read 1: the session key lists the wallet's orders - 0 on the first page
[2026-12-23T07:00:15Z] G-AUTH authorize PASS: the key acts for the wallet; the relayer key absent
exit=0
```

### 2.5 B-DEPLOY (`logs/34-start.log` and `logs/34-deploy.log`, whole)

```
Wed Dec 23 07:00:37 AM UTC 2026
Running as unit: tz82-deploy-1798009238.service; invocation ID: b43974e30f3343f3b79fad9cf60fc563
run exit=0
```

```
2026-12-23T07:00:38.548Z B-DEPLOY BEGIN pid 2627470
wx2-bot.py: OK
wx1-paper.py: OK
wx1-model.txt: OK
l1-bot.py: OK
tz53-l1-account.py: OK
k2-bot.py: OK
km1-bot.py: OK
tz58-kalshi-host.py: OK
wx2-bot.service: OK
[2026-12-23T07:00:39Z] KH1 Ubuntu 24.04 PASS
[2026-12-23T07:00:39Z] KH2 Python 3.12 PASS
[2026-12-23T07:00:39Z] KH3 not the capture host PASS
[2026-12-23T07:00:39Z] KH4 not the live host in Sofia PASS
[2026-12-23T07:00:39Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-12-23T07:00:39Z] KH PASS: 5 of 5
2026-12-23T07:00:39.593Z B-DEPLOY KM1 before: MainPID=1583591 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
2026-12-23T07:00:39.612Z B-DEPLOY GF1 before: MainPID=1943428 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-12-23T07:00:40Z] MemAvailable read 1: 390803456 bytes, floor 179850000
[2026-12-23T07:00:40Z] available on /: 7229943808 bytes, floor 2247483648
[2026-12-23T07:00:47Z] ACCOUNT {'country': 'SE', 'session': True, 'closed_only': False, 'cash': 47738288, 'resting': 0, 'allowance': 'max', 'redeemer': True, 'days': 180, 'events': 67, 'bot': True}
[2026-12-23T07:00:47Z] AUTO-REDEEM on: the venue pays a won position by itself
[2026-12-23T07:00:47Z] R1 the venue reads this host's address not blocked: SE PASS
[2026-12-23T07:00:47Z] R2 a Deposit Wallet signed for by the session key, outside closed-only mode PASS
[2026-12-23T07:00:47Z] R3 the key authorized 30 days ahead at least: 180 PASS
[2026-12-23T07:00:47Z] R4 the wallet's pUSD on chain at least 20: 47,74 PASS
[2026-12-23T07:00:47Z] R5 the V2 exchange's pUSD allowance the maximum PASS
[2026-12-23T07:00:47Z] R6 nothing of the key's resting PASS
[2026-12-23T07:00:47Z] R7 at least 10 events tradable: 67 PASS
[2026-12-23T07:00:47Z] R8 the bot answers, its chat pinned PASS
[2026-12-23T07:00:47Z] G-READY PASS: 8 of 8
2026-12-23T07:00:47.764Z B-DEPLOY G-PROVE: an order placed and cancelled, one purchase of one to three dollars; then the bot asks the Boss in Telegram to press «Стоп»
[2026-12-23T07:00:48Z] MemAvailable read 1: 391516160 bytes, floor 179850000
[2026-12-23T07:00:48Z] available on /: 7229657088 bytes, floor 2247483648
[2026-12-23T07:00:54Z] R1 the venue reads this host's address not blocked: SE PASS
[2026-12-23T07:00:54Z] R2 a Deposit Wallet signed for by the session key, outside closed-only mode PASS
[2026-12-23T07:00:54Z] R3 the key authorized 30 days ahead at least: 180 PASS
[2026-12-23T07:00:54Z] R4 the wallet's pUSD on chain at least 20: 47,74 PASS
[2026-12-23T07:00:54Z] R5 the V2 exchange's pUSD allowance the maximum PASS
[2026-12-23T07:00:54Z] R6 nothing of the key's resting PASS
[2026-12-23T07:00:54Z] R7 at least 10 events tradable: 67 PASS
[2026-12-23T07:00:54Z] R8 the bot answers, its chat pinned PASS
[2026-12-23T07:00:54Z] G-READY PASS: 8 of 8
[2026-12-23T07:01:07Z] ASK the Boss in Telegram: WX2 · проверка кнопки: нажмите «Стоп» здесь в течение 30 минут. Бот запишет остановку, и его запустят снова — уже работать.
[2026-12-23T07:04:09Z] G-TRIP PASS
[2026-12-23T07:04:09Z] G-NONE PASS
[2026-12-23T07:04:09Z] G-BUY PASS
[2026-12-23T07:04:09Z] G-FEE PASS
[2026-12-23T07:04:09Z] G-EYES PASS
[2026-12-23T07:04:09Z] G-STOP PASS
[2026-12-23T07:04:09Z] PROVE record prove-1.json: the round trip {"market": "lowest-temperature-in-warsaw-on-december-23-2026", "placements": [{"outcome": 0, "result": "live", "ms": 376, "words": null}], "seen_reads": 5, "cancel": {"canceled": true, "not_canceled": 0, "words": []}, "gone_reads": 3, "balance": {"before": 47738288, "after": 47738288}, "checks": {"placed live": true, "seen in the wallet's open orders": true, "cancelled by its id": true, "seen gone from them": true, "no fill in its trades": true, "the wallet's pUSD on chain unchanged": true}}
[2026-12-23T07:04:09Z] PROVE a dollar bid nothing meets: {'kind': 'none', 'why': '400 no orders found to match with FAK order. FAK orders are partially filled or killed if no match is found.', 'ms': 126}; markets near a dollar 27; bought {'slug': 'lowest-temperature-in-tokyo-on-december-24-2026', 'limit': 160000, 'usd': 1000000, 'fill': 6250000, 'cost': 1000000, 'ms': 84, 'confirmed': True, 'fee': 8400, 'fee_most': 8400.0}; the eyes {'window': 4, 'odds': 4, 'reads': 139, 'blind': False}; drill 180.8 s; stop None
[2026-12-23T07:04:09Z] G-PROVE PASS
2026-12-23T07:04:39.780Z B-DEPLOY G-HOLD read: MainPID=0 Result=exit-code NRestarts=0 ExecMainStatus=3 ActiveState=failed SubState=failed UnitFileState=disabled 
[2026-12-23T07:04:10Z] SERVE the stop record stands: drill at 2026-12-23T07:04:08Z; peak 63959040 bytes; refused 0; lookups 0, requests 0
2026-12-23T07:04:39.820Z B-DEPLOY G-HOLD PASS
[2026-12-23T07:04:40Z] MemAvailable read 1: 391749632 bytes, floor 179850000
[2026-12-23T07:04:40Z] available on /: 7229423616 bytes, floor 2247483648
[2026-12-23T07:04:42Z] CLEARED the stop record drill into /var/lib/wx2-bot/stops/1-drill.json; the chat read past 0 update(s)
2026-12-23T07:04:42.858Z B-DEPLOY since=1798009482
Created symlink /etc/systemd/system/multi-user.target.wants/wx2-bot.service → /etc/systemd/system/wx2-bot.service.
[2026-12-23T07:05:14Z] UNIT start MainPID=2629106 NRestarts=0 ExecMainStatus=0 MemoryPeak=78884864 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Wed 2026-12-23 07:04:43 UTC
[2026-12-23T07:05:14Z] UNIT FILE /etc/systemd/system/wx2-bot.service byte for byte the service's copy: True
2026-12-23T07:05:14.387Z B-DEPLOY G-UNIT read: MainPID=2629106 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled its stop record: none; its memory.low: 37748736
2026-12-23T07:05:14.506Z B-DEPLOY KM1 after: MainPID=1583591 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
2026-12-23T07:05:14.535Z B-DEPLOY GF1 after: MainPID=1943428 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
2026-12-23T07:05:14.545Z B-DEPLOY G-UNIT PASS: WX2 runs
2026-12-23T07:05:14.552Z B-DEPLOY END exit=0
```

### 2.6 §3.5 — the directories beside this session (`logs/35-scratch.log`, two runs, and `logs/35-reclaim-scratch.log`)

```
[2026-12-23T06:28:58Z] running 2952019 started 2026-12-21T21:30:45Z claude
[2026-12-23T06:28:58Z] running 2952029 started 2026-12-21T21:30:47Z claude
[2026-12-23T06:28:58Z] running 2952038 started 2026-12-21T21:30:48Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-23T06:28:58Z] running 2952064 started 2026-12-21T21:30:50Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-23T06:28:58Z] running 3119755 started 2026-12-23T06:26:39Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-23T06:28:58Z] 0807cce8-6592-48c9-abe4-89f994f63a27 born 2026-12-23T06:26:39Z: live, process [3119755]
[2026-12-23T06:28:58Z] 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7 born 2026-12-21T21:30:51Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-23T06:28:58Z] 82ce2cfe-ef6b-4607-b58f-46c5e471d556 born 2026-12-21T21:30:50Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-23T06:28:58Z] 918ac4e6-65df-4fcd-ad37-bde4653a8f3f born 2026-12-23T06:24:44Z: earlier
[2026-12-23T06:28:58Z] PEAK 28557312 bytes; refused by the hook 0; exit 0
[2026-12-23T07:05:40Z] running 2952019 started 2026-12-21T21:30:45Z claude
[2026-12-23T07:05:40Z] running 2952029 started 2026-12-21T21:30:47Z claude
[2026-12-23T07:05:40Z] running 2952038 started 2026-12-21T21:30:48Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-23T07:05:40Z] running 2952064 started 2026-12-21T21:30:50Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-23T07:05:40Z] running 3119755 started 2026-12-23T06:26:39Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-23T07:05:40Z] 0807cce8-6592-48c9-abe4-89f994f63a27 born 2026-12-23T06:26:39Z: live, process [3119755]
[2026-12-23T07:05:40Z] 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7 born 2026-12-21T21:30:51Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-23T07:05:40Z] 82ce2cfe-ef6b-4607-b58f-46c5e471d556 born 2026-12-21T21:30:50Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-23T07:05:40Z] 918ac4e6-65df-4fcd-ad37-bde4653a8f3f born 2026-12-23T06:24:44Z: earlier
[2026-12-23T07:05:40Z] PEAK 28033024 bytes; refused by the hook 0; exit 0
```

```
Wed Dec 23 07:05:48 AM UTC 2026
earlier: 1
[2026-12-23T07:05:48Z] reclaim: 5842 report tokens; forensic store holds 4009 files; the Release none: this run publishes no Release proved 0 assets
[2026-12-23T07:05:48Z] RECLAIM PASS: 0 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release none: this run publishes no Release that holds them; forensic store 4009 -> 4009 files
[2026-12-23T07:05:48Z] PEAK 29216768 bytes; refused by the hook 0; exit 0
918ac4e6-65df-4fcd-ad37-bde4653a8f3f exit=1
```

### 2.7 G-LIVE, `status` and `studio` twenty minutes after the start (`logs/36-live.log`, whole)

```
Wed Dec 23 07:24:42 AM UTC 2026
[2026-12-23T07:24:44Z] LIVE events since 2026-12-23T07:04:42Z: fill:1 result:2 slow:1 start:1
[2026-12-23T07:24:44Z] LIVE event {"bought": 0, "code_sha256": "<hex>", "k": "start", "orders": 1, "t": 1798009486.713}
[2026-12-23T07:24:44Z] LIVE event {"coid": "wx2-86112ae7090f", "cost": 2510000, "e": "lowest-temperature-in-los-angeles-on-december-22-2026", "fill": 10037308, "i": 5, "k": "result", "ms": 494, "o": 0, "oid": "0x…...", "px": 260000, "s": 0.5, "t": 1798009511.193, "usd": 2510000, "what": "filled"}
[2026-12-23T07:24:44Z] LIVE event {"coid": "wx2-0acc8579ff04", "e": "lowest-temperature-in-los-angeles-on-december-22-2026", "i": 6, "k": "result", "ms": 629, "o": 1, "oid": "", "px": 310000, "s": 0.63, "t": 1798009511.826, "usd": 2440000, "what": "none", "why": "400 no orders found to match with FAK order. FAK orders are partially filled or killed if no match is found."}
[2026-12-23T07:24:44Z] LIVE event {"closed": false, "geo": "PASS", "k": "slow", "skew": 0.1, "t": 1798009520.753}
[2026-12-23T07:24:44Z] LIVE event {"coid": "wx2-86112ae7090f", "cost": 2510000, "fill": 10037308, "k": "fill", "pos": 10037308, "t": 1798009572.854}
[2026-12-23T07:24:44Z] LIVE failures of its eyes by source: {'history': 6, 'awc': 4, 'books': 1}
[2026-12-23T07:24:44Z] L1 the unit active and running PASS
[2026-12-23T07:24:44Z] L2 no stop record PASS
[2026-12-23T07:24:44Z] L3 one start, this code's; no error, no stop: starts 1, errors 0 PASS
[2026-12-23T07:24:44Z] L4 at least 300 reads of the books, half of them within a second: 1066, 0.1 s at the median PASS
[2026-12-23T07:24:44Z] L5 no hold: 0 PASS
[2026-12-23T07:24:44Z] G-LIVE PASS: 5 of 5
live exit=0
[2026-12-23T07:24:44Z] STATUS started 2026-12-23T07:00:54Z; orders {'prove/filled': 1, 'rule/filled': 1, 'rule/none': 1}; settled 0, money +0,00 pUSD; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; hold None; stop None
[2026-12-23T07:24:45Z] HOST `/`: 24566575104 bytes, 7229046784 available
[2026-12-23T07:24:45Z] HOST memory: MemTotal=1002115072 MemAvailable=356773888 SwapTotal=2516578304 SwapFree=2016944128
[2026-12-23T07:24:45Z] HOST km1-bot.service: MainPID=1583591 NRestarts=0 MemoryPeak=184991744 ActiveState=active UnitFileState=enabled
[2026-12-23T07:24:45Z] HOST gf1-bot.service: MainPID=1943428 NRestarts=0 MemoryPeak=46628864 ActiveState=active UnitFileState=enabled
[2026-12-23T07:24:45Z] HOST k2-bot.service: MainPID=0 NRestarts=0 MemoryPeak=0 ActiveState=failed UnitFileState=disabled
[2026-12-23T07:24:45Z] HOST kalshi-attest.timer: ActiveState=active UnitFileState=enabled
[2026-12-23T07:24:45Z] HOST wx2-bot.service: MainPID=2629106 NRestarts=0 MemoryPeak=82321408 ActiveState=active UnitFileState=enabled
[2026-12-23T07:24:45Z] STUDIO installed True: studio-* users 8; units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']; trees ['/srv/studio', '/etc/studio', '/var/lib/studio', '/usr/local/libexec/studio']; Docker True
[2026-12-23T07:24:45Z] STUDIO PASS (1) studio-app.slice's limits, each at or under item 233's: MemoryHigh=419430400 MemoryMax=471859200 MemorySwapMax=1610612736 CPUWeight=20 IOWeight=20
[2026-12-23T07:24:45Z] STUDIO PASS (1) Docker and containerd in it: containerd.service=studio-app.slice docker.service=studio-app.slice
[2026-12-23T07:24:45Z] STUDIO FAIL (2) Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio
[2026-12-23T07:24:45Z] STUDIO PASS (2) / keeps 6 GB: 7229046784 bytes available
[2026-12-23T07:24:45Z] STUDIO PASS (4) no studio-* user in docker: docker: 
[2026-12-23T07:24:45Z] STUDIO PASS (4) Docker's socket root:docker 0660: [432, 0, 'docker']
[2026-12-23T07:24:45Z] STUDIO PASS (4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount outside the studio's paths: 3 containers
[2026-12-23T07:24:45Z] STUDIO PASS (4) one container published, on 80 and 443 alone: studio-caddy-1:[80, 443]
[2026-12-23T07:24:45Z] STUDIO PASS (4) listening beyond loopback: 22, 80 and 443 alone: ports [22, 80, 443]
[2026-12-23T07:24:45Z] STUDIO PASS (5) studio-* users: system, nologin, no SSH key, no sudo: users 8; breaching []; sudoers naming them []
[2026-12-23T07:24:45Z] STUDIO PASS (6) no apt upgrade since 2026-11-28: 78 commands, upgrades []
[2026-12-23T07:24:45Z] STUDIO PASS (6) nothing pip-installed into the system Python: 0 entries []
[2026-12-23T07:24:45Z] STUDIO PASS (7) our drop-ins and K2's unit file byte for byte: 00-btc-5m-twap.conf equal zz-btc-5m-twap-limits.conf equal zz-btc-5m-twap-swap.conf equal k2-bot.service equal
[2026-12-23T07:24:45Z] STUDIO PASS (7) the swap and vm.swappiness: ['/swapfile', 2516582400, True] swappiness 10
[2026-12-23T07:24:45Z] STUDIO PASS (7) time synchronized, the automatic reboot unset: synchronized True, automatic reboot []
[2026-12-23T07:24:45Z] STUDIO read, not judged: boot 2026-11-28T13:23:40Z; uninstall []; the studio's units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']
[2026-12-23T07:24:45Z] G-STUDIO FAIL: 14 of 15 conditions hold - reported to the Boss, not a gate of this run (TZ-72 section 0.6)
[2026-12-23T07:24:45Z] STUDIO READ: a report, which the run goes on past; TZ-72's reader ended 4
[2026-12-23T07:24:45Z] PEAK 22540288 bytes; refused by the hook 0; exit 0
read exit=0
```

Beside its gate, read and not judged: the eyes' failures in those twenty minutes are `history` `6`, `awc` `4` and `books` `1`; their errors are in the unit's own record, which this run does not open.

### 2.8 §3.7 — the closing reads (`logs/37-host.log`, `logs/37-refs.log`, `logs/37-print.log`)

```
Wed Dec 23 07:24:59 AM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     202024 kB
SwapTotal:       3174396 kB
SwapFree:        2285576 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8229203968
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
4009
1
tmux 3.4
btc-l1 socket exit=0
/root/btc-5m-twap       eed9881 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz82-work/wt      8ae35c2 [tz-82-wx2-unit]
```

```
8ae35c2b37e74ac975fb9df94e667b8a93ee1e22	refs/heads/tz-82-wx2-unit
```

```
G-PRINT IPv4 grep exit=1
G-PRINT secret grep exit=1
G-PRINT address and hash grep exit=1
```

## 3. Publication

Branch `tz-82-wx2-unit`, commit `8ae35c2b37e74ac975fb9df94e667b8a93ee1e22`, pull request #81, open and not merged. **No Release:** the TZ asks for none. The branch was read on `origin` before B-ENV ran (`logs/31-branch.log`, `logs/31-pr.log`):

```
Preparing worktree (new branch 'tz-82-wx2-unit')
branch 'tz-82-wx2-unit' set up to track 'origin/main'.
HEAD is now at eed9881 Add files via upload
14b3fedb541ac25b5437141f4a00b64d9eb589c7c9cadf54cc3c8d8426faae6f  engine/wx2-bot.py
38ccb99fd50da0245fbc7ecd182c06f353b208092e33fa7f21e79a865702f1ad  deploy/systemd/wx2-bot.service
0119bd0bd6d405bf6af9704fbe1ed3ab57b3328cc2e1f399479709c5da026b2e  research/tz82-wx2-unit.py
[tz-82-wx2-unit 8ae35c2] TZ-82: WX2's unit - Polymarket's lowest-temperature markets bought by the stations' own reports, ten shares a purchase, from the bot's wallet - engine/wx2-bot.py, deploy/systemd/wx2-bot.service; the run's instrument, research/tz82-wx2-unit.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 3 files changed, 2742 insertions(+)
 create mode 100644 deploy/systemd/wx2-bot.service
 create mode 100644 engine/wx2-bot.py
 create mode 100644 research/tz82-wx2-unit.py
33	0	deploy/systemd/wx2-bot.service
2648	0	engine/wx2-bot.py
61	0	research/tz82-wx2-unit.py
remote: 
remote: Create a pull request for 'tz-82-wx2-unit' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-82-wx2-unit        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-82-wx2-unit -> tz-82-wx2-unit
branch 'tz-82-wx2-unit' set up to track 'origin/tz-82-wx2-unit'.
push exit=0
8ae35c2b37e74ac975fb9df94e667b8a93ee1e22	refs/heads/tz-82-wx2-unit
8ae35c2b37e74ac975fb9df94e667b8a93ee1e22
```

```
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/81
pr exit=0
```

The contract's §4.2 self-check, run before this report's commit, so that the second command's two-dot comparison names the branch's files alone:

```
$ git rev-list origin/main | grep -c 8ae35c2b37e74ac975fb9df94e667b8a93ee1e22
0
$ git diff --name-only origin/main origin/tz-82-wx2-unit
deploy/systemd/wx2-bot.service
engine/wx2-bot.py
research/tz82-wx2-unit.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(nothing; exit 1)
```

## 4. Gate

| gate | read | verdict | log |
|---|---|---|---|
| §0 | `ready=1`; seventeen lines; `4 checks` and `67 of 67`; `FINGERPRINT PASS`; H1 to H5, `8262942720` bytes free against `5,661,691,000` and `170604 kB` available against `157,499,106` bytes; `NUMBER PASS - 2 of 2`, no ref; the access, the fourteen files, `KH PASS: 5 of 5`; G-LOGINS `5 of 5`, foreign `0`, the last line `0`; `studio exit=0` | **PASS** | `00-` to `06-` |
| **B-ENV** | `G-ENV PASS: 4 of 4`; `SELFTEST PASS: 94 checks`; `INSTALL PASS`; `G-KEY PASS`; `END exit=0` | **PASS** | `32-env.log` |
| **B-OWNER** | `G-AUTH authorize PASS`; `exit=0`, its first run | **PASS** | `33-owner.log` |
| **B-DEPLOY** | `G-READY PASS: 8 of 8`; `G-PROVE PASS`, G-TRIP, G-NONE, G-BUY, G-FEE, G-EYES and G-STOP each PASS; `G-HOLD PASS`; `G-UNIT PASS`; `END exit=0`, its first run | **PASS** | `34-deploy.log` |
| **G-LIVE** | `G-LIVE PASS: 5 of 5`, `live exit=0` | **PASS** | `36-live.log` |
| **G-PRINT** | three `exit=1` | **PASS** | `37-print.log` |

**§1.6's row the run took:** «`B-DEPLOY END exit=0` — WX2 runs; G-LIVE twenty minutes after its start». G-LIVE passed, so B-STOP was not run. The gate quoted from §4: «**WX2 running on the bot's own wallet by the bytes of Appendix A, or the gate that keeps it off**» — **WX2 runs**. The deciding numbers: G-FEE's `8400` millionths charged, `0.008` pUSD, against the most `8400.0`; G-READY's cash `47.738` against `20.000`. WX2's own reading stands at `n` `0`, `UNDECIDABLE`, and is not this run's.

## 5. Validation

| V | read | count | asserted |
|---|---|---|---|
| V1 | §0.0 `ready=1`; §0.1's lines, each at its lines, bytes and SHA-256 | 17 of 17 | by the script |
| V2 | the instrument's self-test on each host; TZ-56a's here; WX2's on the Kalshi host | 4 of 4 twice; 67 of 67; 94 of 94 | yes |
| V3 | `FINGERPRINT PASS: revision 2026-12-23-a; anchors 6 of 6, 4 re-derived; rows 110: frozen 107 of 107 equal, tracked 2, reported 1` | 107 of 107 | yes |
| V4 | H1 to H5, the disk and the memory; `NUMBER PASS - 2 of 2`; no ref | 7 of 7; 2 of 2 | `number` asserted; the seven read against §0.3 by the Executor |
| V5 | §0.6's access and hashes; `KH`; G-LOGINS; `studio exit=0` | 14 of 14 files; 5 of 5; 5 of 5 | `KH` asserted; the hashes read by the Executor |
| V6 | §3.1's hashes, `--numstat` and the pull request | 3 of 3 | read by the Executor |
| V7 | B-ENV, `END exit=0` | 4 of 4 | yes, each step gated |
| V8 | B-OWNER, `G-AUTH authorize PASS`, `exit=0` | 1 run | read |
| V9 | B-DEPLOY, `END exit=0` | 8 of 8; 6 of 6 | each step gated by the block; read |
| V10 | `G-LIVE PASS: 5 of 5` | 5 of 5 | exit code; read |
| V11 | §3.5, one earlier directory, `exit=1`; G-PRINT | 1 of 1; 3 of 3 | the instrument's `reclaim` asserted; the rest read |
| V12 | every mode of the instrument's: `refused by the hook 0`; the largest `PEAK` here `39104512`, under `65,679,360` | | recorded, not asserted |
| V13 | §9 — below, §7 | | `reclaim` asserted; the rest read |

## 6. What could not be implemented as written

1. **The model and Claude Code's version.** The session's own record names the model the TZ names, as configured and as last serving; the host's Claude Code reads `2.1.332`, where the TZ's header says that model needs `2.1.354`. The record was read once, at the start; no change of model was seen in the run.
2. **A map row the header names is not in the map:** §6 holds no row of «Polymarket's order path», and no row of §6 holds the words «order path». What the map says of it stands in §7 items 249 and 282, and item 282 was read. No step turned on the missing row.
3. **The contract's §1 step 2 was finished late.** Several long rows the header names — §7 items 233 and 248 and §9 O4, O7 and O9 — were printed cut at the Executor's own limit before the run, and their remainders read only after G-LIVE, before this report was written. Nothing in them bore on a step already taken. `fingerprint` asserts the map's bytes.
4. **The commit's message and the pull request's body carry one line more than §3.1's:** an attribution trailer and an attribution line of the Executor's tool. The three files are the appendices' bytes.
5. **Order:** §0.5 ran just before §0.3; both passed before §0.6. `I scratch` ran twice into one log, first while B-ENV ran, then in its place; the one directory it named earlier held an empty scratchpad.
6. **Reads the TZ does not name, each read-only:** the tail of B-ENV's log while it ran; `ls`, `du` and `sha256sum` of this run's own tree on the Kalshi host before it was removed; `tmux list-sessions` before B-TMUX; a listing of the earlier scratch directory.
7. **The socket.** §3.7's closing read found `/tmp/tmux-0/btc-l1` still there with no server behind it; B-TMUX removed it.
8. **For the studio's architect, by the Boss** (§0.6, no gate): G-STUDIO reads `14 of 15` before and after — condition (2) of map §7 item 233 fails: Docker's root, `/srv/studio/docker`, and `/var/lib/studio` stand on `/`. `/` holds `7229046784` bytes available at G-LIVE.

No block was refused by the session's classifier, and no gate was run a second time.

## 7. Reclaim (TZ §9)

B-TMUX (`logs/9-tmux.log`) and the Kalshi host (`logs/9-kalshi.log`):

```
Wed Dec 23 07:25:17 AM UTC 2026
no server
socket exit=1
```

```
kalshi tz82-work exit=1
```

B-RECLAIM, its output whole:

```
[2026-12-23T07:26:37Z] reclaim: 5877 report tokens; forensic store holds 4009 files; the Release none: this run publishes no Release proved 0 assets
[2026-12-23T07:26:37Z] reclaim: /root/tz82-work/wt skipped: no file but its HEAD's, and HEAD 8ae35c2b37e74ac975fb9df94e667b8a93ee1e22 is its upstream's
[2026-12-23T07:26:37Z] R copied 03bbf3603250e64edea406d989bf5f156ed416da407f4f3cfb60c2ee9bd21dcf /root/btc-forensics/tz82-work--logs--00-ready.log
[2026-12-23T07:26:37Z] R copied 0e64a25b45e30f03f477f2afc538b74d5706c0e50052494de3928b870374ec4d /root/btc-forensics/tz82-work--logs--01-selftest.log
[2026-12-23T07:26:37Z] R copied 9c73f0bca65b83ec43dfe510cb399c39f5a83c76c2d667d740103e34127ce718 /root/btc-forensics/tz82-work--logs--01-stage.log
[2026-12-23T07:26:37Z] R copied 7e4817c9b13231f9e67b9c318868796d96b3f10a36033c5971070b97cbffbbdb /root/btc-forensics/tz82-work--logs--02-fingerprint.log
[2026-12-23T07:26:37Z] R copied d382208435d2647526e4c4f5b3f07088ab74ff22c6cc8bcdc0bb5c3feb6c554a /root/btc-forensics/tz82-work--logs--03-host-gate.log
[2026-12-23T07:26:37Z] R copied 4e3932542dbe73afd40ac0e2b24455340a98b801ee60f1e43eca4df9c4431d91 /root/btc-forensics/tz82-work--logs--05-number.log
[2026-12-23T07:26:37Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz82-work--logs--05-refs.log
[2026-12-23T07:26:37Z] R copied cdf67266f9f93d2588a267d4da0a1011e4a4172da2f35b828a08145ac7362dab /root/btc-forensics/tz82-work--logs--06-access.log
[2026-12-23T07:26:37Z] R copied be9efb8d2cb957d8fc8a463d7fe48a8fcb253a1b81ead8fd42d454bd063dfee6 /root/btc-forensics/tz82-work--logs--06-logins.log
[2026-12-23T07:26:37Z] R copied 0b101e1dc1bbcc883d5073d2eef4a831708afffd28bc3cb28c21e2cae5849c0f /root/btc-forensics/tz82-work--logs--06-studio.log
[2026-12-23T07:26:37Z] R copied 5619352935be04316c290928d178877365b3553ed803cd234ca1c6e2ad35d987 /root/btc-forensics/tz82-work--logs--31-branch.log
[2026-12-23T07:26:37Z] R copied eeb19eda742e8d3e3ff5097371903518fe6d6c0584dfeb6e7a8d2d9bdee86ffb /root/btc-forensics/tz82-work--logs--31-pr.log
[2026-12-23T07:26:37Z] R copied 09631d87d9e2500d9f14254c1e0efeeb5498e53fe12967ad94e1ce3705148e7c /root/btc-forensics/tz82-work--logs--32-env.log
[2026-12-23T07:26:37Z] R copied c117c79c436e13e174f9996319aa31eb25bd37d13fb50eaac0165ac4ed250673 /root/btc-forensics/tz82-work--logs--32-start.log
[2026-12-23T07:26:37Z] R copied de632c597a5b92c358ebcf039c957343c160dd849a6b9f325a6eef25c2825720 /root/btc-forensics/tz82-work--logs--33-owner.log
[2026-12-23T07:26:37Z] R copied 5267d38602b68cff926e206bc921a65d6509f47b92e071bc0a588ff6374b4f2c /root/btc-forensics/tz82-work--logs--33-wait.log
[2026-12-23T07:26:37Z] R copied c070885a4271ca5a08492f955d2dcf42370feb3a2ebe213b2163dc355c2d7efd /root/btc-forensics/tz82-work--logs--34-deploy.log
[2026-12-23T07:26:37Z] R copied 760943056fb06bf22d7258f7274ff0ecd31286c2a0727e40062602b92e0e957b /root/btc-forensics/tz82-work--logs--34-start.log
[2026-12-23T07:26:37Z] R copied ea68fef2bc229f17523ed1d06b72caf33a1a46ace38736f37f83666e387cd5c7 /root/btc-forensics/tz82-work--logs--35-reclaim-scratch.log
[2026-12-23T07:26:37Z] R copied ab8f6caaecbdd22780465e045d9b820dcc8a72bee0a35383fc02bf9f59c19463 /root/btc-forensics/tz82-work--logs--35-scratch.log
[2026-12-23T07:26:37Z] R copied 745f84bdadf7004f73051e531a2849ef24c0c86ded12ef0e75a28186e3b93618 /root/btc-forensics/tz82-work--logs--36-live.log
[2026-12-23T07:26:37Z] R copied c3af11373189e04d7f462ad15b7b18ca1e0459d3c801e46d05ec95f75cf61a33 /root/btc-forensics/tz82-work--logs--37-host.log
[2026-12-23T07:26:37Z] R copied 08c3d2549a293e729f8a1810451507cbb74b8e45001f33d600c12a7008e4e65d /root/btc-forensics/tz82-work--logs--37-print.log
[2026-12-23T07:26:37Z] R copied afbc7a17971636b96a9778f47df153eb50ccf742b8a9fc06924c78abcaa7eb03 /root/btc-forensics/tz82-work--logs--37-refs.log
[2026-12-23T07:26:37Z] R copied 48810d49a7e5cc9cc2ccd5b5638462b1c0cce7ad0c96fe3aa4495aaee6827aee /root/btc-forensics/tz82-work--logs--9-kalshi.log
[2026-12-23T07:26:37Z] R copied 641d31e3c4656dd17ddacf01045a217c84515af312c958157bd543707da838f0 /root/btc-forensics/tz82-work--logs--9-tmux.log
[2026-12-23T07:26:37Z] R copied 82e52e69b916fba35b9943e04872e2ff4e292327aaadd3c6efc593b4abbe7bd9 /root/btc-forensics/tz82-work--stage--b-deploy.sh
[2026-12-23T07:26:37Z] R copied 8650f569436520b49b6fe63b586cf073c02310fd99b1d61e1e01ff1bd1eac645 /root/btc-forensics/tz82-work--stage--b-env.sh
[2026-12-23T07:26:37Z] R copied cefa421cda4122728e566e13e1d59442b994b47321c51518ebd0d0a4ef6a8561 /root/btc-forensics/tz82-work--stage--b-owner.sh
[2026-12-23T07:26:37Z] R copied 38ccb99fd50da0245fbc7ecd182c06f353b208092e33fa7f21e79a865702f1ad /root/btc-forensics/tz82-work--stage--deploy--systemd--wx2-bot.service
[2026-12-23T07:26:37Z] R copied bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 /root/btc-forensics/tz82-work--stage--engine--k2-bot.py
[2026-12-23T07:26:37Z] R copied 184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2 /root/btc-forensics/tz82-work--stage--engine--km1-bot.py
[2026-12-23T07:26:37Z] R copied 98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214 /root/btc-forensics/tz82-work--stage--engine--l1-bot.py
[2026-12-23T07:26:37Z] R copied e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94 /root/btc-forensics/tz82-work--stage--engine--tz53-l1-account.py
[2026-12-23T07:26:37Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz82-work--stage--engine--tz58-kalshi-host.py
[2026-12-23T07:26:37Z] R copied 73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e /root/btc-forensics/tz82-work--stage--engine--wx1-model.txt
[2026-12-23T07:26:37Z] R copied 1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578 /root/btc-forensics/tz82-work--stage--engine--wx1-paper.py
[2026-12-23T07:26:37Z] R copied 14b3fedb541ac25b5437141f4a00b64d9eb589c7c9cadf54cc3c8d8426faae6f /root/btc-forensics/tz82-work--stage--engine--wx2-bot.py
[2026-12-23T07:26:37Z] R copied 38ccb99fd50da0245fbc7ecd182c06f353b208092e33fa7f21e79a865702f1ad /root/btc-forensics/tz82-work--stage--engine--wx2-bot.service
[2026-12-23T07:26:37Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz82-work--stage--research--tz56-k0-favourite.py
[2026-12-23T07:26:37Z] R copied 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34 /root/btc-forensics/tz82-work--stage--research--tz72-km1-v3.py
[2026-12-23T07:26:37Z] R copied 83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9 /root/btc-forensics/tz82-work--stage--research--tz79-gf1-unit.py
[2026-12-23T07:26:37Z] R copied 0119bd0bd6d405bf6af9704fbe1ed3ab57b3328cc2e1f399479709c5da026b2e /root/btc-forensics/tz82-work--stage--research--tz82-wx2-unit.py
[2026-12-23T07:26:37Z] RECLAIM PASS: 44 files considered, 43 named by a report, 0 kept by name, 43 copied, 0 already held, 0 left to the Release none: this run publishes no Release that holds them; forensic store 4009 -> 4052 files
[2026-12-23T07:26:37Z] PEAK 29212672 bytes; refused by the hook 0; exit 0
reclaim exit=0
```

B-RECLAIM-OWN, its output whole:

```
tz82-work exit=1
/root/btc-5m-twap       eed9881 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

On the Kalshi host stay WX2's environment, code, record and credentials, and KM1's, GF1's, K2's, the reader's and the studio's, untouched.
