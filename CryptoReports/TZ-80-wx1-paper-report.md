# TZ-80 report — WX1: the weather rule's paper run on Polymarket's lowest-temperature markets, on the capture host — **WX1 RUNS**

**For the Boss, first:**
1. **The paper run runs** on the capture host since **2026-12-21 21:38:44 UTC** (`since=1797889124`, 01:38 on 2026-12-22 in Batumi). It holds no money and no key and places no order. **The first date that can count is 2026-12-23**, read whole from its start.
2. **Its first thirty minutes:** `G-LIVE PASS: 6 of 6` — `345` reads of the books in `1801` s, `4722 of 4729` event reads whole, `13 of 13` events of the last read with odds in force, one start, no restart, no error and no hold; `61` events followed, `43` readings written.
3. **Your next action:** none on the host. The Architect's verdict and the merge of PR #78 are next; the unit's reading is a later TZ's, at `14` units or more.

**Canonical filename:** `TZ-80-wx1-paper-report.md`, from the TZ's `TZ-80-wx1-paper.md`. **Executed** 2026-12-21, 21:37 to about 22:15 UTC, on the capture host, by Claude Opus 5.5, the model the TZ names. Every figure below is quoted from a line the unit, the instrument or a block printed; each log is named by its file under `/root/tz80-work/logs/`, and its forensic copy by its SHA-256 in §1.

## 0. Fingerprint

