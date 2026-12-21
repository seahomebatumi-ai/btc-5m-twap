# TZ-79 report — GF1's unit: the informed orders in Kalshi's state gas markets followed live from the Boss's main account, one contract a fill — **GF1 RUNS**

**For the Boss, first:**
1. **GF1 runs** on the Kalshi host since **2026-12-21 15:01:10 UTC** (`since=1797865270`, 19:01 in Batumi), on the main account, subaccount `0`, with a ceiling of the account's cash at its prove, `469283/10000` = **46.9283 USD**; KM1 runs on beside it, untouched.
2. **Its first twenty minutes:** `G-LIVE PASS: 5 of 5` — `6` purchases of one contract each, every one `filled`, no hold, no error, no stop; `19 of 20` whole minutes decided within `10` s, books read `0.14` s after the minute at most.
3. **Your next action:** none on the host. Watch the chat that was K2's: results at 10:00, 16:00 and 22:00 Batumi, «Статус» and «Сделки» on your ask, «Стоп» stops it. The Architect's verdict and the merge of PR #77 are next.

**Canonical filename:** `TZ-79-gf1-unit-report.md`, from the TZ's `TZ-79-gf1-unit.md`. **Executed** 2026-12-21, 14:56 to about 15:30 UTC, on the capture host and the Kalshi host, by Claude Opus 5.5, the model the TZ names. Every figure below is quoted from a line the unit, the instrument or a block printed. Every log under `/root/tz79-work/logs/` is kept in `/root/btc-forensics/` as `tz79-work--logs--<name>` (§7).

## 0. Fingerprint

