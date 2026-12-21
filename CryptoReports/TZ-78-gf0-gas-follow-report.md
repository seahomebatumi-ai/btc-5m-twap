# TZ-78 report — GF0's gate: following the informed orders in Kalshi's fifty state gas markets, by days — **EARN**

**Canonical filename:** `TZ-78-gf0-gas-follow-report.md`, from the TZ's `TZ-78-gf0-gas-follow.md`. **Executed** 2026-12-21, 07:17 to about 07:40 UTC, on the capture host, by Claude Opus 5.5, the model the TZ names. **Reading: EARN.** Over 7 units, t against 0 is `4.744039` and t against 1 cent is `4.110038`, beside the critical t `4.3168271036333728997` (6 df, `1/400`). All 7 units are above 0. By the TZ's §1 decisions, the next step is **GF1, the robot's TZ**, which the Architect writes after the verdict.

Every figure below is quoted from a log line the instrument or the reference printed. Every log under `/root/tz78-work/logs/` is kept in `/root/btc-forensics/` as `tz78-work--logs--<name>` (§9).

## 0. Fingerprint

**Map revision read:** `2026-12-21-a` (map §0's revision string, and line 3). **Anchors read from map §0:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd` and `A6` `729f0bcdbee3`. Each equals the TZ's header. `I0 fingerprint` re-derived `A2`, `A4`, `A5` and `A6` (`logs/02-fingerprint.log`):

```
[2026-12-21T07:18:06Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-21T07:18:06Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-21T07:18:06Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-21T07:18:06Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-21T07:18:06Z] SYSTEM-MAP.md                                      1326 lines   520657 bytes d47de2b4916f3e4fea6ae70826b6fc9e4ddf0ea64adfa16db7593d4a8e1c2eb8 reported
[2026-12-21T07:18:06Z] SYSTEM-MAP.md 1326 lines 520657 bytes sha256 d47de2b4916f3e4fea6ae70826b6fc9e4ddf0ea64adfa16db7593d4a8e1c2eb8
[2026-12-21T07:18:06Z] FINGERPRINT PASS: revision 2026-12-21-a; anchors 6 of 6, 4 re-derived; rows 101: frozen 98 of 98 equal, tracked 2, reported 1
```

`engine/km1-bot.py` reads frozen at `184eb36e…` and `research/tz77-km1-v4.py` at `16bcd40c…`. Pull request #75 was merged before this upload (`15f75c1`).

**Every row of map §0's table**, as `I0 fingerprint` printed it from the primary checkout at `main` `37b4288`. There are 101 rows: 98 `frozen`, every one equal; 2 `tracked`; 1 `reported`.

| path | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,326 | 520,657 | `d47de2b4916f3e4fea6ae70826b6fc9e4ddf0ea64adfa16db7593d4a8e1c2eb8` | reported |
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

### §0.0 to §0.5 — the gates before the work

- **§0.0:** `mkdir /root/tz78-work /root/tz78-work/logs; echo "exit=$?"` printed `exit=0` (`logs/00-mkdir.log`).
- **§0.1:** the staging script ran verbatim (`logs/01-stage.log`):

```
/root/tz78-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz78-work/stage/research/tz78-gf0-gas-follow.py 1394 80003 f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c
/root/tz78-work/stage/tz78-reference.py 177 8061 e4699069bf8f57363415890d5297bdc476ee874d504a82703e82eb240b2e56e6
exit=0
```

- **§0.3, the host gate** (`logs/03-host-gate.log`, quoted whole):

```
Mon Dec 21 07:18:11 AM UTC 2026
1797837491
1
MemTotal:         978640 kB
MemAvailable:     195144 kB
SwapTotal:       3174396 kB
SwapFree:        2455360 kB
2026-08-02 07:24:32
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8416129024
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
MainPID=0
NRestarts=0
Id=btc-recorder.service
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

MainPID=0
NRestarts=0
Id=btc-rewardbook.service
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

Id=btc-rewardbook-archive.timer
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

MainPID=2495523
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-18 06:24:33 UTC

MainPID=2495552
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-18 06:24:36 UTC
disabled
exit=1
2094384334	/var/lib/btc-recorder
608961281	/var/lib/btc-rewardbook
1014102379	/root/btc-forensics
3841
1
/root/btc-5m-twap       37b4288 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/b50499bc-8414-5175-9ef9-e22f283e035d/scratchpad
total 40
drwx------  8 root root  4096 Dec 21 07:17 .
drwx------ 56 root root 12288 Dec 21 07:17 ..
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  4 root root  4096 Dec 20 17:36 3be2b803-249e-4bc1-8d65-c33375b29d0d
drwx------  3 root root  4096 Dec 20 17:32 53d069ca-888b-4ade-be38-52b9d7ccf03e
drwx------  3 root root  4096 Dec 21 07:17 71d2efa6-74b3-49f9-84f7-8837b57514cd
drwx------  5 root root  4096 Dec 21 07:17 b50499bc-8414-5175-9ef9-e22f283e035d
drwx------  5 root root  4096 Dec 20 17:32 fecc9991-1faf-5f92-9002-13a92ae97ca2
```

H1 printed one path. H2: source `/dev/vda2`, size `31612203008`, and `grep -c` printed `10`. H3: `3.12.3`. H4: `1`. **Memory gate:** `MemAvailable` at the first read was 195,144 kB = `199,827,456` bytes, at least `157,499,106`, so the four-reread loop was not needed. **Disk gate:** avail `8,416,129,024`, at least `5,661,691,000`. **Free space over the floor:** `8,416,129,024 − 4,361,691,000 = 4,054,438,024` bytes. All six PASS. `telemetry-watch.service` read `disabled` (`exit=1`).

- **§0.5, NUMBER** (`logs/05-number.log`):

```
[2026-12-21T07:18:24Z] origin/main 37b4288cbfaa2d05ba789ee6dacb72b10c72b50c: 181 paths under CryptoTZ/ and CryptoReports/; of the number TZ-78-: ['CryptoTZ/TZ-78-gf0-gas-follow.md'] and []
[2026-12-21T07:18:24Z] NUMBER PASS - 2 of 2
```

**Refs** (`logs/05-refs.log`, from `git ls-remote origin` → `logs/05-refs-raw.txt`):

```
git -C /root/btc-5m-twap ls-remote origin -> exit=0, 397 lines, read 2026-12-21T07:18:35Z
counts by prefix:
      1 HEAD
     52 refs/heads
     74 refs/pull
    270 refs/tags
HEAD and main:
37b4288cbfaa2d05ba789ee6dacb72b10c72b50c	HEAD
37b4288cbfaa2d05ba789ee6dacb72b10c72b50c	refs/heads/main
heads tz-*: 51
pull head refs: 74; pull merge refs: 0
tags pairbook-streams-*: 59; rewardbook-streams-*: 196; other tag lines: 15
other tag lines:
d3251aa2bd312409f7b096bfd5968f3bedbd1be5	refs/tags/tz-01a-dataset
ea9290b92b9fa50c22d0560d5d01dfa392af44df	refs/tags/tz-01a-dataset^{}
e299d4e45f48b7efaa8cb18bd54b139fc0627630	refs/tags/tz-27-pairbook-streams
bce5a85be7850a33f95192265b916cc9c5e0aaf1	refs/tags/tz-27-pairbook-streams^{}
ab0a8be170786ee9b4c9bfd18ed5a522db669932	refs/tags/tz-44-l0-inputs
01756f665893096ab38ae10dfbe58f074f8fb648	refs/tags/tz-45-l0-rule-w-inputs
bf391748e2f975a579a4abf15b3bffc067799937	refs/tags/tz-56a-k0-inputs
c4877a97f5ae818723d55838773376b4b3d99ea7	refs/tags/tz-57-k0-poly-inputs
595e35cb762e330b913dad7b03896cf7d17d47a0	refs/tags/tz-60-k0-poly-inputs
1a6bbd9d8d0bbbd9e61f385571ecc9daa64b65de	refs/tags/tz-62-km0-inputs
c0aff9652bd0ec2e6a3b2370de2baf24cb21b9e7	refs/tags/tz-63a-k2-records
b4617d7c735a0e9e13967be3fad06b145c530f44	refs/tags/tz-64-k2-records
1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2	refs/tags/tz-74-pm0-inputs
7de35b7e9185addb07b1c6bc3c62d390beddc72f	refs/tags/tz-75-pm1-inputs
22a8d139d3968c4954f40a93800f014791903c04	refs/tags/tz-77-km1-records
lines beyond map section 1's read of 2026-12-16 (387 lines; heads, pulls 72 on, tags tz-74 on):
ddeff5633cfc302318319fd59c25331fd0dc0403	refs/heads/tz-70a-capture-host-ssh
1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2	refs/heads/tz-74-pm0-maker
7de35b7e9185addb07b1c6bc3c62d390beddc72f	refs/heads/tz-75-pm1-weather
22a8d139d3968c4954f40a93800f014791903c04	refs/heads/tz-77-km1-v4
1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2	refs/pull/72/head
7de35b7e9185addb07b1c6bc3c62d390beddc72f	refs/pull/73/head
ddeff5633cfc302318319fd59c25331fd0dc0403	refs/pull/74/head
22a8d139d3968c4954f40a93800f014791903c04	refs/pull/75/head
1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2	refs/tags/tz-74-pm0-inputs
7de35b7e9185addb07b1c6bc3c62d390beddc72f	refs/tags/tz-75-pm1-inputs
22a8d139d3968c4954f40a93800f014791903c04	refs/tags/tz-77-km1-records
tz-78 refs (BLOCKED if any): 0
main carries revision 2026-12-21-a: 1
```

Against map §1's read of 2026-12-16 (387 lines): +4 heads (`tz-70a`, `tz-74`, `tz-75`, `tz-77`), +4 `refs/pull/N/head` (72 to 75), +3 tags (`tz-74-pm0-inputs`, `tz-75-pm1-inputs`, `tz-77-km1-records`), and PR #71's merge ref is gone: 387 + 11 − 1 = 397. No `tz-78` ref existed. `main` carries revision `2026-12-21-a`.

## 1. Input

**Nothing was re-collected from an earlier run, and nothing earlier was reused.** This run requested every venue reply on 2026-12-21 and kept it before using it. Inputs: the TZ file `CryptoTZ/TZ-78-gf0-gas-follow.md` (2,377 lines) at `main` `37b4288`, and the map, §0 above.

**Staged by §0.1** (`logs/01-stage.log`); each is equal to the TZ's §0.1 table:

| staged file | lines | bytes | SHA-256 |
|---|---|---|---|
| `research/tz78-gf0-gas-follow.py` | 1,394 | 80,003 | `f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c` |
| `tz78-reference.py` | 177 | 8,061 | `e4699069bf8f57363415890d5297bdc476ee874d504a82703e82eb240b2e56e6` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

The worktree's two research files are at the same hashes (`logs/31-branch.log`).

**The kept replies:** each reply is one gzip member holding url, bytes, SHA-256 and body.

| file | bytes | SHA-256 | replies |
|---|---|---|---|
| `run/raw-frame-kalshi.jsonl.gz` | 173,682 | `304abebc3d003027549e12d94722463d93f7ab6d44ca8dea414aaf1e11925f1f` | 50 listing pages |
| `run/raw-census-kalshi.jsonl.gz` | 3,610,882 | `6a390da91cdbd31750b47e3810e4863c3809941c8e3770e374684a4fd5729ed2` | 1,963 trade and candle requests |
| `rehearsal/raw-frame-kalshi.jsonl.gz` | 74,730 | `961515f7b008d2cf1cf248743e07f20d5f85d2f2c4bbf98e3afb04c14df98e4e` | 50 listing pages |
| `rehearsal/raw-census-kalshi.jsonl.gz` | 383,883 | `ee01c78995bbb3f85e317b88bba8362ad4f8eb45a34165b35691c9a14351d37f` | 282 requests |
| `rehearsal/raw-frame-kalshi.jsonl.gz.idx` | 294 | `49d6fbdc80f19e35e693f9a398a7d9e7ec5881f40420865b7d7561e3f18e1bcc` | index |
| `rehearsal/raw-census-kalshi.jsonl.gz.idx` | 1,760 | `cdc4e42ab3888ecc3777e6fe70be587a022f1cd7f167e8de43db7519f096f518` | index |

**Derived files:**

- `run/frame-kalshi.jsonl`: `328,367` bytes, SHA-256 `142a80b2cd42fa7edb18bca21e11526007ec2b4734f9407694367aea23659cff`, 1,693 rows.
- `run/census-kalshi.jsonl`: `5,314,461` bytes, SHA-256 `f9cd1c443ca3c7cbb256e0aea6ca8818d9a367480795758f1d4178b40c7c2a42`, 1,693 lines.
- Each is recorded in `state.json`, and `recensus` rebuilt each byte for byte (§5 V8).
- The rehearsal's `rehearsal/frame-kalshi.jsonl` is `47,671` bytes, `84134904304d432524dba13148737f196b22809671194e5419467f85d5014e26`; its `rehearsal/census-kalshi.jsonl` is `481,219` bytes, `906304e4f487c1046a9d2e8582356170ff02ce29486d470229c60fa6b19c89f3`.

**Files this report names by SHA-256** (TZ §8):

| file | bytes | SHA-256 |
|---|---|---|
| `state.json` | 2,065 | `e1d542d6266d51d5d19f3533ef695a5b6476716954e4941075bc0a6e03c0d100` |
| `read-ledger.jsonl` (9 lines) | 1,922 | `fa2343d9ddec2099bb4b324b05bbd469c0cbb4e1e358cd48e2081a53dc673d18` |
| `release-set.json` | 1,570 | `8641bc57b8b3426c12d122b50fe2d1eaf40fb6aa6d4978ea2d10a70c262aa51f` |
| `release-notes.md` | 547 | `0deb099f707f19fa7b8fbf8637d7fd68bf09b075bbe1d01b93947a409b29ec18` |
| `verify.json` | 2,946 | `2800db48e71092ab09e8586695c6cd7b03f80068297ac9b71024bb104c911fe3` |
| `run/score.json` | 26,235 | `d1ee9bd692eea76072cfe0ef58bd96f4cf678556c44866e2c8d31a1874f70d54` |
| `rehearsal/instrument.json` | 714 | `583aad66c285c3b4e948d25b331663aca80b81bdee2530156887a5c2a968638b` |
| `rehearsal/reference.json` | 714 | `583aad66c285c3b4e948d25b331663aca80b81bdee2530156887a5c2a968638b` |

The two figure files hold the same bytes.

## 2. Measurements

### 2.1 G-REHEARSAL — 2026-12-13: the instrument's eleven figures and the reference's

`I rehearse` (`logs/35-rehearse.log`; the 4 lines `answered 429` are left out here and kept in the log):

```
[2026-12-21T07:19:12Z] read ledger: {"at": "2026-12-21T07:19:12Z", "at_ns": 1797837552310164875, "file_sha256": "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c", "head": "77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38", "mode": "rehearse"}
[2026-12-21T07:19:12Z] MemAvailable 258744320 bytes, floor 157499106; free 8384876544 bytes, gate 5661691000
[2026-12-21T07:19:35Z] wrote /root/tz78-work/rehearsal/frame-kalshi.jsonl 47671 bytes sha256 84134904304d432524dba13148737f196b22809671194e5419467f85d5014e26
[2026-12-21T07:19:35Z] rehearsal frame: 246 rows; others {'volume': 4}; 50 pages, 0 replayed, 50 new, 24 s; markets by day {'2026-12-13T00:00:00Z': 250}
[2026-12-21T07:20:49Z] wrote /root/tz78-work/rehearsal/census-kalshi.jsonl 481219 bytes sha256 906304e4f487c1046a9d2e8582356170ff02ce29486d470229c60fa6b19c89f3
[2026-12-21T07:20:49Z] rehearsal census: 246 rows, 906 trades, 0 block trades, 702 orders, 255 signals, 15 fills; 282 requests, 0 replayed, 282 new, 73 s
[2026-12-21T07:20:49Z] rehearsal retries {'api.elections.kalshi.com': 4}, requests {'api.elections.kalshi.com': 332}
[2026-12-21T07:20:49Z] rehearsal rows       246
[2026-12-21T07:20:49Z] rehearsal reasons    {'volume': 4}
[2026-12-21T07:20:49Z] rehearsal requests   332
[2026-12-21T07:20:49Z] rehearsal trades     906
[2026-12-21T07:20:49Z] rehearsal blocks     0
[2026-12-21T07:20:49Z] rehearsal orders     702
[2026-12-21T07:20:49Z] rehearsal signals    255
[2026-12-21T07:20:49Z] rehearsal fills      15
[2026-12-21T07:20:49Z] rehearsal won        15
[2026-12-21T07:20:49Z] rehearsal digest     58f591eb9ef1343ec56d43a40ce0712286a290cc13f32071e37cc62dd43564e9
[2026-12-21T07:20:49Z] rehearsal day_mean   13729/78125
[2026-12-21T07:20:49Z] rehearsal: the day's mean money a fill 0.175731200000 over 15 fills (recorded)
[2026-12-21T07:20:49Z] wrote /root/tz78-work/rehearsal/instrument.json 714 bytes sha256 583aad66c285c3b4e948d25b331663aca80b81bdee2530156887a5c2a968638b
[2026-12-21T07:20:49Z] rehearsal: 11 figures and 4 kept-reply files written for agree
[2026-12-21T07:20:49Z] malloc tuned: True
[2026-12-21T07:20:49Z] peak memory of this run: 39964672 bytes
[2026-12-21T07:20:49Z] opens, requests and processes refused: 0
exit=0
```

`R` (`logs/35-reference.log`):

```
reference rows       246
reference reasons    {'volume': 4}
reference requests   332
reference trades     906
reference blocks     0
reference orders     702
reference signals    255
reference fills      15
reference won        15
reference digest     58f591eb9ef1343ec56d43a40ce0712286a290cc13f32071e37cc62dd43564e9
reference day_mean   13729/78125
exit=0
```

`I agree` (`logs/35-agree.log`):

```
[2026-12-21T07:20:54Z] read ledger: {"at": "2026-12-21T07:20:54Z", "at_ns": 1797837654461040667, "file_sha256": "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c", "head": "77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38", "mode": "agree"}
[2026-12-21T07:20:54Z] kept raw-census-kalshi.jsonl.gz sha256 ee01c78995bbb3f85e317b88bba8362ad4f8eb45a34165b35691c9a14351d37f
[2026-12-21T07:20:54Z] kept raw-census-kalshi.jsonl.gz.idx sha256 cdc4e42ab3888ecc3777e6fe70be587a022f1cd7f167e8de43db7519f096f518
[2026-12-21T07:20:54Z] kept raw-frame-kalshi.jsonl.gz sha256 961515f7b008d2cf1cf248743e07f20d5f85d2f2c4bbf98e3afb04c14df98e4e
[2026-12-21T07:20:54Z] kept raw-frame-kalshi.jsonl.gz.idx sha256 49d6fbdc80f19e35e693f9a398a7d9e7ec5881f40420865b7d7561e3f18e1bcc
[2026-12-21T07:20:54Z] G-REHEARSAL rows       246, the reference's 246: equal
[2026-12-21T07:20:54Z] G-REHEARSAL reasons    {'volume': 4}, the reference's {'volume': 4}: equal
[2026-12-21T07:20:54Z] G-REHEARSAL requests   332, the reference's 332: equal
[2026-12-21T07:20:54Z] G-REHEARSAL trades     906, the reference's 906: equal
[2026-12-21T07:20:54Z] G-REHEARSAL blocks     0, the reference's 0: equal
[2026-12-21T07:20:54Z] G-REHEARSAL orders     702, the reference's 702: equal
[2026-12-21T07:20:54Z] G-REHEARSAL signals    255, the reference's 255: equal
[2026-12-21T07:20:54Z] G-REHEARSAL fills      15, the reference's 15: equal
[2026-12-21T07:20:54Z] G-REHEARSAL won        15, the reference's 15: equal
[2026-12-21T07:20:54Z] G-REHEARSAL digest     58f591eb9ef1343ec56d43a40ce0712286a290cc13f32071e37cc62dd43564e9, the reference's 58f591eb9ef1343ec56d43a40ce0712286a290cc13f32071e37cc62dd43564e9: equal
[2026-12-21T07:20:54Z] G-REHEARSAL day_mean   13729/78125, the reference's 13729/78125: equal
[2026-12-21T07:20:54Z] G-REHEARSAL PASS: 11 of 11 figures equal to the reference's on the same kept replies
[2026-12-21T07:20:54Z] malloc tuned: True
[2026-12-21T07:20:54Z] peak memory of this run: 33914880 bytes
[2026-12-21T07:20:54Z] opens, requests and processes refused: 0
exit=0
```

The figures equal the Architect's in TZ §1: 246 rows, 4 `volume`, 906 trades, 702 orders, 255 signals, 15 fills, all 15 won, mean `13729/78125`, digest `58f591eb…`. The census part took 73 s.

### 2.2 The frame — G-FRAME

`I frame` (`logs/36-frame.log`; the 4 lines `answered 429` are left out here):

```
[2026-12-21T07:20:57Z] read ledger: {"at": "2026-12-21T07:20:57Z", "at_ns": 1797837657212644474, "file_sha256": "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c", "head": "77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38", "mode": "frame"}
[2026-12-21T07:20:57Z] now 2026-12-21T07:20:57Z, after 2026-12-21T00:00:00Z
[2026-12-21T07:20:57Z] MemAvailable 216268800 bytes, floor 157499106; free 8383471616 bytes, gate 5661691000
[2026-12-21T07:21:20Z] wrote /root/tz78-work/run/frame-kalshi.jsonl 328367 bytes sha256 142a80b2cd42fa7edb18bca21e11526007ec2b4734f9407694367aea23659cff
[2026-12-21T07:21:20Z] kalshi frame: 1693 rows; others {'volume': 57}; 50 pages, 0 replayed, 50 new, 24 s; retries {'api.elections.kalshi.com': 4}
[2026-12-21T07:21:20Z] kalshi markets by day: {'2026-12-14T00:00:00Z': 250, '2026-12-15T00:00:00Z': 250, '2026-12-16T00:00:00Z': 250, '2026-12-17T00:00:00Z': 250, '2026-12-18T00:00:00Z': 250, '2026-12-19T00:00:00Z': 250, '2026-12-20T00:00:00Z': 250}
[2026-12-21T07:21:20Z] G-FRAME PASS: 1693 rows; 7 of the 7 days hold their 250 markets
[2026-12-21T07:21:20Z] malloc tuned: True
[2026-12-21T07:21:20Z] peak memory of this run: 37191680 bytes
[2026-12-21T07:21:20Z] opens, requests and processes refused: 0
exit=0
```

| quantity | value |
|---|---|
| rows | **1,693** |
| others by reason | `volume` 57; no other reason counted |
| pages | 50, one a series; 0 replayed, 50 new; 4 retries after `429` |
| markets by day | 250 on each of 2026-12-14 to 2026-12-20 |
| days that hold their 250 | **7 of 7** |

1,693 + 57 = 1,750 = 7 × 250. The listing's window reached markets closed to 2026-12-22 00:00 UTC. No market was counted `outside`: the listing held none of 2026-12-21's events.

### 2.3 The census — G-CENSUS

`I census` (`logs/37-census.log`, quoted whole; it printed no `429` line):

```
[2026-12-21T07:21:26Z] read ledger: {"at": "2026-12-21T07:21:26Z", "at_ns": 1797837686989927489, "file_sha256": "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c", "head": "77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38", "mode": "census"}
[2026-12-21T07:21:26Z] now 2026-12-21T07:21:26Z, after 2026-12-21T00:00:00Z
[2026-12-21T07:21:26Z] MemAvailable 219729920 bytes, floor 157499106; free 8382898176 bytes, gate 5661691000
[2026-12-21T07:22:41Z] census: 1 day(s) of 7 in 74 s; 519 s projected for all
[2026-12-21T07:30:01Z] wrote /root/tz78-work/run/census-kalshi.jsonl 5314461 bytes sha256 f9cd1c443ca3c7cbb256e0aea6ca8818d9a367480795758f1d4178b40c7c2a42
[2026-12-21T07:30:01Z] kalshi census: 1693 rows, 11542 trades, 0 block trades, 9024 orders, 3201 signals, 216 fills; 1963 requests, 0 replayed, 1963 new, 515 s; retries {}
[2026-12-21T07:30:01Z] kalshi fills by day, label-free: {'2026-12-14T00:00:00Z': 22, '2026-12-15T00:00:00Z': 44, '2026-12-16T00:00:00Z': 24, '2026-12-17T00:00:00Z': 23, '2026-12-18T00:00:00Z': 39, '2026-12-19T00:00:00Z': 30, '2026-12-20T00:00:00Z': 34}
[2026-12-21T07:30:01Z] G-CENSUS PASS: 1693 rows read over 7 days
[2026-12-21T07:30:01Z] malloc tuned: True
[2026-12-21T07:30:01Z] peak memory of this run: 50651136 bytes
[2026-12-21T07:30:01Z] opens, requests and processes refused: 0
exit=0
```

| quantity | value |
|---|---|
| rows | 1,693 |
| trades | 11,542 |
| block trades | 0 |
| taker orders | 9,024 |
| signals | 3,201 |
| fills, label-free, by day | 14: 22 · 15: 44 · 16: 24 · 17: 23 · 18: 39 · 19: 30 · 20: 34 — **216** |
| requests | 1,963 (0 replayed, 1,963 new) |
| retries | `{}`, none |
| fail-fast | `census: 1 day(s) of 7 in 74 s; 519 s projected for all`, under `7,200` |
| time | 515 s |

### 2.4 DETERMINISM — `recensus`

```
[2026-12-21T07:30:06Z] read ledger: {"at": "2026-12-21T07:30:06Z", "at_ns": 1797838206844947580, "file_sha256": "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c", "head": "77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38", "mode": "recensus"}
[2026-12-21T07:30:06Z] wrote /root/tz78-work/recensus/frame-kalshi.jsonl 328367 bytes sha256 142a80b2cd42fa7edb18bca21e11526007ec2b4734f9407694367aea23659cff
[2026-12-21T07:30:07Z] census: 1 day(s) of 7 in 0 s; 2 s projected for all
[2026-12-21T07:30:09Z] wrote /root/tz78-work/recensus/census-kalshi.jsonl 5314461 bytes sha256 f9cd1c443ca3c7cbb256e0aea6ca8818d9a367480795758f1d4178b40c7c2a42
[2026-12-21T07:30:09Z] frame-kalshi.jsonl 142a80b2cd42fa7edb18bca21e11526007ec2b4734f9407694367aea23659cff and 142a80b2cd42fa7edb18bca21e11526007ec2b4734f9407694367aea23659cff: equal
[2026-12-21T07:30:09Z] census-kalshi.jsonl f9cd1c443ca3c7cbb256e0aea6ca8818d9a367480795758f1d4178b40c7c2a42 and f9cd1c443ca3c7cbb256e0aea6ca8818d9a367480795758f1d4178b40c7c2a42: equal
[2026-12-21T07:30:09Z] DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte
[2026-12-21T07:30:09Z] malloc tuned: True
[2026-12-21T07:30:09Z] peak memory of this run: 48730112 bytes
[2026-12-21T07:30:09Z] opens, requests and processes refused: 0
exit=0
```

### 2.5 The score — every line

`I score`, first run (`logs/39-score-1.log`), quoted whole except the barred line, which is in §2.5.1:

```
[2026-12-21T07:30:12Z] read ledger: {"at": "2026-12-21T07:30:12Z", "at_ns": 1797838212110270739, "file_sha256": "f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c", "head": "77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38", "mode": "score"}
[2026-12-21T07:30:12Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38 on origin; this file f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c, committed
[2026-12-21T07:30:17Z] day 2026-12-14T00:00:00Z: 22 fills, 19 won, money 1.317330 at one contract a fill, mean 0.059878636364
[2026-12-21T07:30:17Z] day 2026-12-15T00:00:00Z: 44 fills, 40 won, money 5.971089 at one contract a fill, mean 0.135706568182
[2026-12-21T07:30:17Z] day 2026-12-16T00:00:00Z: 24 fills, 19 won, money 1.773915 at one contract a fill, mean 0.073913125000
[2026-12-21T07:30:17Z] day 2026-12-17T00:00:00Z: 23 fills, 19 won, money 0.566894 at one contract a fill, mean 0.024647565217
[2026-12-21T07:30:17Z] day 2026-12-18T00:00:00Z: 39 fills, 32 won, money 2.425204 at one contract a fill, mean 0.062184717949
[2026-12-21T07:30:17Z] day 2026-12-19T00:00:00Z: 30 fills, 27 won, money 3.799072 at one contract a fill, mean 0.126635733333
[2026-12-21T07:30:17Z] day 2026-12-20T00:00:00Z: 34 fills, 28 won, money 1.387964 at one contract a fill, mean 0.040822470588
[2026-12-21T07:30:17Z] over 7 units of 7 days: mean of the unit means 0.074826973805 a contract, variance 0.001741477734; t against 0 4.744039, against 0.01 4.110038; critical t 4.3168271036333728997 at 1/400, 6 degrees of freedom; units above 0: 7
[2026-12-21T07:30:17Z] wrote /root/tz78-work/run/score.json 26235 bytes sha256 d1ee9bd692eea76072cfe0ef58bd96f4cf678556c44866e2c8d31a1874f70d54
[2026-12-21T07:30:17Z] GF0, one look, following the informed orders in Kalshi's state gas markets by days: EARN
[2026-12-21T07:30:17Z] malloc tuned: True
[2026-12-21T07:30:17Z] peak memory of this run: 72974336 bytes
[2026-12-21T07:30:17Z] opens, requests and processes refused: 0
exit=0
```

| day | fills | won | money at one contract a fill (USD) | mean a fill | unit |
|---|---|---|---|---|---|
| 2026-12-14 | 22 | 19 | 1.317330 | 0.059878636364 | yes |
| 2026-12-15 | 44 | 40 | 5.971089 | 0.135706568182 | yes |
| 2026-12-16 | 24 | 19 | 1.773915 | 0.073913125000 | yes |
| 2026-12-17 | 23 | 19 | 0.566894 | 0.024647565217 | yes |
| 2026-12-18 | 39 | 32 | 2.425204 | 0.062184717949 | yes |
| 2026-12-19 | 30 | 27 | 3.799072 | 0.126635733333 | yes |
| 2026-12-20 | 34 | 28 | 1.387964 | 0.040822470588 | yes |

The second run (`logs/39-score-2.log`) printed the same day lines and the same `over 7 units` line, then `unchanged /root/tz78-work/run/score.json 26235 bytes sha256 d1ee9bd6…0d54` and `EARN`.

**Map §7 item 63, the instants:**

- The instrument's commit `77be16b` reached `origin` at or before **07:18:43Z**. `ls-remote` printed it before that `date -u`, in `logs/31-branch.log`.
- `score`'s first run, its first label read, began at **07:30:12Z** (its `read ledger` line).

#### 2.5.1 The barred line — deciding nothing

```
[2026-12-21T07:30:17Z] barred: {"ask_005_095": {"cost_a_day_12": "25.104285714286", "fills": 275, "mean_12": "0.078794743814", "money_a_day_12": "3.298236142857", "pooled_12": "0.083955101818", "t": "4.081958", "units": 7, "units_positive": 7, "won": 202}, "ask_050_090": {"cost_a_day_12": "19.997142857143", "fills": 190, "mean_12": "0.077039352386", "money_a_day_12": "2.236071714286", "pooled_12": "0.082381589474", "t": "4.294756", "units": 7, "units_positive": 7, "won": 158}, "orders_25": {"cost_a_day_12": "12.060000000000", "fills": 108, "mean_12": "0.016139308900", "money_a_day_12": "0.915997142857", "pooled_12": "0.059370185185", "t": "0.320311", "units": 7, "units_positive": 5, "won": 92}, "rule": {"cost_a_day_12": "23.468571428571", "fills": 216, "mean_12": "0.074826973805", "money_a_day_12": "2.463066857143", "pooled_12": "0.079821611111", "t": "4.744039", "units": 7, "units_positive": 7, "won": 184}, "wait_3600": {"cost_a_day_12": "29.204285714286", "fills": 273, "mean_12": "0.049530485612", "money_a_day_12": "2.046907000000", "pooled_12": "0.052484794872", "t": "4.816690", "units": 7, "units_positive": 7, "won": 222}, "wait_600": {"cost_a_day_12": "16.064285714286", "fills": 145, "mean_12": "0.096973329245", "money_a_day_12": "1.851060428571", "pooled_12": "0.089361537931", "t": "4.089151", "units": 7, "units_positive": 7, "won": 127}}
```

| variant | fills | won | units | units above 0 | mean of unit means | t | pooled a fill | money a day |
|---|---|---|---|---|---|---|---|---|
| `rule` | 216 | 184 | 7 | 7 | 0.074826973805 | 4.744039 | 0.079821611111 | 2.463066857143 |
| `wait_600` | 145 | 127 | 7 | 7 | 0.096973329245 | 4.089151 | 0.089361537931 | 1.851060428571 |
| `wait_3600` | 273 | 222 | 7 | 7 | 0.049530485612 | 4.816690 | 0.052484794872 | 2.046907000000 |
| `orders_25` | 108 | 92 | 7 | 5 | 0.016139308900 | 0.320311 | 0.059370185185 | 0.915997142857 |
| `ask_005_095` | 275 | 202 | 7 | 7 | 0.078794743814 | 4.081958 | 0.083955101818 | 3.298236142857 |
| `ask_050_090` | 190 | 158 | 7 | 7 | 0.077039352386 | 4.294756 | 0.082381589474 | 2.236071714286 |

### 2.6 The Release's assets

`I pack`, first run (`logs/310-pack-1.log`):

```
[2026-12-21T07:30:26Z] asset tz78-frame-kalshi.jsonl.gz                         16337 bytes sha256 45ff2c5669c8551f2c544d75ff7b0055501b95b000e75957f63fba8ecc5b44d9
[2026-12-21T07:30:26Z] asset tz78-census-kalshi.jsonl.gz                       701406 bytes sha256 f6a99885f72a5ca193e66cf0f98bb3dcc11d9dd5bc11709ca8e0f563a9a7d969
[2026-12-21T07:30:26Z] asset tz78-raw-frame-kalshi.jsonl.gz                    173682 bytes sha256 304abebc3d003027549e12d94722463d93f7ab6d44ca8dea414aaf1e11925f1f
[2026-12-21T07:30:26Z] asset tz78-raw-census-kalshi.jsonl.gz                  3610882 bytes sha256 6a390da91cdbd31750b47e3810e4863c3809941c8e3770e374684a4fd5729ed2
[2026-12-21T07:30:26Z] asset tz78-rehearsal-raw-frame-kalshi.jsonl.gz           74730 bytes sha256 961515f7b008d2cf1cf248743e07f20d5f85d2f2c4bbf98e3afb04c14df98e4e
[2026-12-21T07:30:26Z] asset tz78-rehearsal-raw-census-kalshi.jsonl.gz         383883 bytes sha256 ee01c78995bbb3f85e317b88bba8362ad4f8eb45a34165b35691c9a14351d37f
[2026-12-21T07:30:26Z] asset tz78-rehearsal-instrument.json                       714 bytes sha256 583aad66c285c3b4e948d25b331663aca80b81bdee2530156887a5c2a968638b
[2026-12-21T07:30:26Z] asset tz78-rehearsal-reference.json                        714 bytes sha256 583aad66c285c3b4e948d25b331663aca80b81bdee2530156887a5c2a968638b
[2026-12-21T07:30:26Z] asset tz78-score.json                                    26235 bytes sha256 d1ee9bd692eea76072cfe0ef58bd96f4cf678556c44866e2c8d31a1874f70d54
[2026-12-21T07:30:26Z] PACK: 9 assets, 4988583 bytes, at commit 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38; set sha256 8641bc57b8b3426c12d122b50fe2d1eaf40fb6aa6d4978ea2d10a70c262aa51f
```

### 2.7 Peaks, by mode — recorded, not asserted

| mode | log | peak (bytes) |
|---|---|---|
| fingerprint | `logs/02-fingerprint.log` | 36,151,296 |
| number | `logs/05-number.log` | 33,652,736 |
| selftest | `logs/32-selftest.log` | 43,618,304 |
| still | `logs/33-still.log` | 33,918,976 |
| scratch | `logs/33-scratch.log` | 33,918,976 |
| reclaim-scratch | `logs/33-reclaim-scratch.log` | 34,844,672 |
| probe | `logs/34-probe.log` | 35,356,672 |
| rehearse | `logs/35-rehearse.log` | 39,964,672 |
| agree | `logs/35-agree.log` | 33,914,880 |
| frame | `logs/36-frame.log` | 37,191,680 |
| census | `logs/37-census.log` | 50,651,136 |
| recensus | `logs/38-recensus.log` | 48,730,112 |
| score | `logs/39-score-1.log` | 72,974,336 |
| score | `logs/39-score-2.log` | 73,367,552 |
| pack | `logs/310-pack-1.log` | 34,045,952 |
| pack | `logs/310-pack-2.log` | 34,045,952 |
| verify | `logs/312-verify.log` | 35,618,816 |
| still | `logs/313-still.log` | 34,045,952 |

`PEAK_BOUND` is `65,679,360`. Both `score` runs peaked above it (§6 item 2).

## 3. Publication

- **Branch** `tz-78-gf0-gas-follow`: one commit, `77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38`, above `main` `37b4288`. It adds `research/tz78-gf0-gas-follow.py` (SHA-256 `f931ec19…5994c`) and was pushed by the URL's own credential (`logs/31-branch.log`).
- **Pull request #76**, from `gh pr create --base main --head tz-78-gf0-gas-follow --fill`, `exit=0` (`logs/31-pr.log`): https://github.com/seahomebatumi-ai/btc-5m-twap/pull/76. It is open and not merged.
- **Release** `tz-78-gf0-inputs`. The session ran B-UPLOAD verbatim and nothing refused it (`logs/311-upload.log`):

```
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-78-gf0-inputs
exit=0
Mon Dec 21 07:30:39 AM UTC 2026
```

The Release sits on a lightweight tag at `77be16b`, the pack's commit. It holds 9 assets, `4,988,583` bytes, with notes from `release-notes.md`, and was created with `--latest=false`.

- **Local and downloaded SHA-256 are equal for all nine.** `pack`'s local hashes (§2.6) were compared with `verify`'s anonymous downloads (`logs/312-verify.log`, from 07:32:48Z, 129 s after the upload's date):

```
[2026-12-21T07:32:48Z] V tz78-frame-kalshi.jsonl.gz                   api True digest sha256:45ff2c5669c8551f2c544d75ff7b0055501b95b000e75957f63fba8ecc5b44d9 download True 16337 bytes
[2026-12-21T07:32:48Z] V tz78-census-kalshi.jsonl.gz                  api True digest sha256:f6a99885f72a5ca193e66cf0f98bb3dcc11d9dd5bc11709ca8e0f563a9a7d969 download True 701406 bytes
[2026-12-21T07:32:49Z] V tz78-raw-frame-kalshi.jsonl.gz               api True digest sha256:304abebc3d003027549e12d94722463d93f7ab6d44ca8dea414aaf1e11925f1f download True 173682 bytes
[2026-12-21T07:32:49Z] V tz78-raw-census-kalshi.jsonl.gz              api True digest sha256:6a390da91cdbd31750b47e3810e4863c3809941c8e3770e374684a4fd5729ed2 download True 3610882 bytes
[2026-12-21T07:32:50Z] V tz78-rehearsal-raw-frame-kalshi.jsonl.gz     api True digest sha256:961515f7b008d2cf1cf248743e07f20d5f85d2f2c4bbf98e3afb04c14df98e4e download True 74730 bytes
[2026-12-21T07:32:50Z] V tz78-rehearsal-raw-census-kalshi.jsonl.gz    api True digest sha256:ee01c78995bbb3f85e317b88bba8362ad4f8eb45a34165b35691c9a14351d37f download True 383883 bytes
[2026-12-21T07:32:51Z] V tz78-rehearsal-instrument.json               api True digest sha256:583aad66c285c3b4e948d25b331663aca80b81bdee2530156887a5c2a968638b download True 714 bytes
[2026-12-21T07:32:51Z] V tz78-rehearsal-reference.json                api True digest sha256:583aad66c285c3b4e948d25b331663aca80b81bdee2530156887a5c2a968638b download True 714 bytes
[2026-12-21T07:32:52Z] V tz78-score.json                              api True digest sha256:d1ee9bd692eea76072cfe0ef58bd96f4cf678556c44866e2c8d31a1874f70d54 download True 26235 bytes
[2026-12-21T07:32:52Z] tag tz-78-gf0-inputs on origin: [['77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38', 'refs/tags/tz-78-gf0-inputs']]; the pack's commit 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38; the Release's target 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38; assets beyond the set []
[2026-12-21T07:32:52Z] G-UPLOAD PASS: 9 of 9 assets by name, size, state and digest; G-DOWNLOAD PASS: 9 of 9 downloads, 4988583 bytes; G-TAG PASS: tz-78-gf0-inputs at 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38
```

- **Separation self-check** (contract §4.2), after `git fetch origin` (`logs/42-separation.log`):

```
$ git rev-list origin/main | grep -c 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38
0
$ git diff --name-only origin/main origin/tz-78-gf0-gas-follow
research/tz78-gf0-gas-follow.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(grep exit=1)
origin/main 37b4288cbfaa2d05ba789ee6dacb72b10c72b50c
```

The first line prints `0`. The branch differs from `main` only by the implementation file, and `main` holds no `.parquet` or `.zip`. The report is the one path pushed to `main`.

## 4. Gate

**Quoted from TZ §4.6:** *EARN — the t of the units' means against 0 at or above the critical t of the units' count; NO EARN — not EARN, and the t of the units' means against `1` cent a contract at or below the critical t's negative; UNDECIDABLE — neither, or fewer than `5` units — the test not made.* The critical t is at `1/400`, one-sided, with `N − 1` degrees of freedom, from §4.6's table.

| quantity | value |
|---|---|
| units (days with at least 5 fills) | **7** of 7 |
| mean of the units' means, a contract | **0.0748** USD (`0.074826973805`) |
| variance of the units' means | `0.001741477734` |
| t against 0 | **4.744039** |
| t against `δ = 0.01` | **4.110038** |
| critical t, 6 df, `1/400` | `4.3168271036333728997` (§4.6: 7 units) |
| units above 0 | 7 of 7 |
| EARN? `4.744 ≥ 4.317` | **yes** |
| NO EARN? `4.110 ≤ −4.317` | no |
| **reading** | **EARN** |

**The deciding number, to three decimals:** t against 0 is **4.744**, against **4.317**. **EARN.** `look_reading` made the comparison exactly, as `m > 0` and `m² N ≥ c² s²`. Nothing was tuned, and the gate was read once. `read-ledger.jsonl` holds two `score` lines, the run and its determinism check, both after the label gate.

**The decision it takes, TZ §1:** *EARN — GF1, the robot's TZ: the rule live on the Kalshi host from the main account, subaccount `0`, through K2's key and K2's Telegram bot, so that the Boss sees its trades in Kalshi's app; one contract a fill at its start; its money and loss limit the Boss's, stated then; held to settlement; its own reading at `1/400`.* TZ §1 also says what an EARN is not: it is not our orders' own fills. A quote's size was not read, and one contract a fill is assumed. **KM1 runs on whatever this reads.**

## 5. Validation

Every row is an assert of the mode named, which exits non-zero on failure. The exceptions are V13 and V15's peaks, which are recorded, not asserted, as the TZ marks them. Counts are the run's.

### V1 — `I0 fingerprint` — asserted, PASS

```
[2026-12-21T07:18:06Z] FINGERPRINT PASS: revision 2026-12-21-a; anchors 6 of 6, 4 re-derived; rows 101: frozen 98 of 98 equal, tracked 2, reported 1
[2026-12-21T07:18:06Z] opens, requests and processes refused: 0
```

### V2 — `I0 number` — asserted, PASS

```
[2026-12-21T07:18:24Z] NUMBER PASS - 2 of 2
[2026-12-21T07:18:24Z] opens, requests and processes refused: 0
```

### V3 — `I selftest` — asserted, PASS (67 of 67, 45 of 45)

```
[2026-12-21T07:18:52Z] SELFTEST PASS: 67 of 67 checks
[2026-12-21T07:18:52Z] SELFTEST PASS: 45 of 45 checks
[2026-12-21T07:18:52Z] opens, requests and processes refused: 0
```

### V4 — `I probe` — asserted, PASS (4 of 4)

```
[2026-12-21T07:19:09Z] MemAvailable 259051520 bytes, floor 157499106; free 8384905216 bytes, gate 5661691000
[2026-12-21T07:19:09Z] headers of every venue request: {"Accept": "application/json", "Accept-Encoding": "gzip", "User-Agent": "btc-5m-twap-tz78"}
[2026-12-21T07:19:09Z] kalshi cutoff  GET https://api.elections.kalshi.com/trade-api/v2/historical/cutoff -> 200, 188 bytes, sha256 fcd1e2264d53e9af80f6a7cbb913c9499d62146ac149ec3ee5aa7e0f9dbcf0be, keys ['market_positions_last_updated_ts', 'market_settled_ts', 'orders_updated_ts', 'trades_created_ts']
[2026-12-21T07:19:09Z] kalshi historical cutoff: {"market_positions_last_updated_ts": "2026-10-27T00:00:00Z", "market_settled_ts": "2026-10-27T00:00:00Z", "orders_updated_ts": "2026-12-06T00:00:00Z", "trades_created_ts": "2026-10-27T00:00:00Z"}
[2026-12-21T07:19:09Z] kalshi series  GET https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXAAAGASCDLA&status=settled&min_close_ts=1797120000&max_close_ts=1797206400&limit=1000 -> 200, 11016 bytes, sha256 efe52f2a5991364618b893091e7757a32c0ba04473bc9540e6e66d9e0bb93f9e, keys ['cursor', 'markets']
[2026-12-21T07:19:10Z] kalshi trades  GET https://api.elections.kalshi.com/trade-api/v2/markets/trades?ticker=KXAAAGASCDLA-26DEC13-SD&limit=1000 -> 200, 1823 bytes, sha256 c4bd39758e029ae605ca220760eeffe037752973f9918d6f8a57ba5f21d8b2e6, keys ['cursor', 'trades']
[2026-12-21T07:19:10Z] kalshi candles GET https://api.elections.kalshi.com/trade-api/v2/markets/candlesticks?market_tickers=KXAAAGASCDLA-26DEC13-SD&start_ts=1797120000&end_ts=1797123600&period_interval=1&include_latest_before_start=true -> 200, 403 bytes, sha256 0adf21ca7400ed3f4a3d3b21463aebfd0122bb3d86d8e60fde978bc8bb9f9726, keys ['markets']
[2026-12-21T07:19:10Z] retries {}
[2026-12-21T07:19:10Z] G-PROBE PASS: 4 of 4 endpoints served and parsed
[2026-12-21T07:19:10Z] malloc tuned: True
[2026-12-21T07:19:10Z] peak memory of this run: 35356672 bytes
[2026-12-21T07:19:10Z] opens, requests and processes refused: 0
exit=0
```

### V5 — `I rehearse`, `R`, `I agree` — asserted, PASS (11 of 11; 4 kept files)

Quoted whole in §2.1. The deciding lines:

```
[2026-12-21T07:20:49Z] rehearsal: 11 figures and 4 kept-reply files written for agree
[2026-12-21T07:20:54Z] G-REHEARSAL PASS: 11 of 11 figures equal to the reference's on the same kept replies
[2026-12-21T07:20:54Z] opens, requests and processes refused: 0
```

### V6 — `I frame` — asserted, PASS (7 of the 7 days hold their 250)

```
[2026-12-21T07:20:57Z] now 2026-12-21T07:20:57Z, after 2026-12-21T00:00:00Z
[2026-12-21T07:21:20Z] kalshi markets by day: {'2026-12-14T00:00:00Z': 250, '2026-12-15T00:00:00Z': 250, '2026-12-16T00:00:00Z': 250, '2026-12-17T00:00:00Z': 250, '2026-12-18T00:00:00Z': 250, '2026-12-19T00:00:00Z': 250, '2026-12-20T00:00:00Z': 250}
[2026-12-21T07:21:20Z] G-FRAME PASS: 1693 rows; 7 of the 7 days hold their 250 markets
[2026-12-21T07:21:20Z] opens, requests and processes refused: 0
```

### V7 — `I census` — asserted, PASS (1,693 rows over 7 days; fail-fast not tripped)

```
[2026-12-21T07:22:41Z] census: 1 day(s) of 7 in 74 s; 519 s projected for all
[2026-12-21T07:30:01Z] kalshi fills by day, label-free: {'2026-12-14T00:00:00Z': 22, '2026-12-15T00:00:00Z': 44, '2026-12-16T00:00:00Z': 24, '2026-12-17T00:00:00Z': 23, '2026-12-18T00:00:00Z': 39, '2026-12-19T00:00:00Z': 30, '2026-12-20T00:00:00Z': 34}
[2026-12-21T07:30:01Z] G-CENSUS PASS: 1693 rows read over 7 days
[2026-12-21T07:30:01Z] opens, requests and processes refused: 0
```

### V8 — `I recensus` — asserted, PASS (2 of 2)

```
[2026-12-21T07:30:09Z] frame-kalshi.jsonl 142a80b2cd42fa7edb18bca21e11526007ec2b4734f9407694367aea23659cff and 142a80b2cd42fa7edb18bca21e11526007ec2b4734f9407694367aea23659cff: equal
[2026-12-21T07:30:09Z] census-kalshi.jsonl f9cd1c443ca3c7cbb256e0aea6ca8818d9a367480795758f1d4178b40c7c2a42 and f9cd1c443ca3c7cbb256e0aea6ca8818d9a367480795758f1d4178b40c7c2a42: equal
[2026-12-21T07:30:09Z] DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte
[2026-12-21T07:30:09Z] opens, requests and processes refused: 0
```

### V9 — `I score` twice — asserted, PASS (7 day lines; `score.json` unchanged)

```
[2026-12-21T07:30:12Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38 on origin; this file f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c, committed
[2026-12-21T07:30:17Z] over 7 units of 7 days: mean of the unit means 0.074826973805 a contract, variance 0.001741477734; t against 0 4.744039, against 0.01 4.110038; critical t 4.3168271036333728997 at 1/400, 6 degrees of freedom; units above 0: 7
[2026-12-21T07:30:17Z] GF0, one look, following the informed orders in Kalshi's state gas markets by days: EARN
[2026-12-21T07:30:17Z] opens, requests and processes refused: 0
[2026-12-21T07:30:21Z] unchanged /root/tz78-work/run/score.json 26235 bytes sha256 d1ee9bd692eea76072cfe0ef58bd96f4cf678556c44866e2c8d31a1874f70d54
[2026-12-21T07:30:21Z] GF0, one look, following the informed orders in Kalshi's state gas markets by days: EARN
[2026-12-21T07:30:21Z] opens, requests and processes refused: 0
```

### V10 — `I pack` twice — asserted, PASS (9 assets; second run unchanged)

```
[2026-12-21T07:30:26Z] unchanged /root/tz78-work/release/tz78-frame-kalshi.jsonl.gz 16337 bytes sha256 45ff2c5669c8551f2c544d75ff7b0055501b95b000e75957f63fba8ecc5b44d9
[2026-12-21T07:30:26Z] unchanged /root/tz78-work/release/tz78-census-kalshi.jsonl.gz 701406 bytes sha256 f6a99885f72a5ca193e66cf0f98bb3dcc11d9dd5bc11709ca8e0f563a9a7d969
[2026-12-21T07:30:26Z] unchanged /root/tz78-work/release-set.json 1570 bytes sha256 8641bc57b8b3426c12d122b50fe2d1eaf40fb6aa6d4978ea2d10a70c262aa51f
[2026-12-21T07:30:26Z] unchanged /root/tz78-work/release-notes.md 547 bytes sha256 0deb099f707f19fa7b8fbf8637d7fd68bf09b075bbe1d01b93947a409b29ec18
[2026-12-21T07:30:26Z] PACK: 9 assets, 4988583 bytes, at commit 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38; set sha256 8641bc57b8b3426c12d122b50fe2d1eaf40fb6aa6d4978ea2d10a70c262aa51f
[2026-12-21T07:30:26Z] opens, requests and processes refused: 0
```

The second run printed nine `asset` lines too, each equal to the first run's (§2.6).

### V11 — B-UPLOAD — `exit=0` and its date

```
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-78-gf0-inputs
exit=0
Mon Dec 21 07:30:39 AM UTC 2026
```

### V12 — `I verify` — asserted, PASS (9 of 9 by the API, 9 of 9 by download, the tag)

```
[2026-12-21T07:32:52Z] G-UPLOAD PASS: 9 of 9 assets by name, size, state and digest; G-DOWNLOAD PASS: 9 of 9 downloads, 4988583 bytes; G-TAG PASS: tz-78-gf0-inputs at 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38
[2026-12-21T07:32:52Z] opens, requests and processes refused: 0
```

### V13 — `I still` — G-STILL PASS, recorded, not asserted

```
[2026-12-21T07:33:02Z] btc-recorder.service {'MainPID': '0', 'NRestarts': '0', 'ActiveState': 'inactive'} disabled
[2026-12-21T07:33:02Z] btc-rewardbook.service {'MainPID': '0', 'NRestarts': '0', 'ActiveState': 'inactive'} disabled
[2026-12-21T07:33:02Z] btc-rewardbook-archive.timer {'MainPID': None, 'NRestarts': None, 'ActiveState': 'inactive'} disabled
[2026-12-21T07:33:02Z] adv3-bot.service {'MainPID': '2495523', 'NRestarts': '0', 'ActiveState': 'active'} enabled
[2026-12-21T07:33:02Z] liq-guard.service {'MainPID': '2495552', 'NRestarts': '0', 'ActiveState': 'active'} enabled
[2026-12-21T07:33:02Z] G-STILL PASS: unchanged since 2026-12-21T07:18:55Z
[2026-12-21T07:33:02Z] malloc tuned: True
[2026-12-21T07:33:02Z] peak memory of this run: 34045952 bytes
[2026-12-21T07:33:02Z] opens, requests and processes refused: 0
exit=0
```

The closing reads are §0.3's block again (`logs/313-host.log`) and the refs (`logs/313-refs.log`):

```
Mon Dec 21 07:33:02 AM UTC 2026
1797838382
1
MemTotal:         978640 kB
MemAvailable:     209032 kB
SwapTotal:       3174396 kB
SwapFree:        2359380 kB
2026-08-02 07:24:32
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8370995200
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
MainPID=0
NRestarts=0
Id=btc-recorder.service
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

MainPID=0
NRestarts=0
Id=btc-rewardbook.service
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

Id=btc-rewardbook-archive.timer
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

MainPID=2495523
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-18 06:24:33 UTC

MainPID=2495552
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-18 06:24:36 UTC
disabled
exit=1
2094384334	/var/lib/btc-recorder
608961281	/var/lib/btc-rewardbook
1014102379	/root/btc-forensics
3841
1
/root/btc-5m-twap       37b4288 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz78-work/wt      77be16b [tz-78-gf0-gas-follow]
/tmp/claude-0/-root-btc-5m-twap/b50499bc-8414-5175-9ef9-e22f283e035d/scratchpad
total 28
drwx------  5 root root  4096 Dec 21 07:19 .
drwx------ 56 root root 12288 Dec 21 07:17 ..
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  3 root root  4096 Dec 21 07:17 71d2efa6-74b3-49f9-84f7-8837b57514cd
drwx------  5 root root  4096 Dec 21 07:17 b50499bc-8414-5175-9ef9-e22f283e035d
```
```
git ls-remote origin -> 401 lines, read 2026-12-21T07:33:09Z
      1 HEAD
     53 refs/heads
     76 refs/pull
    271 refs/tags
lines beyond §0.5's read:
> 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38	refs/heads/tz-78-gf0-gas-follow
> 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38	refs/pull/76/head
> 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38	refs/tags/tz-78-gf0-inputs
> fa4602236066307d8262478f31f202bdd3a880a4	refs/pull/76/merge
```

The 4 lines beyond §0.5's read are this TZ's own: its branch, its pull request's head and merge refs, and its tag.

### V14 — `I reclaim`, B-RECLAIM-OWN — quoted whole in §7

```
[2026-12-21T07:34:46Z] RECLAIM PASS: 67 files considered, 32 named by a report, 32 kept by name, 48 copied, 0 already held, 16 left to the Release tz-78-gf0-inputs that holds them; forensic store 3841 -> 3889 files
tz78-work exit=1
```

### V15 — every mode's last lines — `malloc tuned: True` and `0` refusals in every mode; peaks recorded, not asserted (§2.7)

Before `reclaim`, the logs held 18 runs of the instrument (`02` to `313`). Each printed `malloc tuned: True` and `opens, requests and processes refused: 0`. No refusal count above 0 was printed. `reclaim` (§7) printed the same two lines: 19 runs in all.

## 6. What could not be implemented as written

1. **§0.0's own output was not written into `logs/`,** because the directory did not exist until that command made it. The session printed `exit=0`, and the Executor wrote that line to `logs/00-mkdir.log` afterwards.
2. **`score` peaked above TZ-56a's `PEAK_BOUND`:** `72,974,336` and `73,367,552` bytes, against `65,679,360`. TZ §0.4 records the Architect's `score` at `43,053,056` at two days' size; this run held seven days' census, about 5.3 MB, read six times, once per variant. Peaks are recorded, not asserted (V15). `MemAvailable` never fell below the floor at any mode's start, and both runs wrote the same bytes.
3. **The reference's peak was not measured.** `R` prints none, and it was run from the shell exactly as §3 writes it.
4. **§0.3's block was run with one added command before it:** `mkdir -p "$S"` on the session's own scratchpad, which already existed. It printed nothing and wrote nothing to the scratchpad.
5. **The refs log** `logs/05-refs.log` holds counts by prefix and the lines beyond map §1's read. The raw `ls-remote` output is kept beside it as `logs/05-refs-raw.txt`, and the same pair exists for §3.13 (`313-refs.log`, `313-refs-raw.txt`).
6. **The census was quicker than §6 modelled:** 1,963 requests in 515 s with no `429`, against about 1,700 to 3,899 requests in 10 to 30 minutes. The rehearsal and the frame met 4 `429`s each, and `Net` answered each one again.
7. **The listing held no market of 2026-12-21's events:** the frame counted no `outside`. TZ §1 expected such markets "where settled". None was listed by 07:21 UTC, so there was nothing to count or publish unread.
8. **Blocks the session ran, none refused:** B-RECLAIM-SCRATCH, B-UPLOAD and B-RECLAIM-OWN. Contract §5.1 expects the Boss to upload a Release, but TZ §3.11 has the Executor try first, and the TZ wins for this task.
9. **The commit's author** is git's default on the host, `root <root@vultr.guest>`. No identity was configured, because the TZ names none. The commit message is the TZ's own, with no attribution trailer.
10. **A helper file under the work tree:** `draft/fp-table.md`, the §0 table rebuilt by `awk` from `logs/02-fingerprint.log` for this report. `reclaim` considers it and does not keep it.
11. **A second write to the scratchpad:** besides B-RECLAIM-OWN's output, which is §0.0's one exception, the session copied `logs/9-reclaim.log` into the scratchpad right after `reclaim`. That kept the whole log for §7, because the forensic copy is cut short (map §7 item 119; TZ-77's note). No other file of the work tree went there.
12. **Section 7**, the reclaim, comes after the contract's seven required sections. It is a section of its own because TZ §9 asks for `reclaim`'s and B-RECLAIM-OWN's outputs quoted whole.

## 7. Reclaim (TZ §9)

**Step 1:** the report's draft, in the primary checkout and uncommitted, before `reclaim`.

**Step 2:** `I reclaim /root/tz78-work` (`logs/9-reclaim.log`), quoted whole and unfiltered. `reclaim` took the forensic store's copy of this log, `tz78-work--logs--9-reclaim.log`, while it was still writing the log, so that copy ends before the lines below its own copy line. The whole log is quoted here from a copy the session made into its scratchpad before step 3 removed the work tree:

```
[2026-12-21T07:34:46Z] reclaim: 5685 report tokens; forensic store holds 3841 files; the Release tz-78-gf0-inputs proved 8 assets
[2026-12-21T07:34:46Z] reclaim: /root/tz78-work/wt skipped: no file but its HEAD's, and HEAD 77be16b7f3b662eb5df9cd80ab4a2f25c57b9c38 is its upstream's
[2026-12-21T07:34:46Z] R copied fa2343d9ddec2099bb4b324b05bbd469c0cbb4e1e358cd48e2081a53dc673d18 /root/btc-forensics/tz78-work--read-ledger.jsonl
[2026-12-21T07:34:46Z] R copied 0deb099f707f19fa7b8fbf8637d7fd68bf09b075bbe1d01b93947a409b29ec18 /root/btc-forensics/tz78-work--release-notes.md
[2026-12-21T07:34:46Z] R copied 8641bc57b8b3426c12d122b50fe2d1eaf40fb6aa6d4978ea2d10a70c262aa51f /root/btc-forensics/tz78-work--release-set.json
[2026-12-21T07:34:46Z] R copied e1d542d6266d51d5d19f3533ef695a5b6476716954e4941075bc0a6e03c0d100 /root/btc-forensics/tz78-work--state.json
[2026-12-21T07:34:46Z] R copied 2800db48e71092ab09e8586695c6cd7b03f80068297ac9b71024bb104c911fe3 /root/btc-forensics/tz78-work--verify.json
[2026-12-21T07:34:46Z] R copied a813025fa4924aac83182fcd4fd1521f6f652c415f53c39b5bc27eb5a97b9fc6 /root/btc-forensics/tz78-work--logs--00-mkdir.log
[2026-12-21T07:34:46Z] R copied 89ba2cbe56ebfb4383dcf2783adf948c06eef371519e42cf3171e6761245d613 /root/btc-forensics/tz78-work--logs--01-stage.log
[2026-12-21T07:34:46Z] R copied bd8d4e4836f1d0557b62aaf2b137ee8caa94815710435b30f19f5a700bffe9b0 /root/btc-forensics/tz78-work--logs--02-fingerprint.log
[2026-12-21T07:34:46Z] R copied ee48813a06e9c6eef2a8f0cb3205ae81680cb2bacd25b934ca452160b405496f /root/btc-forensics/tz78-work--logs--03-host-gate.log
[2026-12-21T07:34:46Z] R copied 64a933ad7b3652e19dfc5636e77ec481597e8b9b854d74d87c99affc4428d77d /root/btc-forensics/tz78-work--logs--05-number.log
[2026-12-21T07:34:46Z] R copied 4dc77f2ddcfab3f4dea2c73581e1700fa56f95779fb42781f94ef643a1b9807b /root/btc-forensics/tz78-work--logs--05-refs-raw.txt
[2026-12-21T07:34:46Z] R copied 086deba5b0cab53fc718654a5a9364705370db8bb78ba0b59802bb5f3eb6d7d8 /root/btc-forensics/tz78-work--logs--05-refs.log
[2026-12-21T07:34:46Z] R copied 445f44a8f9fd78101755055e5f5cc35d17b5b8835f7559f8bd1e97795b3c0038 /root/btc-forensics/tz78-work--logs--31-branch.log
[2026-12-21T07:34:46Z] R copied af606ef773706519830fc691d2dc76c66bfb0ce3d1021c71fc19b85042bdda17 /root/btc-forensics/tz78-work--logs--31-pr.log
[2026-12-21T07:34:46Z] R copied a4f61ab783d10d07d302fe908250b03636dbc63beea7a521874dc36876c97816 /root/btc-forensics/tz78-work--logs--310-pack-1.log
[2026-12-21T07:34:46Z] R copied a9b29ae35e957b721738b6eed399326f85890f07180afcccf33c869d8db061a2 /root/btc-forensics/tz78-work--logs--310-pack-2.log
[2026-12-21T07:34:46Z] R copied 333cdbe58bb4efec25488712ecd898f57d1465b1a26402753c25929a47cff481 /root/btc-forensics/tz78-work--logs--311-upload.log
[2026-12-21T07:34:46Z] R copied e78abb8fffedfe59157247d6ff38fd22c82819d46453b5c6cc1f30b5f9b93ff9 /root/btc-forensics/tz78-work--logs--312-verify.log
[2026-12-21T07:34:46Z] R copied 2e49f76c2d1850e8e8c2787311195733b6182b4eaac961f806d8490b6459fa88 /root/btc-forensics/tz78-work--logs--313-host.log
[2026-12-21T07:34:46Z] R copied 2a95f74da219cb8f8ffa1e424eb6ddef6211e536c96d597c66a46bd4bf913069 /root/btc-forensics/tz78-work--logs--313-refs-raw.txt
[2026-12-21T07:34:46Z] R copied 741ab37d6ad495c1787446d0419b8cafd3df85da20dae6a3499c2abcd9a13e06 /root/btc-forensics/tz78-work--logs--313-refs.log
[2026-12-21T07:34:46Z] R copied 3be3c3bd1ed897ffab3c892a106e39984165a60ca846d70d2782028998006b30 /root/btc-forensics/tz78-work--logs--313-still.log
[2026-12-21T07:34:46Z] R copied b82b7e0ca03e212748b38e435ac09d1ee846fdf42ab929659f5b5819a025e82d /root/btc-forensics/tz78-work--logs--32-selftest.log
[2026-12-21T07:34:46Z] R copied 35421a338d89966d5debd51a69502b51b0e58155ea9a501049dc2bf68461e6ae /root/btc-forensics/tz78-work--logs--33-reclaim-scratch.log
[2026-12-21T07:34:46Z] R copied 95778f1e14e1365e9c86de45606ea6c4be15d070c8109e5fd8aec5cebc3bcc7f /root/btc-forensics/tz78-work--logs--33-scratch.log
[2026-12-21T07:34:46Z] R copied 751124874cb82924ad7dffe2ef61fcffb67a94fc6ecaf47f44e32f513e1712b8 /root/btc-forensics/tz78-work--logs--33-still.log
[2026-12-21T07:34:46Z] R copied 8b83991bd48c39ad4071da62ebdc9881372a9dabd80dc6e2c0e8c2162fa7dc35 /root/btc-forensics/tz78-work--logs--34-probe.log
[2026-12-21T07:34:46Z] R copied 0898a171d5f59efe2e3dd2d560abb6514b992a183cdab890eec717b0fb155379 /root/btc-forensics/tz78-work--logs--35-agree.log
[2026-12-21T07:34:46Z] R copied 1cf939b9c1e2e58429657e2c88ed7d6e71fa74e1135cdb9fc75514493e068779 /root/btc-forensics/tz78-work--logs--35-reference.log
[2026-12-21T07:34:46Z] R copied b7e2beddef175ca12dd3fd63b88be1444bad77372d1c71f93281d2c09873b6ec /root/btc-forensics/tz78-work--logs--35-rehearse.log
[2026-12-21T07:34:46Z] R copied b0523b815a3fa97485c96a781910351d97d9cb100675c5a2a55ac5071e167062 /root/btc-forensics/tz78-work--logs--36-frame.log
[2026-12-21T07:34:46Z] R copied 2882c151e825bd188d4e1fbd2e6eeb8b8aeb7376f62b575b6b165d69685ef7ca /root/btc-forensics/tz78-work--logs--37-census.log
[2026-12-21T07:34:46Z] R copied 17bde4ded88f164a0e00e878299dd3057c4d59d84f6fe36a2d3b6aa5442d14e7 /root/btc-forensics/tz78-work--logs--38-recensus.log
[2026-12-21T07:34:46Z] R copied 4ded49e26694c1409d2d40ac4c26544d14c3bdde2445650cb9ab834eebbb7046 /root/btc-forensics/tz78-work--logs--39-score-1.log
[2026-12-21T07:34:46Z] R copied a45bdd147e290e3e7f6bdd00717c5842cd219979dc6faa5364bdb76333527633 /root/btc-forensics/tz78-work--logs--39-score-2.log
[2026-12-21T07:34:46Z] R copied 982347db72571fcccf5775c149ce19200dcf877a6334e04b2206ec917a12fd23 /root/btc-forensics/tz78-work--logs--42-separation.log
[2026-12-21T07:34:46Z] R copied 3cdad3d931d031aa4ad31d4a2e43d951ac0eb518472887a5cd285d7477510b60 /root/btc-forensics/tz78-work--logs--9-reclaim.log
[2026-12-21T07:34:46Z] R copied f9cd1c443ca3c7cbb256e0aea6ca8818d9a367480795758f1d4178b40c7c2a42 /root/btc-forensics/tz78-work--recensus--census-kalshi.jsonl
[2026-12-21T07:34:46Z] R copied 142a80b2cd42fa7edb18bca21e11526007ec2b4734f9407694367aea23659cff /root/btc-forensics/tz78-work--recensus--frame-kalshi.jsonl
[2026-12-21T07:34:46Z] R copied 906304e4f487c1046a9d2e8582356170ff02ce29486d470229c60fa6b19c89f3 /root/btc-forensics/tz78-work--rehearsal--census-kalshi.jsonl
[2026-12-21T07:34:46Z] R copied 84134904304d432524dba13148737f196b22809671194e5419467f85d5014e26 /root/btc-forensics/tz78-work--rehearsal--frame-kalshi.jsonl
[2026-12-21T07:34:46Z] R release 583aad66c285c3b4e948d25b331663aca80b81bdee2530156887a5c2a968638b /root/tz78-work/rehearsal/instrument.json is tz78-rehearsal-reference.json of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R release ee01c78995bbb3f85e317b88bba8362ad4f8eb45a34165b35691c9a14351d37f /root/tz78-work/rehearsal/raw-census-kalshi.jsonl.gz is tz78-rehearsal-raw-census-kalshi.jsonl.gz of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R copied cdc4e42ab3888ecc3777e6fe70be587a022f1cd7f167e8de43db7519f096f518 /root/btc-forensics/tz78-work--rehearsal--raw-census-kalshi.jsonl.gz.idx
[2026-12-21T07:34:46Z] R release 961515f7b008d2cf1cf248743e07f20d5f85d2f2c4bbf98e3afb04c14df98e4e /root/tz78-work/rehearsal/raw-frame-kalshi.jsonl.gz is tz78-rehearsal-raw-frame-kalshi.jsonl.gz of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R copied 49d6fbdc80f19e35e693f9a398a7d9e7ec5881f40420865b7d7561e3f18e1bcc /root/btc-forensics/tz78-work--rehearsal--raw-frame-kalshi.jsonl.gz.idx
[2026-12-21T07:34:46Z] R release 583aad66c285c3b4e948d25b331663aca80b81bdee2530156887a5c2a968638b /root/tz78-work/rehearsal/reference.json is tz78-rehearsal-reference.json of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R release f6a99885f72a5ca193e66cf0f98bb3dcc11d9dd5bc11709ca8e0f563a9a7d969 /root/tz78-work/release/tz78-census-kalshi.jsonl.gz is tz78-census-kalshi.jsonl.gz of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R release 45ff2c5669c8551f2c544d75ff7b0055501b95b000e75957f63fba8ecc5b44d9 /root/tz78-work/release/tz78-frame-kalshi.jsonl.gz is tz78-frame-kalshi.jsonl.gz of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R release 6a390da91cdbd31750b47e3810e4863c3809941c8e3770e374684a4fd5729ed2 /root/tz78-work/release/tz78-raw-census-kalshi.jsonl.gz is tz78-raw-census-kalshi.jsonl.gz of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R release 304abebc3d003027549e12d94722463d93f7ab6d44ca8dea414aaf1e11925f1f /root/tz78-work/release/tz78-raw-frame-kalshi.jsonl.gz is tz78-raw-frame-kalshi.jsonl.gz of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R release 583aad66c285c3b4e948d25b331663aca80b81bdee2530156887a5c2a968638b /root/tz78-work/release/tz78-rehearsal-instrument.json is tz78-rehearsal-reference.json of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R release ee01c78995bbb3f85e317b88bba8362ad4f8eb45a34165b35691c9a14351d37f /root/tz78-work/release/tz78-rehearsal-raw-census-kalshi.jsonl.gz is tz78-rehearsal-raw-census-kalshi.jsonl.gz of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R release 961515f7b008d2cf1cf248743e07f20d5f85d2f2c4bbf98e3afb04c14df98e4e /root/tz78-work/release/tz78-rehearsal-raw-frame-kalshi.jsonl.gz is tz78-rehearsal-raw-frame-kalshi.jsonl.gz of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R release 583aad66c285c3b4e948d25b331663aca80b81bdee2530156887a5c2a968638b /root/tz78-work/release/tz78-rehearsal-reference.json is tz78-rehearsal-reference.json of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R release d1ee9bd692eea76072cfe0ef58bd96f4cf678556c44866e2c8d31a1874f70d54 /root/tz78-work/release/tz78-score.json is tz78-score.json of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R copied f9cd1c443ca3c7cbb256e0aea6ca8818d9a367480795758f1d4178b40c7c2a42 /root/btc-forensics/tz78-work--run--census-kalshi.jsonl
[2026-12-21T07:34:46Z] R copied 142a80b2cd42fa7edb18bca21e11526007ec2b4734f9407694367aea23659cff /root/btc-forensics/tz78-work--run--frame-kalshi.jsonl
[2026-12-21T07:34:46Z] R release 6a390da91cdbd31750b47e3810e4863c3809941c8e3770e374684a4fd5729ed2 /root/tz78-work/run/raw-census-kalshi.jsonl.gz is tz78-raw-census-kalshi.jsonl.gz of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R release 304abebc3d003027549e12d94722463d93f7ab6d44ca8dea414aaf1e11925f1f /root/tz78-work/run/raw-frame-kalshi.jsonl.gz is tz78-raw-frame-kalshi.jsonl.gz of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R release d1ee9bd692eea76072cfe0ef58bd96f4cf678556c44866e2c8d31a1874f70d54 /root/tz78-work/run/score.json is tz78-score.json of tz-78-gf0-inputs
[2026-12-21T07:34:46Z] R copied e4699069bf8f57363415890d5297bdc476ee874d504a82703e82eb240b2e56e6 /root/btc-forensics/tz78-work--stage--tz78-reference.py
[2026-12-21T07:34:46Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz78-work--stage--research--tz56-k0-favourite.py
[2026-12-21T07:34:46Z] R copied f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c /root/btc-forensics/tz78-work--stage--research--tz78-gf0-gas-follow.py
[2026-12-21T07:34:46Z] RECLAIM PASS: 67 files considered, 32 named by a report, 32 kept by name, 48 copied, 0 already held, 16 left to the Release tz-78-gf0-inputs that holds them; forensic store 3841 -> 3889 files
[2026-12-21T07:34:46Z] malloc tuned: True
[2026-12-21T07:34:46Z] peak memory of this run: 35831808 bytes
[2026-12-21T07:34:46Z] opens, requests and processes refused: 0
exit=0
```

- **The 16 files left to the Release** are the hard-linked and identical copies of its nine assets. They have eight distinct digests, because the rehearsal's two figure files hold the same bytes.
- **The worktree** `wt` held no file but its `HEAD`'s, at its upstream `77be16b`.
- **The forensic store** went from 3,841 to 3,889 files.
- **Not kept:** the helper `draft/fp-table.md` (§6 item 10). It was considered, and it is neither named by a report nor kept by name.

**Step 3:** B-RECLAIM-OWN, which the session ran without refusal. Its output went into the session's scratchpad, the one exception of TZ §0.0, and is quoted whole:

```
$ cd /root && git -C /root/btc-5m-twap worktree remove /root/tz78-work/wt && rm -rf /root/tz78-work && test -e /root/tz78-work; echo "tz78-work exit=$?"; git -C /root/btc-5m-twap worktree list
tz78-work exit=1
/root/btc-5m-twap       37b4288 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

`exit=1`: `/root/tz78-work` is gone. The worktree list holds the two worktrees map §3 registers: the primary checkout and `/root/btc-recorder-svc`.

**Step 4:** this report, finished from the draft and the outputs above, committed and pushed to `main`.