**Map revision read:** `2026-12-21-h` (map §0's revision string, and line 3). **Anchors read from map §0:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd` and `A6` `729f0bcdbee3` — each equal to the TZ header's. `A2`, `A4`, `A5` and `A6` re-derived by `I0 fingerprint` (`logs/02-fingerprint.log`):

```
[2026-12-21T21:38:02Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-21T21:38:02Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-21T21:38:02Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-21T21:38:02Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-21T21:38:02Z] SYSTEM-MAP.md 1353 lines 573567 bytes sha256 4f9f52a760f1e14f480b06bcc0075e29a8d3912143074e52c165af0a777f97c6
[2026-12-21T21:38:02Z] FINGERPRINT PASS: revision 2026-12-21-h; anchors 6 of 6, 4 re-derived; rows 105: frozen 102 of 102 equal, tracked 2, reported 1
[2026-12-21T21:38:02Z] PEAK 29925376 bytes; refused by the hook 0; exit 0
```

**Every row of map §0's table**, as `I0 fingerprint` printed it from the primary checkout at `main` `2c8c971`: `105` rows — `102` `frozen`, every one equal; `2` `tracked`; `1` `reported`.

| path | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,353 | 573,567 | `4f9f52a760f1e14f480b06bcc0075e29a8d3912143074e52c165af0a777f97c6` | reported |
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
| `deploy/systemd/kalshi-attest.service` | 24 | 1,069 | `068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642` | frozen equal |
| `deploy/systemd/kalshi-attest.timer` | 14 | 447 | `64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367` | frozen equal |
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` | frozen equal |
| `advisor/adv3.py` | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` | frozen equal |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` | frozen equal |
| `advisor/selftest-adv3.py` | 256 | 19,111 | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` | frozen equal |
| `.gitignore` | 5 | 252 | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` | tracked |

## 1. Input

Nothing was re-collected: this run reads no dataset. Its inputs are the TZ file, the map and TZ-56a's committed instrument, staged by §0.1's script (`logs/01-stage.log`, whole):

```
/root/tz80-work/stage/b-deploy.sh 95 4697 7f7efa55a930c391d8ca59d0fa83a5c49a98ff3af1e71529daf62adfd61e0e90
/root/tz80-work/stage/deploy/systemd/wx1-paper.service 30 1116 7c4b8fd8b1d17d4f8d7a9c2dd9f5e8d8075552c2c34bbbdd1f1f6d65a3a05f3a
/root/tz80-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz80-work/stage/research/tz80-wx1-paper.py 106 4607 11369d70d046c32d93f4931fc25aa529079e805cffe20862904262253f3d44d4
/root/tz80-work/stage/research/wx1-model.txt 390 47185 73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e
/root/tz80-work/stage/research/wx1-paper.py 1609 88672 1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578
```

The four files of the branch and `b-deploy.sh` were extracted from the TZ's Appendices A to E and each asserted equal to §0.1's table; `research/tz56-k0-favourite.py` was copied from `main` and asserted equal to map §0's row. Appendix B was extracted and hashed by the script, not read by the Executor.

**The run's logs**, `17`, each under `/root/tz80-work/logs/` and copied by B-RECLAIM into `/root/btc-forensics/tz80-work--logs--<name>`:

| log | lines | bytes | SHA-256 |
|---|---|---|---|
| `logs/00-ready.log` | 1 | 149 | `068d0cfdd1b64a735867388fbfba63a1e4268f92122e85a8150d43a3e9ff3e92` |
| `logs/01-stage.log` | 6 | 727 | `17af591839dd13f77cdc4eb3d7fd837be6055f660a961e75f1e5cf90ec60e20f` |
| `logs/01-selftest.log` | 22 | 2,014 | `cb52036403e6ef98af380c30abcc67e1c433d949bb9d1abee41429229bea50ff` |
| `logs/02-fingerprint.log` | 112 | 19,411 | `efab0c8a790ddf93c6f9661da175e016ad8575359c2d03ad6a299e722bf2f8cb` |
| `logs/03-host-gate.log` | 47 | 1,510 | `189f91c48521fd3d5d2650b35685ba0647e5bb3f2ea556f209a733da4947c9e1` |
| `logs/05-number.log` | 3 | 302 | `99a29e93965b19514faa76b3e0dd5c58b52d9411ff9a21aab2f587e709a01bbf` |
| `logs/05-refs.log` | 1 | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/31-branch.log` | 39 | 2,053 | `93474de5b494736eeb9a28d76eb9f2a6f015163cb1cc515dfd3ab936519f342f` |
| `logs/31-pr.log` | 2 | 66 | `3b6ac1bf0dc2a5407cb72c8972d21effcdd93d2ac948e036640785c20262e3b3` |
| `logs/32-start.log` | 3 | 140 | `3d6a6d79861b8e9c74ea3fa54aff8a21b6197f2903f9cb1a90dae5616c48ec70` |
| `logs/32-deploy.log` | 26 | 1,882 | `19ac9360cb3d4d7223029b1bb28769e95fa6945fc171b9b870cb2bfebcc3d038` |
| `logs/33-scratch.log` | 12 | 1,289 | `e81bb43d7453f41510677eebcaad01099abf554e0187c1c6a9799f407c340643` |
| `logs/33-reclaim-scratch.log` | 8 | 628 | `ff0b99d4c99b1d234fd376e3f2b33ee89c933b5ae171678e09938f33d117d78f` |
| `logs/34-live.log` | 12 | 809 | `ce35852209187bf36f4b867814800151066521464795be93780e61b988dc4259` |
| `logs/35-host.log` | 45 | 1,320 | `d72b7bae83ce34cd4757d4aeba7e7e6918ea591d744c2f6f17480df7f551dff9` |
| `logs/35-refs.log` | 1 | 68 | `c98d8cae98e4846caef43995a13eab5a52f244cb8bc07461120fb9f1af7d7808` |
| `logs/35-print.log` | 3 | 79 | `59cb8e4a0a02d8b8023cdc7f9912c1c0fdc3189ea5e2f7ebe81f1dc1df7324f3` |
| `stage/b-deploy.sh` | 95 | 4,697 | `7f7efa55a930c391d8ca59d0fa83a5c49a98ff3af1e71529daf62adfd61e0e90` |
| `stage/research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

## 2. Measurements

### 2.1 §0.0 — whether the run may begin (`logs/00-ready.log`)

```
ready=1 ; map ['2026-12-21-h']; 8452780032 bytes free on /var/lib, 5661691000 needed; MemAvailable 215601152, 115104000 needed; 2026-12-21T21:37:32Z
```

### 2.2 §0.1 — the self-tests (`logs/01-selftest.log`, whole)

```
[2026-12-21T21:37:51Z] SELFTEST PASS: 2 checks
[2026-12-21T21:37:52Z] /root/tz80-work/selftest-k0/s.jsonl.gz: a reply cut short at 344 bytes cut off
[2026-12-21T21:37:52Z] kalshi 2026-10-28T00:00:00Z: 2 pages, 10 markets listed
[2026-12-21T21:37:52Z] kalshi 2026-10-29T00:00:00Z: 1 pages, 3 markets listed
[2026-12-21T21:37:52Z] wrote /root/tz80-work/selftest-k0/kalshi/draws.jsonl 3575 bytes sha256 c064fe4b075651b9d104107bd76d238fb7608ee966b24171e7e3a8b2fcf01fc7
[2026-12-21T21:37:52Z] kalshi 2026-10-28T00:00:00Z: 2 pages, 10 markets listed
[2026-12-21T21:37:52Z] kalshi 2026-10-29T00:00:00Z: 1 pages, 3 markets listed
[2026-12-21T21:37:52Z] wrote /root/tz80-work/selftest-k0/kalshi/draws-again.jsonl 3575 bytes sha256 c064fe4b075651b9d104107bd76d238fb7608ee966b24171e7e3a8b2fcf01fc7
[2026-12-21T21:37:52Z] polymarket 2026-10-28T00:00:00Z: 2 pages, 11 markets listed
[2026-12-21T21:37:52Z] polymarket 2026-10-29T00:00:00Z: 1 pages, 1 markets listed
[2026-12-21T21:37:52Z] wrote /root/tz80-work/selftest-k0/polymarket/draws.jsonl 2196 bytes sha256 e0c6443703841058abb77f5272769cc831769ef4dc650a1bf096e6370fbfe8ba
[2026-12-21T21:37:52Z] polymarket 2026-10-28T00:00:00Z: 2 pages, 11 markets listed
[2026-12-21T21:37:52Z] polymarket 2026-10-29T00:00:00Z: 1 pages, 1 markets listed
[2026-12-21T21:37:52Z] wrote /root/tz80-work/selftest-k0/polymarket/draws-again.jsonl 2196 bytes sha256 e0c6443703841058abb77f5272769cc831769ef4dc650a1bf096e6370fbfe8ba
[2026-12-21T21:37:52Z] wrote /root/tz80-work/selftest-k0/g.bin.gz 1879160 bytes sha256 7375869fd6ef83a4d3f8191239fb19290f84fefc02a66058e7c7b2e3a862692c
[2026-12-21T21:37:53Z] unchanged /root/tz80-work/selftest-k0/g.bin.gz 1879160 bytes sha256 7375869fd6ef83a4d3f8191239fb19290f84fefc02a66058e7c7b2e3a862692c
[2026-12-21T21:37:53Z] SELFTEST PASS: 67 of 67 checks
[2026-12-21T21:37:53Z] PEAK 37789696 bytes; refused by the hook 0; exit 0
instrument exit=0
[2026-12-21T21:37:58Z] SELFTEST PASS: 53 checks
[2026-12-21T21:37:58Z] PEAK 35307520 bytes; exit 0
unit exit=0
```

### 2.3 §0.3 — the capture host (`logs/03-host-gate.log`, whole)

```
Mon Dec 21 09:38:08 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     136800 kB
SwapTotal:       3174396 kB
SwapFree:        2675680 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8448978944
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
MainPID=2495523
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled

MainPID=2495552
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled

MainPID=1301404
NRestarts=0
Id=ssh.service
ActiveState=active
UnitFileState=enabled
/root/wx1-paper-svc exit=1
/var/lib/wx1-paper exit=1
/etc/systemd/system/wx1-paper.service exit=1
3923
1
/root/btc-5m-twap       2c8c971 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/4044bbf9-57e6-5aff-b17d-c8a4e276ba18/scratchpad
total 44
drwx------  9 root root  4096 Dec 21 21:36 .
drwx------ 56 root root 12288 Dec 21 21:36 ..
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  3 root root  4096 Dec 21 14:56 3abb23c2-37d3-45fd-88bc-3a141fe4eab8
drwx------  5 root root  4096 Dec 21 21:36 4044bbf9-57e6-5aff-b17d-c8a4e276ba18
drwx------  3 root root  4096 Dec 21 21:30 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7
drwx------  3 root root  4096 Dec 21 21:30 82ce2cfe-ef6b-4607-b58f-46c5e471d556
drwx------  3 root root  4096 Dec 21 21:36 c5fd82c0-ac82-45c5-b026-ae738fcff440
drwx------  5 root root  4096 Dec 21 14:56 f3927c62-b268-555a-845d-9f9683474917
```

H1 — one `manifest.json`; H2 — `/dev/vda2`, `31612203008`, and `grep -c` `10`; H3 — `3.12.3`; H4 — `1` login; H5 — the three paths `exit=1`; the disk — `avail` `8448978944`, `5661691000` needed; the memory — `MemAvailable: 136800 kB`, `140083200` bytes, `115104000` needed, on the first read. Seven of seven.

### 2.4 §0.5 — the number and the refs (`logs/05-number.log`, `logs/05-refs.log`)

```
[2026-12-21T21:38:02Z] origin/main 2c8c971c1dd35a06a25fffed54a59524d2a37550: 185 paths under CryptoTZ/ and CryptoReports/; of the number TZ-80-: ['CryptoTZ/TZ-80-wx1-paper.md'] and []
[2026-12-21T21:38:02Z] NUMBER PASS - 2 of 2
[2026-12-21T21:38:02Z] PEAK 27836416 bytes; refused by the hook 0; exit 0
```

```
refs exit=0
```

### 2.5 B-DEPLOY (`logs/32-start.log` and `logs/32-deploy.log`, whole)

```
Mon Dec 21 09:38:32 PM UTC 2026
Running as unit: tz80-deploy-1797889112.service; invocation ID: 9e6a7aaf5c8f4342a5e33a4db2e9701b
run exit=0
```

```
2026-12-21T21:38:32.300Z B-DEPLOY BEGIN pid 2953162
research/wx1-paper.py: OK
research/wx1-model.txt: OK
deploy/systemd/wx1-paper.service: OK
2026-12-21T21:38:32.326Z B-DEPLOY 8416636928 bytes free on /var/lib, 5661691000 needed; MemAvailable 182439936, 115104000 needed
1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578  /root/wx1-paper-svc/wx1-paper.py
73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e  /root/wx1-paper-svc/wx1-model.txt
7c4b8fd8b1d17d4f8d7a9c2dd9f5e8d8075552c2c34bbbdd1f1f6d65a3a05f3a  /etc/systemd/system/wx1-paper.service
[2026-12-21T21:38:39Z] SELFTEST PASS: 53 checks
[2026-12-21T21:38:39Z] PEAK 35172352 bytes; exit 0
[2026-12-21T21:38:40Z] PROBE listing: ok, 61 events followed, 3 not
[2026-12-21T21:38:41Z] PROBE history: ok, 130 readings of KAUS, regular at [3180] s past the hour
[2026-12-21T21:38:42Z] PROBE readings: ok, 24 stations' last two hours
[2026-12-21T21:38:42Z] PROBE books: ok, 308 books of 14 events read whole in 0.1 s
[2026-12-21T21:38:42Z] PROBE settlement: ok, a settled event's one Yes read
[2026-12-21T21:38:43Z] PROBE gateway: ok, read
[2026-12-21T21:38:43Z] PROBE forecast: ok, kept
[2026-12-21T21:38:43Z] PROBE terminal: ok, kept
[2026-12-21T21:38:43Z] PROBE PASS: 5 of 5 the rule needs, 3 of 3 beside it
[2026-12-21T21:38:43Z] PEAK 37773312 bytes; exit 0
2026-12-21T21:38:43.683Z B-DEPLOY G-PROBE PASS
Created symlink /etc/systemd/system/multi-user.target.wants/wx1-paper.service → /etc/systemd/system/wx1-paper.service.
2026-12-21T21:38:46.018Z B-DEPLOY G-UNIT since=1797889124
2026-12-21T21:39:36.057Z B-DEPLOY MainPID=2953409 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=28864512 ActiveState=active SubState=running UnitFileState=enabled 
2026-12-21T21:39:36.074Z B-DEPLOY G-UNIT PASS: active, enabled, not restarted, 6 reads of the books
2026-12-21T21:39:36.075Z B-DEPLOY END exit=0
```

### 2.6 §3.3 — the directories beside this session (`logs/33-scratch.log`, `logs/33-reclaim-scratch.log`, whole)

```
[2026-12-21T21:38:36Z] running 2952019 started 2026-12-21T21:30:45Z claude
[2026-12-21T21:38:36Z] running 2952029 started 2026-12-21T21:30:47Z claude
[2026-12-21T21:38:36Z] running 2952038 started 2026-12-21T21:30:48Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-21T21:38:36Z] running 2952064 started 2026-12-21T21:30:50Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-21T21:38:36Z] running 2952615 started 2026-12-21T21:36:16Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-21T21:38:36Z] 32911952-a537-47a1-a09b-97a7f24164f4 born 2026-12-10T13:36:02Z: earlier
[2026-12-21T21:38:36Z] 3abb23c2-37d3-45fd-88bc-3a141fe4eab8 born 2026-12-21T14:56:26Z: earlier
[2026-12-21T21:38:36Z] 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7 born 2026-12-21T21:30:51Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-21T21:38:36Z] 82ce2cfe-ef6b-4607-b58f-46c5e471d556 born 2026-12-21T21:30:50Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-21T21:38:36Z] c5fd82c0-ac82-45c5-b026-ae738fcff440 born 2026-12-21T21:36:17Z: live, process [2952615]
[2026-12-21T21:38:36Z] f3927c62-b268-555a-845d-9f9683474917 born 2026-12-21T14:56:26Z: earlier
[2026-12-21T21:38:36Z] PEAK 27963392 bytes; refused by the hook 0; exit 0
```

```
Mon Dec 21 09:38:47 PM UTC 2026
earlier: 3
[2026-12-21T21:38:47Z] reclaim: 5751 report tokens; forensic store holds 3923 files; the Release none: this run publishes no Release proved 0 assets
[2026-12-21T21:38:47Z] RECLAIM PASS: 15 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release none: this run publishes no Release that holds them; forensic store 3923 -> 3923 files
[2026-12-21T21:38:47Z] PEAK 29016064 bytes; refused by the hook 0; exit 0
32911952-a537-47a1-a09b-97a7f24164f4 exit=1
3abb23c2-37d3-45fd-88bc-3a141fe4eab8 exit=1
f3927c62-b268-555a-845d-9f9683474917 exit=1
```

### 2.7 G-LIVE, thirty minutes after the start (`logs/34-live.log`, whole)

```
Mon Dec 21 10:08:44 PM UTC 2026
[2026-12-21T22:08:45Z] L1 PASS: systemd: ActiveState=active MainPID=2953409 MemoryPeak=28864512 NRestarts=0 UnitFileState=enabled
[2026-12-21T22:08:45Z] L2 PASS: 1 start of this code, no stop, no error of its own
[2026-12-21T22:08:45Z] L3 PASS: 345 reads of the books in 1801 s
[2026-12-21T22:08:45Z] L4 PASS: 4722 of 4729 event reads whole
[2026-12-21T22:08:45Z] L5 PASS: 13 of 13 events of the last read with odds in force
[2026-12-21T22:08:45Z] L6 PASS: no hold
[2026-12-21T22:08:45Z] beside them: 61 events, 43 readings written, the weather centre's own 187 s after their hour at the median; failures by source {'awc': 3, 'history RKSI': 3}
[2026-12-21T22:08:45Z] G-LIVE PASS: 6 of 6
[2026-12-21T22:08:45Z] PEAK 38039552 bytes; exit 0
live exit=0
588704	/var/lib/wx1-paper
```

### 2.8 §3.5 — the closing reads (`logs/35-host.log`, `logs/35-refs.log`, `logs/35-print.log`, whole)

```
Mon Dec 21 10:08:53 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     167032 kB
SwapTotal:       3174396 kB
SwapFree:        2612576 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8415903744
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
MainPID=2495523
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled

MainPID=2495552
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled

MainPID=1301404
NRestarts=0
Id=ssh.service
ActiveState=active
UnitFileState=enabled
/root/wx1-paper-svc exit=0
/var/lib/wx1-paper exit=0
/etc/systemd/system/wx1-paper.service exit=0
3923
1
/root/btc-5m-twap       2c8c971 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz80-work/wt      75a9141 [tz-80-wx1-paper]
/tmp/claude-0/-root-btc-5m-twap/4044bbf9-57e6-5aff-b17d-c8a4e276ba18/scratchpad
total 32
drwx------  6 root root  4096 Dec 21 21:38 .
drwx------ 56 root root 12288 Dec 21 21:36 ..
drwx------  5 root root  4096 Dec 21 21:36 4044bbf9-57e6-5aff-b17d-c8a4e276ba18
drwx------  3 root root  4096 Dec 21 21:30 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7
drwx------  3 root root  4096 Dec 21 21:30 82ce2cfe-ef6b-4607-b58f-46c5e471d556
drwx------  3 root root  4096 Dec 21 21:36 c5fd82c0-ac82-45c5-b026-ae738fcff440
```

```
75a91412a73d56e92f0ead4a9447a5d5361f0e3a	refs/heads/tz-80-wx1-paper
```

```
G-PRINT IPv4 grep exit=1
G-PRINT secret grep exit=1
G-PRINT market grep exit=1
```

## 3. Publication

| what | value |
|---|---|
| branch | `tz-80-wx1-paper` at `75a91412a73d56e92f0ead4a9447a5d5361f0e3a`, on `origin` (`logs/31-branch.log`, `logs/35-refs.log`) |
| pull request | #78, `https://github.com/seahomebatumi-ai/btc-5m-twap/pull/78`, open, not merged (`logs/31-pr.log`) |
| Release | none: this TZ publishes none |