**Map revision read:** `2026-12-21-d` (map §0's revision string, and line 3). **Anchors read from map §0:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd` and `A6` `729f0bcdbee3` — each equal to the TZ's header. `I0 fingerprint` re-derived `A2`, `A4`, `A5` and `A6` (`logs/02-fingerprint.log`):

```
[2026-12-21T14:57:04Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-21T14:57:04Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-21T14:57:04Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-21T14:57:04Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-21T14:57:04Z] SYSTEM-MAP.md 1335 lines 541050 bytes sha256 0f7ee48c3316a467e9b3acc6bf871f3c013b28372e307357a0f4f7fbaab965b1
[2026-12-21T14:57:04Z] FINGERPRINT PASS: revision 2026-12-21-d; anchors 6 of 6, 4 re-derived; rows 102: frozen 99 of 99 equal, tracked 2, reported 1
```

**Every row of map §0's table**, as `I0 fingerprint` printed it from the primary checkout at `main` `87cfa80`: `102` rows — `99` `frozen`, every one equal; `2` `tracked`; `1` `reported`.

| path | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,335 | 541,050 | `0f7ee48c3316a467e9b3acc6bf871f3c013b28372e307357a0f4f7fbaab965b1` | reported |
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
| `engine/kalshi-attest.py` | 409 | 18,997 | `2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1` | frozen equal |
| `research/tz64-km1-unit.py` | 1,027 | 57,219 | `eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0` | frozen equal |
| `research/tz71a-km1-v2.py` | 1,046 | 58,211 | `eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110` | frozen equal |
| `research/tz72-km1-v3.py` | 1,063 | 59,536 | `3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34` | frozen equal |
| `deploy/systemd/km1-bot.service` | 32 | 1,329 | `4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6` | frozen equal |
| `deploy/systemd/kalshi-attest.service` | 24 | 1,069 | `068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642` | frozen equal |
| `deploy/systemd/kalshi-attest.timer` | 14 | 447 | `64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367` | frozen equal |
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` | frozen equal |
| `advisor/adv3.py` | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` | frozen equal |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` | frozen equal |
| `advisor/selftest-adv3.py` | 256 | 19,111 | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` | frozen equal |
| `.gitignore` | 5 | 252 | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` | tracked |

## 1. Input

Nothing was re-collected; this run reads no dataset. It read the TZ and the map from `main` `87cfa80`, and staged the four appendices with the six committed files beside them by §0.1's script (`logs/01-stage.log`, twelve lines, every one asserted):

```
/root/tz79-work/stage/b-deploy.sh 118 6857 967ce0650f4d4314af170a77c38215015a51e4b878bff954aad51d365664d25c
/root/tz79-work/stage/deploy/systemd/gf1-bot.service 33 1402 013eac0d1d4d5414a214c76fc683aba33f9bdac0f97ce3ecc98dc0ad5b77d1e2
/root/tz79-work/stage/engine/gf1-bot.py 2086 125219 00eae5c8e13a52d0e2d7ca15dbc62d3812e0621e66b687644f4381cb620523cc
/root/tz79-work/stage/engine/gf1-bot.service 33 1402 013eac0d1d4d5414a214c76fc683aba33f9bdac0f97ce3ecc98dc0ad5b77d1e2
/root/tz79-work/stage/engine/k2-bot.py 3012 160168 bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906
/root/tz79-work/stage/engine/km1-bot.py 4127 249043 184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2
/root/tz79-work/stage/engine/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz79-work/stage/engine/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07
/root/tz79-work/stage/engine/tz78-gf0-gas-follow.py 1394 80003 f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c
/root/tz79-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz79-work/stage/research/tz72-km1-v3.py 1063 59536 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34
/root/tz79-work/stage/research/tz79-gf1-unit.py 209 9191 83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9
```

**§0.0** (`logs/00-ready.log`), after `mkdir /root/tz79-work /root/tz79-work/logs` printed `exit=0`:

```
ready=1 ; map ['2026-12-21-d']; 8403746816 bytes free on /var/lib, 5661691000 needed; MemAvailable 189124608, 157499106 needed; 2026-12-21T14:56:57Z
```

**The instrument's self-test before its first use** (`logs/01-selftest.log`):

```
[2026-12-21T14:56:59Z] SELFTEST PASS: 4 checks
[2026-12-21T14:57:01Z] SELFTEST PASS: 67 of 67 checks
[2026-12-21T14:57:01Z] PEAK 39342080 bytes; refused by the hook 0; exit 0
```

**The number** (`logs/05-number.log`) and the refs (`logs/05-refs.log`, no ref printed):

```
[2026-12-21T14:57:04Z] origin/main 87cfa80d2feef59543526075e7a0393c74d218e3: 183 paths under CryptoTZ/ and CryptoReports/; of the number TZ-79-: ['CryptoTZ/TZ-79-gf1-unit.md'] and []
[2026-12-21T14:57:04Z] NUMBER PASS - 2 of 2
[2026-12-21T14:57:04Z] PEAK 29335552 bytes; refused by the hook 0; exit 0
```

```
refs exit=0
```

**The logs**, as they stood before B-RECLAIM (lines, bytes, SHA-256). `logs/32-deploy.log` is the Kalshi host's `/root/tz79-work/logs/60-deploy.log`, copied whole by §3.2's block; the Kalshi host's tree is removed (§7).

| log | lines | bytes | SHA-256 |
|---|---|---|---|
| `logs/00-ready.log` | 1 | 149 | `ed3634d32a524d3f0aa2eaa6467606714eb796379eaf13f578699197d5728a59` |
| `logs/01-selftest.log` | 18 | 1885 | `33a55d7d69a322234fc6ee32256ee27f1c451499c08d1f48f10ff2653f8b08a3` |
| `logs/01-stage.log` | 12 | 1456 | `6e2e7c52e45a04848fe4a60d7e41f1131025eebe22568e854116e2e174310328` |
| `logs/02-fingerprint.log` | 109 | 18875 | `e16f1bdbd83f197d39c1d506544683c14864fcccba4b95aa177f8406fc055228` |
| `logs/03-host-gate.log` | 43 | 1269 | `e492042f9d88281772084c82653baea13619dbf1e2e5e821e649e479b4a6c669` |
| `logs/05-number.log` | 3 | 301 | `5f35167d0c0e4658d3e92bf1f877b6dd6602eebacf62d983189ccd14cc296e5d` |
| `logs/05-refs.log` | 1 | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/06-access.log` | 48 | 2328 | `6e41d878b27ab05dc243711c367e72dedf07a682c220ef8762cd1e707fafcc7e` |
| `logs/06-gf1-selftest.log` | 457 | 83663 | `d6571f8cf3fcd037f1da72768c6c17df609f678d2e8ab1f2affeddfae607874a` |
| `logs/06-logins.log` | 673 | 88454 | `cb2839a3859d1f0c8b24c48c34bc2be77beb6fe0c7f18938906e92026efe7f79` |
| `logs/06-studio.log` | 29 | 3820 | `26850ddeaa2271b74892fcca0c9131290dbf0efb2f55577935aab8a23495b959` |
| `logs/31-branch.log` | 36 | 1852 | `e0c8aee682e795cffe3a98a10735a6f22739b355aa922f259813c7f952dbcca6` |
| `logs/31-pr.log` | 3 | 96 | `52328a8e9d42290667570a10ad3949b08f74bf223d415aa46774a0001b3a2ca6` |
| `logs/32-deploy.log` | 78 | 5950 | `3144060efd11613cb3d5aa79540d96bddf7ebf7b25d900becd318deb73e21ea3` |
| `logs/32-start.log` | 3 | 140 | `467edf30e814847b9c277151b944489dc73c9fdc3c61e118ee4257dd27923a57` |
| `logs/33-reclaim-scratch.log` | 9 | 1001 | `dfdc705a66f93e8cf92e65cb7291dd4f6698f96b60e3d2140761dd60ae1489d9` |
| `logs/33-scratch.log` | 10 | 1056 | `28e979429f2988cbb0aed9150489c98295e6d75ff1afd9fc6f161dc117b39da4` |
| `logs/34-live.log` | 55 | 8051 | `031567cccfb942739826a7991c9ce2d947fa713af7fdf507ff4fb8065eb61ba4` |
| `logs/35-host.log` | 42 | 1158 | `abc4ae6e3a0744f9b8bfbc4871b9875405c5e5b75456a07f636cd4c3500df9e5` |
| `logs/35-print.log` | 3 | 77 | `0d75220915a034509566b47c3e9e571db59a2e81d44d35d63dd2d69f1608561b` |
| `logs/35-refs.log` | 1 | 67 | `a54730dbbd91a6332e096ca0c37a870b30d4a4edbbf241306fa771a6f363f7f1` |
| `logs/9-kalshi.log` | 1 | 24 | `26aafc305e68c61b227d697a67a8e027f0c06195bcf2833f2a255f9f8d9add6e` |

## 2. Measurements

### 2.1 §0.3 — the capture host (`logs/03-host-gate.log`)

```
Mon Dec 21 02:57:08 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     166508 kB
SwapTotal:       3174396 kB
SwapFree:        2439368 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8402579456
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
3889
1
tz78-work exit=1
/root/btc-5m-twap       87cfa80 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/f3927c62-b268-555a-845d-9f9683474917/scratchpad
total 36
drwx------  7 root root  4096 Dec 21 14:56 .
drwx------ 56 root root 12288 Dec 21 14:56 ..
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  3 root root  4096 Dec 21 14:56 3abb23c2-37d3-45fd-88bc-3a141fe4eab8
drwx------  3 root root  4096 Dec 21 07:17 71d2efa6-74b3-49f9-84f7-8837b57514cd
drwx------  5 root root  4096 Dec 21 07:17 b50499bc-8414-5175-9ef9-e22f283e035d
drwx------  5 root root  4096 Dec 21 14:56 f3927c62-b268-555a-845d-9f9683474917
```

H1 one path; H2 `/dev/vda2`, `31612203008`, `grep -c` `10`; H3 `3.12.3`; H4 `1`; the disk `8402579456` available against `5,661,691,000`; the memory `MemAvailable: 166508 kB` = `170,504,192` bytes against `157,499,106` — six of six.

### 2.2 §0.6 — the Kalshi host (`logs/06-access.log`)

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
/root/tz79-work exit=1
/root/gf1-bot-svc exit=1
/var/lib/gf1-bot exit=1
184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2  /root/km1-bot-svc/km1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  /root/km1-bot-svc/k2-bot.py
K2 stop record exit=0
MainPID=0
NRestarts=0
Id=k2-bot.service
ActiveState=failed
UnitFileState=enabled

MainPID=1583591
NRestarts=0
Id=km1-bot.service
ActiveState=active
UnitFileState=enabled
mkdir exit=0
copy exit=0
00eae5c8e13a52d0e2d7ca15dbc62d3812e0621e66b687644f4381cb620523cc  engine/gf1-bot.py
013eac0d1d4d5414a214c76fc683aba33f9bdac0f97ce3ecc98dc0ad5b77d1e2  engine/gf1-bot.service
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  engine/k2-bot.py
184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2  engine/km1-bot.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  engine/tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  engine/tz58-kalshi-host.py
f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c  engine/tz78-gf0-gas-follow.py
967ce0650f4d4314af170a77c38215015a51e4b878bff954aad51d365664d25c  b-deploy.sh
83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9  tz79-gf1-unit.py
3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34  tz72-km1-v3.py
[2026-12-21T14:57:23Z] GF1 gf1-bot.py host, python 3.12.3
[2026-12-21T14:57:23Z] KH1 Ubuntu 24.04 PASS
[2026-12-21T14:57:23Z] KH2 Python 3.12 PASS
[2026-12-21T14:57:23Z] KH3 not the capture host PASS
[2026-12-21T14:57:23Z] KH4 not the live host in Sofia PASS
[2026-12-21T14:57:23Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-12-21T14:57:23Z] KH PASS: 5 of 5
[2026-12-21T14:57:23Z] END host; peak 57499648 bytes; refused 0; lookups 0, requests 0
KH exit=0
```

**G-LOGINS** (`logs/06-logins.log`), its lines `L1` to `L5`, its `ACCOUNT` lines and its last two:

```
[2026-12-21T14:57:42Z] ACCOUNT linuxuser can log in; authorized keys none
[2026-12-21T14:57:42Z] ACCOUNT root can log in; authorized keys ['SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II']
[2026-12-21T14:57:42Z] L1 the journal holds this boot from its first minute PASS
[2026-12-21T14:57:42Z] L2 every acceptance root's from the capture host, by the Executor's key or B-ACCESS's password, or the Boss's own at 15:07:03 PASS
[2026-12-21T14:57:42Z] L3 wtmp read, every network session of this boot from the capture host or the Boss's own login PASS
[2026-12-21T14:57:42Z] L4 root's one authorized key the Executor's PASS
[2026-12-21T14:57:42Z] L5 no other account holds a key PASS
logins exit=0
sessions of another address but the Boss's own of 2026-11-28: 0
```

**The instrument's self-test and `studio` on the Kalshi host** (`logs/06-studio.log`):

```
[2026-12-21T14:57:42Z] SELFTEST PASS: 4 checks
[2026-12-21T14:57:42Z] PEAK 22380544 bytes; refused by the hook 0; exit 0
[2026-12-21T14:57:43Z] HOST `/`: 24566575104 bytes, 7341191168 available
[2026-12-21T14:57:43Z] HOST memory: MemTotal=1002115072 MemAvailable=425996288 SwapTotal=2516578304 SwapFree=1977196544
[2026-12-21T14:57:43Z] HOST km1-bot.service: MainPID=1583591 NRestarts=0 MemoryPeak=184991744 ActiveState=active UnitFileState=enabled
[2026-12-21T14:57:43Z] HOST gf1-bot.service: MainPID=0 NRestarts=0 MemoryPeak=[not set] ActiveState=inactive UnitFileState=
[2026-12-21T14:57:43Z] HOST k2-bot.service: MainPID=0 NRestarts=0 MemoryPeak=0 ActiveState=failed UnitFileState=enabled
[2026-12-21T14:57:43Z] HOST kalshi-attest.timer: ActiveState=active UnitFileState=enabled
[2026-12-21T14:57:43Z] STUDIO installed True: studio-* users 8; units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']; trees ['/srv/studio', '/etc/studio', '/var/lib/studio', '/usr/local/libexec/studio']; Docker True
[2026-12-21T14:57:43Z] STUDIO PASS (1) studio-app.slice's limits, each at or under item 233's: MemoryHigh=419430400 MemoryMax=471859200 MemorySwapMax=1610612736 CPUWeight=20 IOWeight=20
[2026-12-21T14:57:43Z] STUDIO PASS (1) Docker and containerd in it: containerd.service=studio-app.slice docker.service=studio-app.slice
[2026-12-21T14:57:43Z] STUDIO FAIL (2) Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio
[2026-12-21T14:57:43Z] STUDIO PASS (2) / keeps 6 GB: 7341191168 bytes available
[2026-12-21T14:57:43Z] STUDIO PASS (4) no studio-* user in docker: docker: 
[2026-12-21T14:57:43Z] STUDIO PASS (4) Docker's socket root:docker 0660: [432, 0, 'docker']
[2026-12-21T14:57:43Z] STUDIO PASS (4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount outside the studio's paths: 3 containers
[2026-12-21T14:57:43Z] STUDIO PASS (4) one container published, on 80 and 443 alone: studio-caddy-1:[80, 443]
[2026-12-21T14:57:43Z] STUDIO PASS (4) listening beyond loopback: 22, 80 and 443 alone: ports [22, 80, 443]
[2026-12-21T14:57:43Z] STUDIO PASS (5) studio-* users: system, nologin, no SSH key, no sudo: users 8; breaching []; sudoers naming them []
[2026-12-21T14:57:43Z] STUDIO PASS (6) no apt upgrade since 2026-11-28: 76 commands, upgrades []
[2026-12-21T14:57:43Z] STUDIO PASS (6) nothing pip-installed into the system Python: 0 entries []
[2026-12-21T14:57:43Z] STUDIO PASS (7) our drop-ins and K2's unit file byte for byte: 00-btc-5m-twap.conf equal zz-btc-5m-twap-limits.conf equal zz-btc-5m-twap-swap.conf equal k2-bot.service equal
[2026-12-21T14:57:43Z] STUDIO PASS (7) the swap and vm.swappiness: ['/swapfile', 2516582400, True] swappiness 10
[2026-12-21T14:57:43Z] STUDIO PASS (7) time synchronized, the automatic reboot unset: synchronized True, automatic reboot []
[2026-12-21T14:57:43Z] STUDIO read, not judged: boot 2026-11-28T13:23:40Z; uninstall []; the studio's units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']
[2026-12-21T14:57:43Z] G-STUDIO FAIL: 14 of 15 conditions hold - reported to the Boss, not a gate of this run (TZ-72 section 0.6)
[2026-12-21T14:57:43Z] STUDIO READ: a report, which the run goes on past; TZ-72's reader ended 4
[2026-12-21T14:57:43Z] PEAK 22487040 bytes; refused by the hook 0; exit 0
studio exit=0
```

**GF1's self-test** (`logs/06-gf1-selftest.log`, `457` lines; its `FAIL` lines are its own checks' expected failures inside the stand-in), its last lines:

```
[2026-12-21T14:58:16Z] SELFTEST PASS: 74 checks; peak 73068544 bytes; refused 0; lookups 0, requests 0
[2026-12-21T14:58:16Z] END selftest; peak 73068544 bytes; refused 0; lookups 0, requests 0
gf1 selftest exit=0
```

### 2.3 B-DEPLOY (`logs/32-start.log` and `logs/32-deploy.log`, whole)

```
Mon Dec 21 02:58:44 PM UTC 2026
Running as unit: tz79-deploy-1797865125.service; invocation ID: 964c56e3284d41eeb49c9ca069c7741d
run exit=0
```

```
2026-12-21T14:58:45.927Z B-DEPLOY BEGIN pid 1941978
gf1-bot.py: OK
k2-bot.py: OK
km1-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
tz78-gf0-gas-follow.py: OK
gf1-bot.service: OK
[2026-12-21T14:58:46Z] GF1 gf1-bot.py host, python 3.12.3
[2026-12-21T14:58:46Z] KH1 Ubuntu 24.04 PASS
[2026-12-21T14:58:46Z] KH2 Python 3.12 PASS
[2026-12-21T14:58:46Z] KH3 not the capture host PASS
[2026-12-21T14:58:46Z] KH4 not the live host in Sofia PASS
[2026-12-21T14:58:46Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-12-21T14:58:46Z] KH PASS: 5 of 5
[2026-12-21T14:58:46Z] END host; peak 57327616 bytes; refused 0; lookups 0, requests 0
2026-12-21T14:58:46.406Z B-DEPLOY KM1 before: MainPID=1583591 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
2026-12-21T14:58:46.453Z B-DEPLOY K2: MainPID=0 Result=exit-code NRestarts=0 ExecMainStatus=3 ActiveState=failed SubState=failed UnitFileState=enabled its stop record: UNRECONCILED
Removed "/etc/systemd/system/multi-user.target.wants/k2-bot.service".
gf1-bot.py: OK
k2-bot.py: OK
km1-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
tz78-gf0-gas-follow.py: OK
gf1-bot.service: OK
[2026-12-21T14:58:48Z] GF1 gf1-bot.py ready, python 3.12.3
[2026-12-21T14:58:48Z] MemAvailable read 1: 400986112 bytes, floor 201432000
[2026-12-21T14:58:48Z] available on /: 7340281856 bytes, floor 2247483648
[2026-12-21T14:58:55Z] ACCOUNT {'trading': True, 'scopes': ['read', 'write::trade'], 'cash': '469283/10000', 'own_resting': 0, 'series': 50, 'active': 250, 'bot': True}
[2026-12-21T14:58:55Z] R1 the exchange trading PASS
[2026-12-21T14:58:55Z] R2 this key listed, read and write::trade PASS
[2026-12-21T14:58:55Z] R3 the main account's cash on shard 0 at least 35 USD PASS
[2026-12-21T14:58:55Z] R4 none of the unit's own orders resting PASS
[2026-12-21T14:58:55Z] R5 the fifty series at the fee type quadratic PASS
[2026-12-21T14:58:55Z] R6 at least 200 gas markets open PASS
[2026-12-21T14:58:55Z] R7 the bot answers, its chat pinned PASS
[2026-12-21T14:58:55Z] G-READY PASS: 7 of 7
[2026-12-21T14:58:55Z] END ready; peak 57507840 bytes; refused 0; lookups 2, requests 58
2026-12-21T14:58:55.993Z B-DEPLOY G-PROVE: every open gas market's trades read, a hundredth of a contract bought; then the bot asks the Boss in Telegram to press «Стоп»
[2026-12-21T14:58:56Z] GF1 gf1-bot.py prove, python 3.12.3
[2026-12-21T14:58:56Z] MemAvailable read 1: 403066880 bytes, floor 201432000
[2026-12-21T14:58:56Z] available on /: 7340281856 bytes, floor 2247483648
[2026-12-21T14:59:05Z] R1 the exchange trading PASS
[2026-12-21T14:59:05Z] R2 this key listed, read and write::trade PASS
[2026-12-21T14:59:05Z] R3 the main account's cash on shard 0 at least 35 USD PASS
[2026-12-21T14:59:05Z] R4 none of the unit's own orders resting PASS
[2026-12-21T14:59:05Z] R5 the fifty series at the fee type quadratic PASS
[2026-12-21T14:59:05Z] R6 at least 200 gas markets open PASS
[2026-12-21T14:59:05Z] R7 the bot answers, its chat pinned PASS
[2026-12-21T14:59:05Z] G-READY PASS: 7 of 7
[2026-12-21T14:59:59Z] ASK the Boss in Telegram: GF1 · проверка кнопки: нажмите «Стоп» здесь в течение 30 минут. Бот запишет остановку, и его запустят снова — уже работать.
[2026-12-21T15:00:49Z] G-FEED PASS
[2026-12-21T15:00:49Z] G-BOOKS PASS
[2026-12-21T15:00:49Z] G-BUY PASS
[2026-12-21T15:00:49Z] G-FEE PASS
[2026-12-21T15:00:49Z] G-NONE PASS
[2026-12-21T15:00:49Z] G-STOP PASS
[2026-12-21T15:00:49Z] PROVE record prove-1.json: feed {'tapes': 205, 'orders': 675, 'signals': 311, 'behind': 0}; books [100, 100]; bought {'ticker': 'KXAAAGASCDOK-26DEC22-SD', 'side': 'yes', 'price': '49/100', 'fill': '1/100', 'cost': '49/10000', 'fee': '1/5000', 'at_ask': '75', 'ms': 249}; a bid nothing meets: none; drill 49.1 s; stop None
[2026-12-21T15:00:49Z] G-PROVE PASS
[2026-12-21T15:00:49Z] END prove; peak 57397248 bytes; refused 0; lookups 2, requests 296
2026-12-21T15:01:09.626Z B-DEPLOY G-HOLD read: MainPID=0 Result=exit-code NRestarts=0 ExecMainStatus=3 ActiveState=failed SubState=failed UnitFileState=disabled 
[2026-12-21T15:00:50Z] SERVE the stop record stands: drill at 2026-12-21T15:00:49Z; peak 57425920 bytes; refused 0; lookups 0, requests 0
[2026-12-21T15:00:50Z] END serve; peak 57425920 bytes; refused 0; lookups 0, requests 0
2026-12-21T15:01:09.702Z B-DEPLOY G-HOLD PASS
[2026-12-21T15:01:10Z] GF1 gf1-bot.py clear-stop, python 3.12.3
[2026-12-21T15:01:10Z] CLEARED the stop record drill into /var/lib/gf1-bot/stops/1-drill.json; the chat read past 1 update(s)
[2026-12-21T15:01:10Z] END clear-stop; peak 57458688 bytes; refused 0; lookups 1, requests 2
2026-12-21T15:01:10.563Z B-DEPLOY since=1797865270
Created symlink /etc/systemd/system/multi-user.target.wants/gf1-bot.service → /etc/systemd/system/gf1-bot.service.
[2026-12-21T15:01:41Z] GF1 gf1-bot.py unit start, python 3.12.3
[2026-12-21T15:01:41Z] UNIT start MainPID=1943428 NRestarts=0 ExecMainStatus=0 MemoryPeak=46628864 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Mon 2026-12-21 15:01:11 UTC
[2026-12-21T15:01:41Z] UNIT FILE /etc/systemd/system/gf1-bot.service byte for byte the service's copy: True
[2026-12-21T15:01:41Z] END unit; peak 57413632 bytes; refused 0; lookups 0, requests 0
2026-12-21T15:01:41.854Z B-DEPLOY G-UNIT read: MainPID=1943428 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled its stop record: none; its memory.low: 67108864
2026-12-21T15:01:42.010Z B-DEPLOY KM1 after: MainPID=1583591 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
2026-12-21T15:01:42.016Z B-DEPLOY G-UNIT PASS: GF1 runs
2026-12-21T15:01:42.024Z B-DEPLOY END exit=0
```

### 2.4 §3.3 — the directories beside this session (`logs/33-scratch.log`, `logs/33-reclaim-scratch.log`)

```
[2026-12-21T15:02:01Z] running 1479557 started 2026-12-10T13:35:57Z claude
[2026-12-21T15:02:01Z] running 1479567 started 2026-12-10T13:35:59Z claude
[2026-12-21T15:02:01Z] running 1479594 started 2026-12-10T13:36:00Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-21T15:02:01Z] running 1479620 started 2026-12-10T13:36:02Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-21T15:02:01Z] running 2920361 started 2026-12-21T14:56:25Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-21T15:02:01Z] 32911952-a537-47a1-a09b-97a7f24164f4 born 2026-12-10T13:36:02Z: live, process [1479557, 1479567, 1479594, 1479620]
[2026-12-21T15:02:01Z] 3abb23c2-37d3-45fd-88bc-3a141fe4eab8 born 2026-12-21T14:56:26Z: live, process [2920361]
[2026-12-21T15:02:01Z] 71d2efa6-74b3-49f9-84f7-8837b57514cd born 2026-12-21T07:17:16Z: earlier
[2026-12-21T15:02:01Z] b50499bc-8414-5175-9ef9-e22f283e035d born 2026-12-21T07:17:16Z: earlier
[2026-12-21T15:02:01Z] PEAK 29208576 bytes; refused by the hook 0; exit 0
```

```
Mon Dec 21 03:02:06 PM UTC 2026
[2026-12-21T15:02:06Z] PEAK 29470720 bytes; refused by the hook 0; exit 1
[2026-12-21T15:02:06Z] ASSERT reclaim: ['/tmp/claude-0/-root-btc-5m-twap/f3927c62-b268-555a-845d-9f9683474917/71d2efa6-74b3-49f9-84f7-8837b57514cd', '/tmp/claude-0/-root-btc-5m-twap/f3927c62-b268-555a-845d-9f9683474917/b50499bc-8414-5175-9ef9-e22f283e035d']
Mon Dec 21 03:02:18 PM UTC 2026
[2026-12-21T15:02:18Z] reclaim: 5717 report tokens; forensic store holds 3889 files; the Release none: this run publishes no Release proved 0 assets
[2026-12-21T15:02:18Z] RECLAIM PASS: 11 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release none: this run publishes no Release that holds them; forensic store 3889 -> 3889 files
[2026-12-21T15:02:18Z] PEAK 29872128 bytes; refused by the hook 0; exit 0
/tmp/claude-0/-root-btc-5m-twap/71d2efa6-74b3-49f9-84f7-8837b57514cd exit=1
/tmp/claude-0/-root-btc-5m-twap/b50499bc-8414-5175-9ef9-e22f283e035d exit=1
```

The first attempt in `logs/33-reclaim-scratch.log` (15:02:06) named the two directories under the wrong parent; `reclaim` asserted and the `&&` chain removed nothing. The second (15:02:18) is the block as written — see §6.

### 2.5 G-LIVE, `status` and `studio` twenty minutes after the start (`logs/34-live.log`, whole)

```
Mon Dec 21 03:21:10 PM UTC 2026
[2026-12-21T15:21:11Z] GF1 gf1-bot.py live 1797865270, python 3.12.3
[2026-12-21T15:21:11Z] LIVE events since 2026-12-21T15:01:10Z: fill:6 minute:20 result:6 signal:8 start:1
[2026-12-21T15:21:11Z] LIVE event {"bought": 0, "ceil": "469283/10000", "code_sha256": "00eae5c8e13a52d0e2d7ca15dbc62d3812e0621e66b687644f4381cb620523cc", "k": "start", "orders": 2, "t": 1797865272.231}
[2026-12-21T15:21:11Z] LIVE event {"coid": "gf1-24eb9da8d70e00d5", "fill": "1", "http": 201, "k": "result", "ms": 238, "oid": "01a29920...", "price": "9/10", "s": 0.6, "side": "no", "status": "filled", "t": 1797865380.596, "ticker": "KXAAAGASCDFL-26DEC22-LI", "why": null}
[2026-12-21T15:21:11Z] LIVE event {"coid": "gf1-2ee7e57b5d7b1127", "fill": "1", "http": 201, "k": "result", "ms": 232, "oid": "01a29920...", "price": "41/50", "s": 1.06, "side": "no", "status": "filled", "t": 1797865381.064, "ticker": "KXAAAGASCDMS-26DEC22-LD", "why": null}
[2026-12-21T15:21:11Z] LIVE event {"coid": "gf1-55ca7916a82fa725", "fill": "1", "http": 201, "k": "result", "ms": 242, "oid": "01a29920...", "price": "59/100", "s": 1.54, "side": "no", "status": "filled", "t": 1797865381.545, "ticker": "KXAAAGASCDNE-26DEC22-SD", "why": null}
[2026-12-21T15:21:11Z] LIVE event {"ask": "9/10", "coid": "gf1-24eb9da8d70e00d5", "cost": "9/10", "count": "1", "fee": "63/10000", "k": "fill", "side": "no", "t": 1797865388.403, "ticker": "KXAAAGASCDFL-26DEC22-LI"}
[2026-12-21T15:21:11Z] LIVE event {"ask": "41/50", "coid": "gf1-2ee7e57b5d7b1127", "cost": "41/50", "count": "1", "fee": "13/1250", "k": "fill", "side": "no", "t": 1797865388.528, "ticker": "KXAAAGASCDMS-26DEC22-LD"}
[2026-12-21T15:21:11Z] LIVE event {"ask": "59/100", "coid": "gf1-55ca7916a82fa725", "cost": "59/100", "count": "1", "fee": "17/1000", "k": "fill", "side": "no", "t": 1797865388.644, "ticker": "KXAAAGASCDNE-26DEC22-SD"}
[2026-12-21T15:21:11Z] LIVE event {"coid": "gf1-de995f386a612e34", "fill": "1", "http": 201, "k": "result", "ms": 244, "oid": "01a2992e...", "price": "14/25", "s": 0.6, "side": "no", "status": "filled", "t": 1797866280.604, "ticker": "KXAAAGASCDKY-26DEC22-SD", "why": null}
[2026-12-21T15:21:11Z] LIVE event {"coid": "gf1-6e3e276cbf1898f9", "fill": "1", "http": 201, "k": "result", "ms": 250, "oid": "01a2992e...", "price": "77/100", "s": 1.1, "side": "no", "status": "filled", "t": 1797866281.096, "ticker": "KXAAAGASCDUT-26DEC22-SD", "why": null}
[2026-12-21T15:21:11Z] LIVE event {"ask": "14/25", "coid": "gf1-de995f386a612e34", "cost": "14/25", "count": "1", "fee": "173/10000", "k": "fill", "side": "no", "t": 1797866288.405, "ticker": "KXAAAGASCDKY-26DEC22-SD"}
[2026-12-21T15:21:11Z] LIVE event {"ask": "77/100", "coid": "gf1-6e3e276cbf1898f9", "cost": "77/100", "count": "1", "fee": "31/2500", "k": "fill", "side": "no", "t": 1797866288.525, "ticker": "KXAAAGASCDUT-26DEC22-SD"}
[2026-12-21T15:21:11Z] LIVE event {"coid": "gf1-4b9154507cedadd0", "fill": "1", "http": 201, "k": "result", "ms": 249, "oid": "01a29930...", "price": "33/50", "s": 0.54, "side": "no", "status": "filled", "t": 1797866400.541, "ticker": "KXAAAGASCDKY-26DEC22-LD", "why": null}
[2026-12-21T15:21:11Z] LIVE event {"ask": "33/50", "coid": "gf1-4b9154507cedadd0", "cost": "33/50", "count": "1", "fee": "79/5000", "k": "fill", "side": "no", "t": 1797866408.406, "ticker": "KXAAAGASCDKY-26DEC22-LD"}
[2026-12-21T15:21:11Z] LIVE the minutes' books read 0.14 s after them at most; signals seen 32.4 s after their orders at most
[2026-12-21T15:21:11Z] L1 the unit active and running PASS
[2026-12-21T15:21:11Z] L2 no stop record PASS
[2026-12-21T15:21:11Z] L3 one start, this code's; no error, no stop: starts 1, errors 0 PASS
[2026-12-21T15:21:11Z] L4 at least 15 whole minutes decided within 10 s each: 19 of 20 PASS
[2026-12-21T15:21:11Z] L5 no hold: 0 PASS
[2026-12-21T15:21:11Z] G-LIVE PASS: 5 of 5
[2026-12-21T15:21:11Z] END live; peak 57417728 bytes; refused 0; lookups 0, requests 0
live exit=0
[2026-12-21T15:21:12Z] GF1 gf1-bot.py status, python 3.12.3
[2026-12-21T15:21:12Z] STATUS started 2026-12-21T14:59:05Z; ceiling 469283/10000; orders {'none/none': 1, 'prove/filled': 1, 'rule/filled': 6}; settled 0, money 0; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; hold None; stop None
[2026-12-21T15:21:12Z] END status; peak 57454592 bytes; refused 0; lookups 0, requests 0
[2026-12-21T15:21:12Z] HOST `/`: 24566575104 bytes, 7340072960 available
[2026-12-21T15:21:12Z] HOST memory: MemTotal=1002115072 MemAvailable=367472640 SwapTotal=2516578304 SwapFree=1980370944
[2026-12-21T15:21:12Z] HOST km1-bot.service: MainPID=1583591 NRestarts=0 MemoryPeak=184991744 ActiveState=active UnitFileState=enabled
[2026-12-21T15:21:12Z] HOST gf1-bot.service: MainPID=1943428 NRestarts=0 MemoryPeak=46628864 ActiveState=active UnitFileState=enabled
[2026-12-21T15:21:12Z] HOST k2-bot.service: MainPID=0 NRestarts=0 MemoryPeak=0 ActiveState=failed UnitFileState=disabled
[2026-12-21T15:21:12Z] HOST kalshi-attest.timer: ActiveState=active UnitFileState=enabled
[2026-12-21T15:21:12Z] STUDIO installed True: studio-* users 8; units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']; trees ['/srv/studio', '/etc/studio', '/var/lib/studio', '/usr/local/libexec/studio']; Docker True
[2026-12-21T15:21:12Z] STUDIO PASS (1) studio-app.slice's limits, each at or under item 233's: MemoryHigh=419430400 MemoryMax=471859200 MemorySwapMax=1610612736 CPUWeight=20 IOWeight=20
[2026-12-21T15:21:12Z] STUDIO PASS (1) Docker and containerd in it: containerd.service=studio-app.slice docker.service=studio-app.slice
[2026-12-21T15:21:12Z] STUDIO FAIL (2) Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio
[2026-12-21T15:21:12Z] STUDIO PASS (2) / keeps 6 GB: 7340072960 bytes available
[2026-12-21T15:21:12Z] STUDIO PASS (4) no studio-* user in docker: docker: 
[2026-12-21T15:21:12Z] STUDIO PASS (4) Docker's socket root:docker 0660: [432, 0, 'docker']
[2026-12-21T15:21:12Z] STUDIO PASS (4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount outside the studio's paths: 3 containers
[2026-12-21T15:21:12Z] STUDIO PASS (4) one container published, on 80 and 443 alone: studio-caddy-1:[80, 443]
[2026-12-21T15:21:12Z] STUDIO PASS (4) listening beyond loopback: 22, 80 and 443 alone: ports [22, 80, 443]
[2026-12-21T15:21:12Z] STUDIO PASS (5) studio-* users: system, nologin, no SSH key, no sudo: users 8; breaching []; sudoers naming them []
[2026-12-21T15:21:12Z] STUDIO PASS (6) no apt upgrade since 2026-11-28: 76 commands, upgrades []
[2026-12-21T15:21:12Z] STUDIO PASS (6) nothing pip-installed into the system Python: 0 entries []
[2026-12-21T15:21:12Z] STUDIO PASS (7) our drop-ins and K2's unit file byte for byte: 00-btc-5m-twap.conf equal zz-btc-5m-twap-limits.conf equal zz-btc-5m-twap-swap.conf equal k2-bot.service equal
[2026-12-21T15:21:12Z] STUDIO PASS (7) the swap and vm.swappiness: ['/swapfile', 2516582400, True] swappiness 10
[2026-12-21T15:21:12Z] STUDIO PASS (7) time synchronized, the automatic reboot unset: synchronized True, automatic reboot []
[2026-12-21T15:21:12Z] STUDIO read, not judged: boot 2026-11-28T13:23:40Z; uninstall []; the studio's units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']
[2026-12-21T15:21:12Z] G-STUDIO FAIL: 14 of 15 conditions hold - reported to the Boss, not a gate of this run (TZ-72 section 0.6)
[2026-12-21T15:21:12Z] STUDIO READ: a report, which the run goes on past; TZ-72's reader ended 4
[2026-12-21T15:21:12Z] PEAK 22630400 bytes; refused by the hook 0; exit 0
read exit=0
```

B-STOP was not run: G-LIVE read `5 of 5` (§1.6), and `logs/34-stop.log` does not exist.

### 2.6 §3.5 — the closing reads (`logs/35-host.log`, `logs/35-refs.log`, `logs/35-print.log`)

```
Mon Dec 21 03:21:22 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     131772 kB
SwapTotal:       3174396 kB
SwapFree:        2436680 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8369926144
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
3889
1
tz78-work exit=1
/root/btc-5m-twap       87cfa80 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz79-work/wt      2bb0d96 [tz-79-gf1-unit]
/tmp/claude-0/-root-btc-5m-twap/f3927c62-b268-555a-845d-9f9683474917/scratchpad
total 28
drwx------  5 root root  4096 Dec 21 15:02 .
drwx------ 56 root root 12288 Dec 21 14:56 ..
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  3 root root  4096 Dec 21 14:56 3abb23c2-37d3-45fd-88bc-3a141fe4eab8
drwx------  5 root root  4096 Dec 21 14:56 f3927c62-b268-555a-845d-9f9683474917
```

```
2bb0d96fe4df7d18ba240c57c8d5cee438b561f9	refs/heads/tz-79-gf1-unit
```

```
G-PRINT IPv4 grep exit=1
G-PRINT secret grep exit=1
G-PRINT UUID grep exit=1
```

## 3. Publication

| what | value |
|---|---|
| branch | `tz-79-gf1-unit` at `2bb0d96fe4df7d18ba240c57c8d5cee438b561f9`, on `origin` (`logs/31-branch.log`, `logs/35-refs.log`) |
| pull request | #77, `https://github.com/seahomebatumi-ai/btc-5m-twap/pull/77`, open, not merged (`logs/31-pr.log`) |
| Release | none: this TZ publishes none |