The four files on the branch, each new (`--numstat` `N 0`):

| path | lines | bytes | SHA-256 |
|---|---|---|---|
| `research/wx1-paper.py` | 1,609 | 88,672 | `1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578` |
| `research/wx1-model.txt` | 390 | 47,185 | `73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e` |
| `deploy/systemd/wx1-paper.service` | 30 | 1,116 | `7c4b8fd8b1d17d4f8d7a9c2dd9f5e8d8075552c2c34bbbdd1f1f6d65a3a05f3a` |
| `research/tz80-wx1-paper.py` | 106 | 4,607 | `11369d70d046c32d93f4931fc25aa529079e805cffe20862904262253f3d44d4` |

```
Preparing worktree (new branch 'tz-80-wx1-paper')
branch 'tz-80-wx1-paper' set up to track 'origin/main'.
HEAD is now at 2c8c971 Add files via upload
1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578  research/wx1-paper.py
73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e  research/wx1-model.txt
7c4b8fd8b1d17d4f8d7a9c2dd9f5e8d8075552c2c34bbbdd1f1f6d65a3a05f3a  deploy/systemd/wx1-paper.service
11369d70d046c32d93f4931fc25aa529079e805cffe20862904262253f3d44d4  research/tz80-wx1-paper.py
[tz-80-wx1-paper 75a9141] TZ-80: WX1, the weather rule's paper run on Polymarket's lowest-temperature markets - research/wx1-paper.py, its frozen model research/wx1-model.txt, deploy/systemd/wx1-paper.service; the run's instrument, research/tz80-wx1-paper.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 4 files changed, 2135 insertions(+)
 create mode 100644 deploy/systemd/wx1-paper.service
 create mode 100644 research/tz80-wx1-paper.py
 create mode 100644 research/wx1-model.txt
 create mode 100644 research/wx1-paper.py
30	0	deploy/systemd/wx1-paper.service
106	0	research/tz80-wx1-paper.py
390	0	research/wx1-model.txt
1609	0	research/wx1-paper.py
remote: 
remote: Create a pull request for 'tz-80-wx1-paper' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-80-wx1-paper        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-80-wx1-paper -> tz-80-wx1-paper
branch 'tz-80-wx1-paper' set up to track 'origin/tz-80-wx1-paper'.
push exit=0
75a91412a73d56e92f0ead4a9447a5d5361f0e3a	refs/heads/tz-80-wx1-paper
```

```
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/78
pr exit=0
```

**§4.2 separation self-check**, verbatim, run before the report's commit:

```
$ git rev-list origin/main | grep -c 75a91412a73d56e92f0ead4a9447a5d5361f0e3a
0
$ git diff --name-only origin/main origin/tz-80-wx1-paper
deploy/systemd/wx1-paper.service
research/tz80-wx1-paper.py
research/wx1-model.txt
research/wx1-paper.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'; echo $?
1
```

## 4. Gate

| gate | PASS | read | result |
|---|---|---|---|
| §0 | `ready=1`; the stage's six lines; both self-tests; `FINGERPRINT PASS`; H1 to H5, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref | `ready=1`; `6` lines; `SELFTEST PASS: 2 checks`, `SELFTEST PASS: 67 of 67 checks`, `instrument exit=0`, `SELFTEST PASS: 53 checks`, `unit exit=0`; `FINGERPRINT PASS: revision 2026-12-21-h; anchors 6 of 6, 4 re-derived; rows 105: frozen 102 of 102 equal, tracked 2, reported 1`; seven of seven; `NUMBER PASS - 2 of 2`, `refs exit=0` and no ref | **PASS** |
| **B-DEPLOY** | `PROBE PASS: 5 of 5 the rule needs`; `G-UNIT PASS`; `END exit=0` | `PROBE PASS: 5 of 5 the rule needs, 3 of 3 beside it`; `G-UNIT PASS: active, enabled, not restarted, 6 reads of the books`; `B-DEPLOY END exit=0` | **PASS** |
| **G-LIVE** | `6 of 6` | `G-LIVE PASS: 6 of 6`, `live exit=0` | **PASS** |
| **G-PRINT** | three `exit=1` | `G-PRINT IPv4 grep exit=1`, `G-PRINT secret grep exit=1`, `G-PRINT market grep exit=1` | **PASS** |