The three files on the branch, each new (`--numstat` `N 0`):

| path | lines | bytes | SHA-256 |
|---|---|---|---|
| `engine/gf1-bot.py` | 2,086 | 125,219 | `00eae5c8e13a52d0e2d7ca15dbc62d3812e0621e66b687644f4381cb620523cc` |
| `deploy/systemd/gf1-bot.service` | 33 | 1,402 | `013eac0d1d4d5414a214c76fc683aba33f9bdac0f97ce3ecc98dc0ad5b77d1e2` |
| `research/tz79-gf1-unit.py` | 209 | 9,191 | `83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9` |
```
Preparing worktree (new branch 'tz-79-gf1-unit')
branch 'tz-79-gf1-unit' set up to track 'origin/main'.
HEAD is now at 87cfa80 Add files via upload
00eae5c8e13a52d0e2d7ca15dbc62d3812e0621e66b687644f4381cb620523cc  engine/gf1-bot.py
013eac0d1d4d5414a214c76fc683aba33f9bdac0f97ce3ecc98dc0ad5b77d1e2  deploy/systemd/gf1-bot.service
83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9  research/tz79-gf1-unit.py
[tz-79-gf1-unit 2bb0d96] TZ-79: GF1's unit - following the informed orders in Kalshi's state gas markets, one contract a fill from the main account - engine/gf1-bot.py, deploy/systemd/gf1-bot.service; the run's instrument, research/tz79-gf1-unit.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 3 files changed, 2328 insertions(+)
 create mode 100644 deploy/systemd/gf1-bot.service
 create mode 100644 engine/gf1-bot.py
 create mode 100644 research/tz79-gf1-unit.py
33	0	deploy/systemd/gf1-bot.service
2086	0	engine/gf1-bot.py
209	0	research/tz79-gf1-unit.py
remote: 
remote: Create a pull request for 'tz-79-gf1-unit' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-79-gf1-unit        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-79-gf1-unit -> tz-79-gf1-unit
branch 'tz-79-gf1-unit' set up to track 'origin/tz-79-gf1-unit'.
push exit=0
2bb0d96fe4df7d18ba240c57c8d5cee438b561f9	refs/heads/tz-79-gf1-unit
```