**§1.6's row the run took:** `B-DEPLOY END exit=0` — **the unit runs; G-LIVE thirty minutes after its start**, which read `6 of 6`. B-DEPLOY ran once, by the Executor; nothing was refused and no block was the Boss's. This run judges none of the rule's results (TZ §4): its reading is a later TZ's, at `14`, `21`, `28` and `42` units.

## 5. Validation

### V1 — §0.0, §0.1's script
`ready=1 ; map ['2026-12-21-h']` (`logs/00-ready.log`); six lines, each its path, lines, bytes and SHA-256 as §0.1's table and map §0 (`logs/01-stage.log`). **Asserted** by the script's `assert`s; its exit `0`.

### V2 — the self-tests
`SELFTEST PASS: 2 checks`, `SELFTEST PASS: 67 of 67 checks`, `instrument exit=0`; `SELFTEST PASS: 53 checks`, `unit exit=0` (`logs/01-selftest.log`); the unit's again where it runs, `SELFTEST PASS: 53 checks` (`logs/32-deploy.log`). **Asserted.**

### V3 — `I0 fingerprint`
`FINGERPRINT PASS: revision 2026-12-21-h; anchors 6 of 6, 4 re-derived; rows 105: frozen 102 of 102 equal, tracked 2, reported 1`. **Asserted.**

### V4 — §0.3, §0.5
H1 to H5, the disk and the memory: seven of seven on the first read, no re-read needed (`logs/03-host-gate.log`); `NUMBER PASS - 2 of 2`; `refs exit=0`, no ref. **Asserted** by the instrument for the number; the host conditions read off the log against the TZ's thresholds.

### V5 — §3.1
`sha256sum` printed §0.1's four hashes; `--numstat` `30 0`, `106 0`, `390 0`, `1609 0`; `push exit=0`; `ls-remote` `75a91412…`, the worktree's `HEAD`; PR #78 opened, `pr exit=0`. **Read** off the logs.

### V6 — B-DEPLOY
`PROBE PASS: 5 of 5 the rule needs, 3 of 3 beside it`, `G-UNIT PASS: active, enabled, not restarted, 6 reads of the books`, `B-DEPLOY END exit=0`. **Read**; each step gated in Appendix E by `fail`, which ends the block `exit=1`.