**§4.2 separation self-check**, verbatim, run before the report's commit:

```
$ git rev-list origin/main | grep -c 2bb0d96fe4df7d18ba240c57c8d5cee438b561f9
0
$ git diff --name-only origin/main origin/tz-79-gf1-unit
deploy/systemd/gf1-bot.service
engine/gf1-bot.py
research/tz79-gf1-unit.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
$ echo $?
1
```

## 4. Gate

| gate | PASS | read | result |
|---|---|---|---|
| §0 | `ready=1`; the stage's twelve lines; the self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref; §0.6's access, copy and `KH PASS: 5 of 5`; G-LOGINS | `ready=1`; `12` lines; `SELFTEST PASS: 4 checks` and `67 of 67` here, `SELFTEST PASS: 4 checks` and `studio exit=0` and `SELFTEST PASS: 74 checks`, `gf1 selftest exit=0` there; `FINGERPRINT PASS: revision 2026-12-21-d; anchors 6 of 6, 4 re-derived; rows 102: frozen 99 of 99 equal, tracked 2, reported 1`; six of six; `NUMBER PASS - 2 of 2`, `refs exit=0` and no ref; `access exit=0`, both fingerprints, `exit=1` three times, KM1's two hashes, `K2 stop record exit=0` and K2 `failed`, `mkdir exit=0`, `copy exit=0`, ten hashes, `KH PASS: 5 of 5`, `KH exit=0`; `L1` to `L5` PASS, `logins exit=0`, last line `0` | **PASS** |
| **B-DEPLOY** | `G-READY PASS: 7 of 7`; `G-PROVE PASS`, each of its six gates; `G-HOLD PASS`; `G-UNIT PASS`; `END exit=0` | `G-READY PASS: 7 of 7` (twice: `ready` and the prove's own); `G-FEED`, `G-BOOKS`, `G-BUY`, `G-FEE`, `G-NONE`, `G-STOP` PASS, `G-PROVE PASS`; `G-HOLD PASS`; `G-UNIT PASS: GF1 runs`; `B-DEPLOY END exit=0` | **PASS** |
| **G-LIVE** | `5 of 5` | `G-LIVE PASS: 5 of 5`, `live exit=0` | **PASS** |
| **G-PRINT** | three `exit=1` | `G-PRINT IPv4 grep exit=1`, `G-PRINT secret grep exit=1`, `G-PRINT UUID grep exit=1` | **PASS** |

**§1.6's row the run took:** `B-DEPLOY END exit=0` — **GF1 runs; G-LIVE twenty minutes after its start**, which read `5 of 5`. B-DEPLOY ran once; the Boss pressed «Стоп» `49.1` s after the bot asked. This run judges none of GF1's results (TZ §4): its reading is the unit's, at `7`, `14`, `21` and `28` units.

## 5. Validation

### V1 — §0.0, §0.1's script
`ready=1 ; map ['2026-12-21-d']` (`logs/00-ready.log`); twelve lines, each its path, lines, bytes and SHA-256 as §0.1's table and map §0 (`logs/01-stage.log`). **Asserted** by the script's `assert`s; `stage exit=0`.

### V2 — the self-tests
Capture host: `SELFTEST PASS: 4 checks` and `SELFTEST PASS: 67 of 67 checks` (`logs/01-selftest.log`). Kalshi host: `SELFTEST PASS: 4 checks` (`logs/06-studio.log`); GF1's `SELFTEST PASS: 74 checks; peak 73068544 bytes; refused 0; lookups 0, requests 0` and `gf1 selftest exit=0` (`logs/06-gf1-selftest.log`), in a scope of `MemoryMax=128M`. **Asserted.** The capture host's self-test ended before `fingerprint` and `number` started.

### V3 — `I0 fingerprint`
`FINGERPRINT PASS: revision 2026-12-21-d; anchors 6 of 6, 4 re-derived; rows 102: frozen 99 of 99 equal, tracked 2, reported 1`. **Asserted.**

### V4 — §0.3, §0.5
H1 to H4, the disk and the memory: six of six on the first read, no re-read needed (`logs/03-host-gate.log`); `NUMBER PASS - 2 of 2`; `refs exit=0`, no ref. **Asserted** by the instrument for the number; the host conditions read off the log against the TZ's thresholds.

### V5 — §0.6
`access exit=0`; the Executor's key `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`; the pinned host key `SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI` (RSA and ECDSA beside it); `vultr`, `root`; three `exit=1`; KM1's two files at `184eb36e…` and `bbc0b7ef…`; `K2 stop record exit=0`, K2 `ActiveState=failed`; `mkdir exit=0`, `copy exit=0`; the ten files at §0.1's hashes; `KH PASS: 5 of 5`, `KH exit=0`. G-LOGINS: `L1` to `L5` each PASS, `logins exit=0`, `sessions of another address but the Boss's own of 2026-11-28: 0`. `studio exit=0`. **Asserted** by `mode_host` and `mode_logins`; the shell's lines read.

### V6 — §3.1
`sha256sum` printed §0.1's three hashes; `--numstat` `33 0`, `2086 0`, `209 0`; `push exit=0`; `ls-remote` `2bb0d96f…`, the worktree's `HEAD`; PR #77 opened, `pr exit=0`. **Read** off the logs.

### V7 — B-DEPLOY
`G-READY PASS: 7 of 7`, `G-PROVE PASS`, `G-HOLD PASS`, `G-UNIT PASS: GF1 runs`, `B-DEPLOY END exit=0`. **Read**; each step gated in Appendix D by `fail`, which ends the block `exit=1`.

### V8 — `live`
`G-LIVE PASS: 5 of 5`, `live exit=0`. **Read.**

### V9 — §3.3, §3.5
Both earlier directories removed, `exit=1` each (`logs/33-reclaim-scratch.log`); G-PRINT three `exit=1` (`logs/35-print.log`). **Asserted** by `reclaim` and by `grep`'s exit status.

### V10 — every mode of the instrument's
**Recorded, not asserted.** `refused by the hook 0` in every mode. `PEAK` under `65,679,360` in every one: capture host `selftest` `39342080`, `fingerprint` `31432704`, `number` `29335552`, `scratch` `29208576`, `reclaim` (§3.3) `29470720` and `29872128`; Kalshi host `selftest` `22380544`, `studio` `22487040` and `22630400`. B-RECLAIM's is in §7.

### V11 — §9
`RECLAIM PASS`, `reclaim exit=0`; `kalshi tz79-work exit=1` (`logs/9-kalshi.log`); `tz79-work exit=1` on the capture host and the worktree list — §7. **Asserted** by `reclaim`; the rest read.

## 6. What could not be implemented as written

1. **B-RECLAIM-SCRATCH, the first attempt, was the Executor's error.** At 15:02:06 the Executor filled the block's directories under the scratchpad's own parent (`…/f3927c62-…/71d2efa6-…`) instead of the parent `scratch` read (`/tmp/claude-0/-root-btc-5m-twap/`). `reclaim` asserted (`ASSERT reclaim`, exit `1`) and the `&&` chain stopped before `rm -rf`, so nothing was removed. At 15:02:18 the same block ran with the directories `scratch` named, and printed `RECLAIM PASS` and `exit=1` for each. Both attempts stand in `logs/33-reclaim-scratch.log`.
2. **G-STUDIO reads 14 of 15**, at §0.6 and at G-LIVE alike, and gates nothing (TZ §0.6). Condition **(2)** fails: `Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio`. This is for the Boss to give the studio's architect.
3. **The capture host's memory at the closing read** (`logs/35-host.log`, 15:21:22) was `MemAvailable: 131772 kB`, under §0.4's `157,499,106`. §3.5 re-reads §0.3's commands and gives them no threshold; the gate read at 14:57:08 was `166508 kB`. Recorded.
4. **GF1's self-test peaked at `73068544` bytes**, inside its scope's `MemoryMax=128M`, as §0.4 expects (`73,039,872` in the Architect's runs). V10 binds the instrument's modes alone; GF1's own peaks are printed in §2.
5. **The commit message and the pull request's body** are §3.1's own, verbatim (`gh pr create --fill`), with no other line added.
6. **G-PRINT's three `grep`s read `logs/*` while their output went to `logs/35-print.log`**, so that file was read empty, as the TZ's block is written.
7. **`logs/34-stop.log` was not written**, because B-STOP was not called for. With it and the Kalshi host's own `60-deploy.log` (copied as `logs/32-deploy.log`), these are the TZ's `24` logs: `22` under `logs/` here.

## 7. Reclaim (TZ §9)

1. **The Kalshi host** (`logs/9-kalshi.log`): `kalshi tz79-work exit=1`. GF1's code and record, and KM1's, K2's, the reader's and the studio's, stay.
2. **The report's draft** was written uncommitted in the primary checkout before B-RECLAIM, naming every log and every staged file by SHA-256.
3. **B-RECLAIM**: `mode_reclaim`, its output in the scratchpad as `9-reclaim.log`, quoted whole and unfiltered:

```
[2026-12-21T15:22:56Z] reclaim: 5751 report tokens; forensic store holds 3889 files; the Release none: this run publishes no Release proved 0 assets
[2026-12-21T15:22:56Z] reclaim: /root/tz79-work/wt skipped: no file but its HEAD's, and HEAD 2bb0d96fe4df7d18ba240c57c8d5cee438b561f9 is its upstream's
[2026-12-21T15:22:56Z] R copied ed3634d32a524d3f0aa2eaa6467606714eb796379eaf13f578699197d5728a59 /root/btc-forensics/tz79-work--logs--00-ready.log
[2026-12-21T15:22:56Z] R copied 33a55d7d69a322234fc6ee32256ee27f1c451499c08d1f48f10ff2653f8b08a3 /root/btc-forensics/tz79-work--logs--01-selftest.log
[2026-12-21T15:22:56Z] R copied 6e2e7c52e45a04848fe4a60d7e41f1131025eebe22568e854116e2e174310328 /root/btc-forensics/tz79-work--logs--01-stage.log
[2026-12-21T15:22:56Z] R copied e16f1bdbd83f197d39c1d506544683c14864fcccba4b95aa177f8406fc055228 /root/btc-forensics/tz79-work--logs--02-fingerprint.log
[2026-12-21T15:22:56Z] R copied e492042f9d88281772084c82653baea13619dbf1e2e5e821e649e479b4a6c669 /root/btc-forensics/tz79-work--logs--03-host-gate.log
[2026-12-21T15:22:56Z] R copied 5f35167d0c0e4658d3e92bf1f877b6dd6602eebacf62d983189ccd14cc296e5d /root/btc-forensics/tz79-work--logs--05-number.log
[2026-12-21T15:22:56Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz79-work--logs--05-refs.log
[2026-12-21T15:22:56Z] R copied 6e41d878b27ab05dc243711c367e72dedf07a682c220ef8762cd1e707fafcc7e /root/btc-forensics/tz79-work--logs--06-access.log
[2026-12-21T15:22:56Z] R copied d6571f8cf3fcd037f1da72768c6c17df609f678d2e8ab1f2affeddfae607874a /root/btc-forensics/tz79-work--logs--06-gf1-selftest.log
[2026-12-21T15:22:56Z] R copied cb2839a3859d1f0c8b24c48c34bc2be77beb6fe0c7f18938906e92026efe7f79 /root/btc-forensics/tz79-work--logs--06-logins.log
[2026-12-21T15:22:56Z] R copied 26850ddeaa2271b74892fcca0c9131290dbf0efb2f55577935aab8a23495b959 /root/btc-forensics/tz79-work--logs--06-studio.log
[2026-12-21T15:22:56Z] R copied e0c8aee682e795cffe3a98a10735a6f22739b355aa922f259813c7f952dbcca6 /root/btc-forensics/tz79-work--logs--31-branch.log
[2026-12-21T15:22:56Z] R copied 52328a8e9d42290667570a10ad3949b08f74bf223d415aa46774a0001b3a2ca6 /root/btc-forensics/tz79-work--logs--31-pr.log
[2026-12-21T15:22:56Z] R copied 3144060efd11613cb3d5aa79540d96bddf7ebf7b25d900becd318deb73e21ea3 /root/btc-forensics/tz79-work--logs--32-deploy.log
[2026-12-21T15:22:56Z] R copied 467edf30e814847b9c277151b944489dc73c9fdc3c61e118ee4257dd27923a57 /root/btc-forensics/tz79-work--logs--32-start.log
[2026-12-21T15:22:56Z] R copied dfdc705a66f93e8cf92e65cb7291dd4f6698f96b60e3d2140761dd60ae1489d9 /root/btc-forensics/tz79-work--logs--33-reclaim-scratch.log
[2026-12-21T15:22:56Z] R copied 28e979429f2988cbb0aed9150489c98295e6d75ff1afd9fc6f161dc117b39da4 /root/btc-forensics/tz79-work--logs--33-scratch.log
[2026-12-21T15:22:56Z] R copied 031567cccfb942739826a7991c9ce2d947fa713af7fdf507ff4fb8065eb61ba4 /root/btc-forensics/tz79-work--logs--34-live.log
[2026-12-21T15:22:56Z] R copied abc4ae6e3a0744f9b8bfbc4871b9875405c5e5b75456a07f636cd4c3500df9e5 /root/btc-forensics/tz79-work--logs--35-host.log
[2026-12-21T15:22:56Z] R copied 0d75220915a034509566b47c3e9e571db59a2e81d44d35d63dd2d69f1608561b /root/btc-forensics/tz79-work--logs--35-print.log
[2026-12-21T15:22:56Z] R copied a54730dbbd91a6332e096ca0c37a870b30d4a4edbbf241306fa771a6f363f7f1 /root/btc-forensics/tz79-work--logs--35-refs.log
[2026-12-21T15:22:56Z] R copied 26aafc305e68c61b227d697a67a8e027f0c06195bcf2833f2a255f9f8d9add6e /root/btc-forensics/tz79-work--logs--9-kalshi.log
[2026-12-21T15:22:56Z] R copied 967ce0650f4d4314af170a77c38215015a51e4b878bff954aad51d365664d25c /root/btc-forensics/tz79-work--stage--b-deploy.sh
[2026-12-21T15:22:56Z] R copied 013eac0d1d4d5414a214c76fc683aba33f9bdac0f97ce3ecc98dc0ad5b77d1e2 /root/btc-forensics/tz79-work--stage--deploy--systemd--gf1-bot.service
[2026-12-21T15:22:56Z] R copied 00eae5c8e13a52d0e2d7ca15dbc62d3812e0621e66b687644f4381cb620523cc /root/btc-forensics/tz79-work--stage--engine--gf1-bot.py
[2026-12-21T15:22:56Z] R copied 013eac0d1d4d5414a214c76fc683aba33f9bdac0f97ce3ecc98dc0ad5b77d1e2 /root/btc-forensics/tz79-work--stage--engine--gf1-bot.service
[2026-12-21T15:22:56Z] R copied bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 /root/btc-forensics/tz79-work--stage--engine--k2-bot.py
[2026-12-21T15:22:56Z] R copied 184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2 /root/btc-forensics/tz79-work--stage--engine--km1-bot.py
[2026-12-21T15:22:56Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz79-work--stage--engine--tz56-k0-favourite.py
[2026-12-21T15:22:56Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz79-work--stage--engine--tz58-kalshi-host.py
[2026-12-21T15:22:56Z] R copied f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c /root/btc-forensics/tz79-work--stage--engine--tz78-gf0-gas-follow.py
[2026-12-21T15:22:56Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz79-work--stage--research--tz56-k0-favourite.py
[2026-12-21T15:22:56Z] R copied 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34 /root/btc-forensics/tz79-work--stage--research--tz72-km1-v3.py
[2026-12-21T15:22:56Z] R copied 83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9 /root/btc-forensics/tz79-work--stage--research--tz79-gf1-unit.py
[2026-12-21T15:22:56Z] RECLAIM PASS: 34 files considered, 34 named by a report, 0 kept by name, 34 copied, 0 already held, 0 left to the Release none: this run publishes no Release that holds them; forensic store 3889 -> 3923 files
[2026-12-21T15:22:56Z] PEAK 29859840 bytes; refused by the hook 0; exit 0
reclaim exit=0
```

4. **B-RECLAIM-OWN**: its output in the scratchpad as `9-reclaim-own.log`, quoted whole:

```
tz79-work exit=1
/root/btc-5m-twap       87cfa80 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

`tz79-work exit=1`; the worktree list holds the primary checkout and `/root/btc-recorder-svc` alone, map §3's two.

5. **This report** was finished from the logs' forensic copies in `/root/btc-forensics/` (`tz79-work--logs--<name>`) and from B-RECLAIM-OWN's output, then committed and pushed to `main`.