### V7 — `live`
`G-LIVE PASS: 6 of 6`, `live exit=0`:

- `L1 PASS: systemd: ActiveState=active MainPID=2953409 MemoryPeak=28864512 NRestarts=0 UnitFileState=enabled`
- `L2 PASS: 1 start of this code, no stop, no error of its own`
- `L3 PASS: 345 reads of the books in 1801 s`
- `L4 PASS: 4722 of 4729 event reads whole`
- `L5 PASS: 13 of 13 events of the last read with odds in force`
- `L6 PASS: no hold`

Beside them, deciding nothing: `beside them: 61 events, 43 readings written, the weather centre's own 187 s after their hour at the median; failures by source {'awc': 3, 'history RKSI': 3}`; the record `588704` bytes (`du -sb`). **Read.**

### V8 — §3.3, §3.5
The three earlier directories removed, `exit=1` each (`logs/33-reclaim-scratch.log`); G-PRINT three `exit=1` (`logs/35-print.log`). **Asserted** by `reclaim` and by `grep`'s exit status.

### V9 — every mode
**Recorded, not asserted.** `refused by the hook 0` in every mode of the instrument's. `PEAK` under `48,000,000` in every one: `selftest (instrument)` `37789696`, `fingerprint` `29925376`, `number` `27836416`, `scratch` `27963392`, `reclaim (§3.3)` `29016064`; the unit's `selftest`, `probe` and `live`: `35307520`, `35172352`, `37773312`, `38039552`; the unit's own `MemoryPeak=28864512` at G-UNIT. B-RECLAIM's is in §7.

### V10 — §9
`RECLAIM PASS`, `reclaim exit=0`; `tz80-work exit=1` and the worktree list — §7. **Asserted** by `reclaim`; the rest read.

## 6. What could not be implemented as written

1. **Contract §1 step 2 was not read to the letter.** The Executor read map §0 and its table, §6's rows the header names, and §7 items 273 and 274 in full; of §3's rows, §5's two rows, §7's other named items and §9's O4 and O7 it read only where the TZ quotes them. No step of the run depended on a passage left unread, but the read the contract requires was not complete.
2. **One extra wait.** Beside §3.2's own block — which ran unchanged, in the background, and ended on `B-DEPLOY END exit=0` — the Executor ran a second background command that only waited for `B-DEPLOY END exit=` in `logs/32-deploy.log` and printed its tail. It wrote nothing.
3. **The commit message and the pull request's body** are §3.1's own, verbatim (`gh pr create --fill`), with no other line added.
4. **G-PRINT's three `grep`s read `logs/*` while their output went to `logs/35-print.log`**, so that file was read empty, as the TZ's block is written.
5. **§3.5's re-read of §0.3** prints `ls -la` of the session's parent directory under the read's `echo "$S"` line; `scratchpad.path` was not written again there (no `tee`), since it exists. The command is otherwise §0.3's.

## 7. Reclaim (TZ §9)

1. **The report's draft** was written uncommitted in the primary checkout before B-RECLAIM, naming every log and every staged file by SHA-256 (§1, §3).
2. **B-RECLAIM**: `mode_reclaim`, its output in the scratchpad as `9-reclaim.log`, quoted whole and unfiltered:

```
[2026-12-21T22:10:25Z] reclaim: 5776 report tokens; forensic store holds 3923 files; the Release none: this run publishes no Release proved 0 assets
[2026-12-21T22:10:25Z] reclaim: /root/tz80-work/wt skipped: no file but its HEAD's, and HEAD 75a91412a73d56e92f0ead4a9447a5d5361f0e3a is its upstream's
[2026-12-21T22:10:25Z] R copied 068d0cfdd1b64a735867388fbfba63a1e4268f92122e85a8150d43a3e9ff3e92 /root/btc-forensics/tz80-work--logs--00-ready.log
[2026-12-21T22:10:25Z] R copied cb52036403e6ef98af380c30abcc67e1c433d949bb9d1abee41429229bea50ff /root/btc-forensics/tz80-work--logs--01-selftest.log
[2026-12-21T22:10:25Z] R copied 17af591839dd13f77cdc4eb3d7fd837be6055f660a961e75f1e5cf90ec60e20f /root/btc-forensics/tz80-work--logs--01-stage.log
[2026-12-21T22:10:25Z] R copied efab0c8a790ddf93c6f9661da175e016ad8575359c2d03ad6a299e722bf2f8cb /root/btc-forensics/tz80-work--logs--02-fingerprint.log
[2026-12-21T22:10:25Z] R copied 189f91c48521fd3d5d2650b35685ba0647e5bb3f2ea556f209a733da4947c9e1 /root/btc-forensics/tz80-work--logs--03-host-gate.log
[2026-12-21T22:10:25Z] R copied 99a29e93965b19514faa76b3e0dd5c58b52d9411ff9a21aab2f587e709a01bbf /root/btc-forensics/tz80-work--logs--05-number.log
[2026-12-21T22:10:25Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz80-work--logs--05-refs.log
[2026-12-21T22:10:25Z] R copied 93474de5b494736eeb9a28d76eb9f2a6f015163cb1cc515dfd3ab936519f342f /root/btc-forensics/tz80-work--logs--31-branch.log
[2026-12-21T22:10:25Z] R copied 3b6ac1bf0dc2a5407cb72c8972d21effcdd93d2ac948e036640785c20262e3b3 /root/btc-forensics/tz80-work--logs--31-pr.log
[2026-12-21T22:10:25Z] R copied 19ac9360cb3d4d7223029b1bb28769e95fa6945fc171b9b870cb2bfebcc3d038 /root/btc-forensics/tz80-work--logs--32-deploy.log
[2026-12-21T22:10:25Z] R copied 3d6a6d79861b8e9c74ea3fa54aff8a21b6197f2903f9cb1a90dae5616c48ec70 /root/btc-forensics/tz80-work--logs--32-start.log
[2026-12-21T22:10:25Z] R copied ff0b99d4c99b1d234fd376e3f2b33ee89c933b5ae171678e09938f33d117d78f /root/btc-forensics/tz80-work--logs--33-reclaim-scratch.log
[2026-12-21T22:10:25Z] R copied e81bb43d7453f41510677eebcaad01099abf554e0187c1c6a9799f407c340643 /root/btc-forensics/tz80-work--logs--33-scratch.log
[2026-12-21T22:10:25Z] R copied ce35852209187bf36f4b867814800151066521464795be93780e61b988dc4259 /root/btc-forensics/tz80-work--logs--34-live.log
[2026-12-21T22:10:25Z] R copied d72b7bae83ce34cd4757d4aeba7e7e6918ea591d744c2f6f17480df7f551dff9 /root/btc-forensics/tz80-work--logs--35-host.log
[2026-12-21T22:10:25Z] R copied 59cb8e4a0a02d8b8023cdc7f9912c1c0fdc3189ea5e2f7ebe81f1dc1df7324f3 /root/btc-forensics/tz80-work--logs--35-print.log
[2026-12-21T22:10:25Z] R copied c98d8cae98e4846caef43995a13eab5a52f244cb8bc07461120fb9f1af7d7808 /root/btc-forensics/tz80-work--logs--35-refs.log
[2026-12-21T22:10:25Z] R copied 7f7efa55a930c391d8ca59d0fa83a5c49a98ff3af1e71529daf62adfd61e0e90 /root/btc-forensics/tz80-work--stage--b-deploy.sh
[2026-12-21T22:10:25Z] R copied 7c4b8fd8b1d17d4f8d7a9c2dd9f5e8d8075552c2c34bbbdd1f1f6d65a3a05f3a /root/btc-forensics/tz80-work--stage--deploy--systemd--wx1-paper.service
[2026-12-21T22:10:25Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz80-work--stage--research--tz56-k0-favourite.py
[2026-12-21T22:10:25Z] R copied 11369d70d046c32d93f4931fc25aa529079e805cffe20862904262253f3d44d4 /root/btc-forensics/tz80-work--stage--research--tz80-wx1-paper.py
[2026-12-21T22:10:25Z] R copied 73daf9f89479b1b381ad0465c91bc4ba5ef1ac59d58a030cf9ea9bacf47f7d4e /root/btc-forensics/tz80-work--stage--research--wx1-model.txt
[2026-12-21T22:10:25Z] R copied 1f2a412f92df9c316af081791253b42fe407db19782977a87e52501e483b7578 /root/btc-forensics/tz80-work--stage--research--wx1-paper.py
[2026-12-21T22:10:25Z] RECLAIM PASS: 24 files considered, 23 named by a report, 0 kept by name, 23 copied, 0 already held, 0 left to the Release none: this run publishes no Release that holds them; forensic store 3923 -> 3946 files
[2026-12-21T22:10:25Z] PEAK 28889088 bytes; refused by the hook 0; exit 0
reclaim exit=0
```

3. **B-RECLAIM-OWN**: its output in the scratchpad as `9-own.log`, quoted whole:

```
tz80-work exit=1
/root/btc-5m-twap       2c8c971 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

`tz80-work exit=1`; the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's two. The unit's code `/root/wx1-paper-svc/`, its record `/var/lib/wx1-paper/` and its unit file stay: they are the paper run.

4. **This report** was finished from the logs' forensic copies in `/root/btc-forensics/` (`tz80-work--logs--<name>`) and from B-RECLAIM-OWN's output, then committed and pushed to `main`.
