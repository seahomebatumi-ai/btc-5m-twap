# TZ-89 report — TE1's unit, Kalshi's daily market of Truflation's electric-vehicle index by the metals' public prices, live in KM1's place — **TE1 RUNS**

**For the Boss, first:**

1. **TE1 runs since 2026-12-25 15:14:01 UTC**, 19:14 in Batumi, by the bytes of Appendix A, and **KM1 has ended**: switched off after its last line at 15:12:33 UTC, disabled, its stop record written; what it had bought is held to settlement. GF1 ran on beside it, untouched.
2. **Its first twenty minutes:** `G-LIVE PASS: 6 of 6`, `21 of 21` whole minutes decided, no hold, no error. The forecast for the event of 25 December stood at `1032.2`, its deviation `0.78%`, at the prove; the last published value is printed by no line of this run, and «Статус» in the chat gives both (§6 item 3). **TE1 made one purchase:** `10` contracts Yes of `KXTRUEV-26DEC25-T1038.85` at `0.13`, `1.30` USD and a fee of `0.0792`, answered in `274` ms. The prove before it bought `0.01` contract at `0.67`, answered in `215` ms.
3. **Your next action:** send `DONE TZ-89` to the Architect. Pull request #88 waits for the verdict and is not merged. Nothing is to be pressed; TE1 speaks in the chat that was KM1's.

**Canonical filename:** `TZ-89-te1-unit-report.md`, from the TZ's `TZ-89-te1-unit.md`. **Executed** 2026-12-25 from 15:09 UTC on the capture host and the Kalshi host. **Model:** the one the TZ's header names first, read from the session's own record of the model last served; its identifier is given in the chat (§6 item 1). Figures are quoted from lines the unit, the instrument or a block printed. Logs are cited as `logs/<name>` and kept in `/root/btc-forensics/` as `tz89-work--logs--<name>`.

## 0. Fingerprint

**Map revision read:** `2026-12-25-b`. **Anchors read from map §0:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3` — each the TZ's.

```
[2026-12-25T15:09:35Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-25T15:09:35Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-25T15:09:35Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-25T15:09:35Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-25T15:09:35Z] SYSTEM-MAP.md                                      1428 lines   708137 bytes 245b26ef94b0fe4b276a6a932b877d328a2b3021e5e354b1642bff02f9333449 reported
[2026-12-25T15:09:35Z] SYSTEM-MAP.md 1428 lines 708137 bytes sha256 245b26ef94b0fe4b276a6a932b877d328a2b3021e5e354b1642bff02f9333449
[2026-12-25T15:09:35Z] FINGERPRINT PASS: revision 2026-12-25-b; anchors 6 of 6, 4 re-derived; rows 122: frozen 119 of 119 equal, tracked 2, reported 1
[2026-12-25T15:09:35Z] PEAK 31178752 bytes; refused by the hook 0; exit 0
```

**Every row of map §0's table**, `122`, as `I0 fingerprint` printed it (`logs/02-fingerprint.log`), at `main` `ec200f6`:

| path | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,428 | 708,137 | `245b26ef94b0fe4b276a6a932b877d328a2b3021e5e354b1642bff02f9333449` | reported |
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
| `research/tz84-live-records.py` | 1,170 | 60,073 | `332d304d56223a3de7e9b7c8e860dd6f2c1a1c088013030095ef0de3cfa93543` | frozen equal |
| `research/tz86-gf1-read-host.py` | 62 | 2,987 | `0df021f80185e83b8caa096b45fc99d9893b0839090af5b4bef99e1dba394114` | frozen equal |
| `research/tz87-ng0-natgas-follow.py` | 975 | 59,271 | `534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474` | frozen equal |
| `research/tz88-te0-truev.py` | 1,259 | 75,446 | `a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0` | frozen equal |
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
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` | frozen equal |
| `advisor/adv3.py` | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` | frozen equal |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` | frozen equal |
| `advisor/selftest-adv3.py` | 256 | 19,111 | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` | frozen equal |
| `.gitignore` | 5 | 252 | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` | tracked |

## 1. Input

Read: the TZ and the map on `main` at `ec200f6`, the TZ's own SHA-256 `b522004c0099582f074da600b8612ab88d66287a91eb4d46a44ba9b53799cd96`, and the committed files §0.1's script copies. The run publishes no dataset and **nothing was re-collected**. No credential, and no file of a unit's record, was printed. `mkdir` of the work tree printed `exit=0`.

§0.0, run again into `logs/00-ready.log`, and §0.1, `logs/01-stage.log`:

```
ready=1 ; map ['2026-12-25-b']; 8117530624 bytes free on /var/lib, 5661691000 needed; MemAvailable 196374528, 157499106 needed; Fri 2026-12-25T15:09:23Z
```

```
/root/tz89-work/stage/b-deploy.sh 141 8459 0df4e8fefd22c6c06bb79893747ef05c1d3d25b606b717a6a0be8b275f27380b
/root/tz89-work/stage/deploy/systemd/te1-bot.service 33 1443 dbd2dc39854efdfb2d20709c673d51f6b42d0b793ce926d504f1fb98027c5897
/root/tz89-work/stage/engine/gf1-bot.py 2422 145881 8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf
/root/tz89-work/stage/engine/k2-bot.py 3012 160168 bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906
/root/tz89-work/stage/engine/km1-bot.py 4127 249043 184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2
/root/tz89-work/stage/engine/te1-bot.py 1985 122430 b25f4b3a2fd602321295d7636770b97bb0ab065ce0d27b64b0e7c7540528860e
/root/tz89-work/stage/engine/te1-bot.service 33 1443 dbd2dc39854efdfb2d20709c673d51f6b42d0b793ce926d504f1fb98027c5897
/root/tz89-work/stage/engine/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz89-work/stage/engine/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07
/root/tz89-work/stage/engine/tz78-gf0-gas-follow.py 1394 80003 f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c
/root/tz89-work/stage/engine/tz88-te0-truev.py 1259 75446 a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0
/root/tz89-work/stage/records.patch 91 6814 245327980fe2797872b63ccf4becdad48cc18069bae0d25832ddf790c543934b
/root/tz89-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz89-work/stage/research/tz72-km1-v3.py 1063 59536 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34
/root/tz89-work/stage/research/tz79-gf1-unit.py 209 9191 83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9
/root/tz89-work/stage/research/tz89-te1-unit.py 62 2988 022cfea2c424c0de7163556bedfddb638399f7de82653fd8319ede058bd888c0
```

The instrument's self-test, `logs/01-selftest.log`, its result lines, and §0.5, `logs/05-number.log` and `logs/05-refs.log`:

```
[2026-12-25T15:09:33Z] SELFTEST PASS: 4 checks
[2026-12-25T15:09:35Z] SELFTEST PASS: 67 of 67 checks
[2026-12-25T15:09:35Z] PEAK 39092224 bytes; refused by the hook 0; exit 0
```

```
[2026-12-25T15:09:35Z] origin/main ec200f605918bf8fe4395cfacd7e2c448c0cf5bb: 206 paths under CryptoTZ/ and CryptoReports/; of the number TZ-89-: ['CryptoTZ/TZ-89-te1-unit.md'] and []
[2026-12-25T15:09:35Z] NUMBER PASS - 2 of 2
[2026-12-25T15:09:35Z] PEAK 29085696 bytes; refused by the hook 0; exit 0
exit=0
refs exit=0
```

**The run's files, by SHA-256:**

| file | SHA-256 |
|---|---|
| `logs/00-ready.log` | `35c5f5f546142f24a78efa16195da9613022b50ea082ee5db9d5b66504369e6f` |
| `logs/01-selftest.log` | `3842bd477921e2ed69cdf2ee1279c7c4ae8113b5fde7e92c8475af3226903d1d` |
| `logs/01-stage.log` | `ed5b0cd1d792ad664689a43c7b7ab21cebcf1b6041067fdd35bacecac0c8de14` |
| `logs/02-fingerprint.log` | `6488a2313f9fff45d0e8ff0c5ba7ba17075abf5121db5d1d8c7ff3fa52d3ee95` |
| `logs/03-host-gate.log` | `7d9531c06703f9144665ed6186b8dd53088e696231a739825cff41a167545393` |
| `logs/05-number.log` | `47c5de846b4145b4a1c51de8c1b1509f6101971c4d4a1a4b94e451cae74f2b7b` |
| `logs/05-refs.log` | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/06-access.log` | `4d250ab0672c5a066518c0a8b7d400b48dfcc7350645d8139eaf347e27957364` |
| `logs/06-logins.log` | `5d6dfa3116cc6a4f6deee5662d862b458df6645c24fe2b3310e40140b76c55e3` |
| `logs/06-ready.log` | `fdc9c47edc86a507976bb775263277584fa58ad2d6e60b6e0bfe014b114d034f` |
| `logs/06-studio.log` | `4154b0260a2de7e841a6eaa58ff0bb552b4bcf22f7978587df6584147514a711` |
| `logs/06-te1-selftest.log` | `9ae61865941ab1105a83c7a3bee23704c2451131ee74631fa6175fad8528c9e5` |
| `logs/31-branch.log` | `fb477d1a77f2a3f4461d7056cf260bfb5ef5e4be84cc107e668dda4f605c0257` |
| `logs/31-pr.log` | `c4a9c58b8ab02238dce191edf2aeb38d0c95ad5697538a459926ee382eff6feb` |
| `logs/32-deploy.log` | `e9cba5ced172e164e09900c7c0d5b786016e967504d265a9e0b9d8b1572e1b39` |
| `logs/32-start.log` | `b2a135e8620577cf62ee2665a7712dc9e8b1cb7b0dfa09b2344420a5da415650` |
| `logs/33-reclaim-scratch.log` | `673329a91a8a8a7f6d2eaf8acd41e134e4fc9322cc733b3b4c4c222909f57d1b` |
| `logs/33-scratch.log` | `a02023c5b1b7828d6730a5231ea4000b0822bf9fac12087fe0f1bd7bdbd94b9d` |
| `logs/34-live.log` | `264d25cd3bb90fc3fffa3e523f417781947ceb5879da2867b3f5430e4b8c2d93` |
| `logs/35-records-selftest.log` | `fba55ef594a882c1c1a7330573037a8c5fe5e45a244c3100e1b6ee03533efd94` |
| `logs/35-records.log` | `78a04a40e210e0d0d0a1c265343f7076e282427914278b4484e6f1ba4c4b5ec4` |
| `logs/36-host.log` | `983a2e2c249ccb6a4ccedec5ca6d397f2a8c634fab475991382bd29f0f9f960a` |
| `logs/36-print.log` | `0d75220915a034509566b47c3e9e571db59a2e81d44d35d63dd2d69f1608561b` |
| `logs/36-refs.log` | `eef153924a9ce08bf83942ea25dbebee120e87e0d1db8f1839bfedd1aa627856` |
| `logs/9-kalshi.log` | `4634d80bd2d3266579d7ee423762bf1ee54293436f7fbec60aab969dd9773d88` |
| `stage/b-deploy.sh` | `0df4e8fefd22c6c06bb79893747ef05c1d3d25b606b717a6a0be8b275f27380b` |
| `stage/records.patch` | `245327980fe2797872b63ccf4becdad48cc18069bae0d25832ddf790c543934b` |
| `stage/deploy/systemd/te1-bot.service` | `dbd2dc39854efdfb2d20709c673d51f6b42d0b793ce926d504f1fb98027c5897` |
| `stage/engine/gf1-bot.py` | `8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf` |
| `stage/engine/k2-bot.py` | `bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906` |
| `stage/engine/km1-bot.py` | `184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2` |
| `stage/engine/te1-bot.py` | `b25f4b3a2fd602321295d7636770b97bb0ab065ce0d27b64b0e7c7540528860e` |
| `stage/engine/te1-bot.service` | `dbd2dc39854efdfb2d20709c673d51f6b42d0b793ce926d504f1fb98027c5897` |
| `stage/engine/tz56-k0-favourite.py` | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `stage/engine/tz58-kalshi-host.py` | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` |
| `stage/engine/tz78-gf0-gas-follow.py` | `f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c` |
| `stage/engine/tz88-te0-truev.py` | `a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0` |
| `stage/research/tz56-k0-favourite.py` | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `stage/research/tz72-km1-v3.py` | `3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34` |
| `stage/research/tz79-gf1-unit.py` | `83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9` |
| `stage/research/tz89-te1-unit.py` | `022cfea2c424c0de7163556bedfddb638399f7de82653fd8319ede058bd888c0` |

## 2. Measurements

### 2.1 The capture host, §0.3 (`logs/03-host-gate.log`)

```
Fri Dec 25 03:09:36 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     204700 kB
SwapTotal:       3174396 kB
SwapFree:        2677976 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8116101120
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
MainPID=3356091
NRestarts=0
Id=adv3-bot.service
ActiveState=active

MainPID=3356297
NRestarts=0
Id=liq-guard.service
ActiveState=active

MainPID=3356444
NRestarts=0
Id=wx1-paper.service
ActiveState=active

Id=live-records.timer
ActiveState=active
4232
1
/root/btc-5m-twap       ec200f6 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/2b244e11-ed82-52af-bd18-b68822a73210/scratchpad
total 80
drwx------ 18 root root  4096 Dec 25 07:28 .
drwx------ 57 root root 12288 Dec 25 07:28 ..
drwx------  3 root root  4096 Dec 25 06:51 093ab08f-dd52-5c7a-90f0-106082dc85cb
drwx------  3 root root  4096 Dec 25 06:48 165eb305-ec92-46c9-96be-80267d89aceb
drwx------  3 root root  4096 Dec 25 06:28 257b3acd-0e4f-4b60-a34a-b4dd92e70a4d
drwx------  5 root root  4096 Dec 25 15:08 2b244e11-ed82-52af-bd18-b68822a73210
drwx------  3 root root  4096 Dec 25 06:51 3de73894-ae41-48c2-9827-6030095219f5
drwx------  5 root root  4096 Dec 22 21:44 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7
drwx------  3 root root  4096 Dec 25 06:28 7ffb54c6-b868-4d44-b175-03a4220fd507
drwx------  3 root root  4096 Dec 21 21:30 82ce2cfe-ef6b-4607-b58f-46c5e471d556
drwx------  3 root root  4096 Dec 25 06:28 918ac4e6-65df-4fcd-ad37-bde4653a8f3f
drwx------  3 root root  4096 Dec 25 07:28 955bd5c7-2a07-48e2-b0d9-4b35131d5d08
drwx------  3 root root  4096 Dec 25 06:28 a2b39010-f43f-473e-ba99-bd2c8c601a2e
drwx------  3 root root  4096 Dec 25 06:48 b956fe43-d637-5a7e-8f5a-f707aebe602a
drwx------  3 root root  4096 Dec 25 06:28 bbead565-12ff-4919-8ad8-c51873dea60c
drwx------  4 root root  4096 Dec 25 06:26 d40ab041-4414-44a6-bd8c-58f0908108a6
drwx------  3 root root  4096 Dec 25 06:28 daaf7947-ff3b-4b5f-b42c-cc98e9192a97
drwx------  3 root root  4096 Dec 25 06:28 f65c2469-2163-4e27-8788-e48fa68598cb
```

H1: one path. H2: `/dev/vda2`, `31612203008`, and `10`. H3: `3.12.3`. H4: `1`. The disk: `8116101120` bytes, at least `5,661,691,000`. The memory: `204700` kB, which is `209,612,800` bytes, at least `157,499,106`, on the first read. Six of six.

### 2.2 The Kalshi host, §0.6 (`logs/06-*.log`)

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
/root/tz89-work exit=1
/usr/bin/systemd-run
/usr/bin/cmp
/usr/bin/install
/usr/bin/perl
tools exit=0
8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf  /root/gf1-bot-svc/gf1-bot.py
184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2  /root/km1-bot-svc/km1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  /root/km1-bot-svc/k2-bot.py
0
MainPID=3430748
NRestarts=0
Id=gf1-bot.service
ActiveState=active
UnitFileState=enabled

MainPID=3430745
NRestarts=0
Id=km1-bot.service
ActiveState=active
UnitFileState=enabled

MainPID=0
NRestarts=0
Id=wx2-bot.service
ActiveState=failed
UnitFileState=enabled

Id=kalshi-attest.timer
ActiveState=active
UnitFileState=enabled
mkdir exit=0
copy exit=0
8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf  engine/gf1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  engine/k2-bot.py
184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2  engine/km1-bot.py
b25f4b3a2fd602321295d7636770b97bb0ab065ce0d27b64b0e7c7540528860e  engine/te1-bot.py
dbd2dc39854efdfb2d20709c673d51f6b42d0b793ce926d504f1fb98027c5897  engine/te1-bot.service
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  engine/tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  engine/tz58-kalshi-host.py
f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c  engine/tz78-gf0-gas-follow.py
a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0  engine/tz88-te0-truev.py
0df4e8fefd22c6c06bb79893747ef05c1d3d25b606b717a6a0be8b275f27380b  b-deploy.sh
022cfea2c424c0de7163556bedfddb638399f7de82653fd8319ede058bd888c0  tz89-te1-unit.py
83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9  tz79-gf1-unit.py
3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34  tz72-km1-v3.py
[2026-12-25T15:09:48Z] TE1 te1-bot.py host, python 3.12.3
[2026-12-25T15:09:48Z] KH1 Ubuntu 24.04 PASS
[2026-12-25T15:09:48Z] KH2 Python 3.12 PASS
[2026-12-25T15:09:48Z] KH3 not the capture host PASS
[2026-12-25T15:09:48Z] KH4 not the live host in Sofia PASS
[2026-12-25T15:09:48Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-25T15:09:48Z] KH PASS: 5 of 5
[2026-12-25T15:09:48Z] END host; peak 57057280 bytes; refused 0; lookups 0, requests 0
KH exit=0
```

The two pinned keys, `root`, every `exit` value, the installed files' three hashes and the copy's thirteen are §0.6's; the count of TE1's files was `0`.

G-LOGINS, `logs/06-logins.log`: its lines `L1` to `L5`, its `ACCOUNT` lines and its last two:

```
[2026-12-25T15:09:55Z] ACCOUNT linuxuser can log in; authorized keys none
[2026-12-25T15:09:55Z] ACCOUNT root can log in; authorized keys ['SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II']
[2026-12-25T15:09:55Z] L1 the journal holds this boot from its first minute PASS
[2026-12-25T15:09:55Z] L2 every acceptance root's from the capture host, by the Executor's key or B-ACCESS's password, or the Boss's own at 15:07:03 PASS
[2026-12-25T15:09:55Z] L3 wtmp read, every network session of this boot from the capture host or the Boss's own login PASS
[2026-12-25T15:09:55Z] L4 root's one authorized key the Executor's PASS
[2026-12-25T15:09:55Z] L5 no other account holds a key PASS
logins exit=0
sessions of another address but the Boss's own of 2026-11-28: 0
```

The host read, `logs/06-studio.log`, whole:

```
[2026-12-25T15:10:01Z] SELFTEST PASS: 4 checks
[2026-12-25T15:10:01Z] PEAK 22151168 bytes; refused by the hook 0; exit 0
[2026-12-25T15:10:01Z] HOST `/`: 24566575104 bytes, 7202246656 available
[2026-12-25T15:10:01Z] HOST memory: MemTotal=1002115072 MemAvailable=429797376 SwapTotal=2516578304 SwapFree=2106851328
[2026-12-25T15:10:01Z] HOST km1-bot.service: MainPID=3430745 NRestarts=0 MemoryPeak=201461760 ActiveState=active UnitFileState=enabled
[2026-12-25T15:10:01Z] HOST gf1-bot.service: MainPID=3430748 NRestarts=0 MemoryPeak=48750592 ActiveState=active UnitFileState=enabled
[2026-12-25T15:10:01Z] HOST k2-bot.service: MainPID=0 NRestarts=0 MemoryPeak=0 ActiveState=failed UnitFileState=disabled
[2026-12-25T15:10:01Z] HOST kalshi-attest.timer: ActiveState=active UnitFileState=enabled
[2026-12-25T15:10:01Z] HOST te1-bot.service: MainPID=0 NRestarts=0 MemoryPeak=[not set] ActiveState=inactive UnitFileState=
[2026-12-25T15:10:01Z] HOST wx2-bot.service: MainPID=0 NRestarts=0 MemoryPeak=[not set] ActiveState=failed UnitFileState=enabled
[2026-12-25T15:10:01Z] STUDIO installed True: studio-* users 8; units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']; trees ['/srv/studio', '/etc/studio', '/var/lib/studio', '/usr/local/libexec/studio']; Docker True
[2026-12-25T15:10:01Z] STUDIO PASS (1) studio-app.slice's limits, each at or under item 233's: MemoryHigh=419430400 MemoryMax=471859200 MemorySwapMax=1610612736 CPUWeight=20 IOWeight=20
[2026-12-25T15:10:01Z] STUDIO PASS (1) Docker and containerd in it: containerd.service=studio-app.slice docker.service=studio-app.slice
[2026-12-25T15:10:01Z] STUDIO FAIL (2) Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio
[2026-12-25T15:10:01Z] STUDIO PASS (2) / keeps 6 GB: 7202246656 bytes available
[2026-12-25T15:10:01Z] STUDIO PASS (4) no studio-* user in docker: docker: 
[2026-12-25T15:10:01Z] STUDIO PASS (4) Docker's socket root:docker 0660: [432, 0, 'docker']
[2026-12-25T15:10:01Z] STUDIO PASS (4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount outside the studio's paths: 3 containers
[2026-12-25T15:10:01Z] STUDIO PASS (4) one container published, on 80 and 443 alone: studio-caddy-1:[80, 443]
[2026-12-25T15:10:01Z] STUDIO PASS (4) listening beyond loopback: 22, 80 and 443 alone: ports [22, 80, 443]
[2026-12-25T15:10:01Z] STUDIO PASS (5) studio-* users: system, nologin, no SSH key, no sudo: users 8; breaching []; sudoers naming them []
[2026-12-25T15:10:01Z] STUDIO PASS (6) no apt upgrade since 2026-11-28: 82 commands, upgrades []
[2026-12-25T15:10:01Z] STUDIO PASS (6) nothing pip-installed into the system Python: 0 entries []
[2026-12-25T15:10:01Z] STUDIO PASS (7) our drop-ins and K2's unit file byte for byte: 00-btc-5m-twap.conf equal zz-btc-5m-twap-limits.conf equal zz-btc-5m-twap-swap.conf equal k2-bot.service equal
[2026-12-25T15:10:01Z] STUDIO PASS (7) the swap and vm.swappiness: ['/swapfile', 2516582400, True] swappiness 10
[2026-12-25T15:10:01Z] STUDIO PASS (7) time synchronized, the automatic reboot unset: synchronized True, automatic reboot []
[2026-12-25T15:10:01Z] STUDIO read, not judged: boot 2026-11-28T13:23:40Z; uninstall []; the studio's units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']
[2026-12-25T15:10:01Z] G-STUDIO FAIL: 14 of 15 conditions hold - reported to the Boss, not a gate of this run (TZ-72 section 0.6)
[2026-12-25T15:10:01Z] STUDIO READ: a report, which the run goes on past; TZ-72's reader ended 4
[2026-12-25T15:10:01Z] PEAK 22151168 bytes; refused by the hook 0; exit 0
studio exit=0
```

TE1's self-test there, `logs/06-te1-selftest.log`, its last three lines, and G-READY's first read, `logs/06-ready.log`, whole:

```
[2026-12-25T15:11:44Z] SELFTEST PASS: 105 checks; peak 63492096 bytes; refused 0; lookups 0, requests 0
[2026-12-25T15:11:44Z] END selftest; peak 63492096 bytes; refused 0; lookups 0, requests 0
te1 selftest exit=0
```

```
[2026-12-25T15:11:46Z] TE1 te1-bot.py ready, python 3.12.3
[2026-12-25T15:11:46Z] MemAvailable read 1: 406863872 bytes, floor 201432000
[2026-12-25T15:11:46Z] available on /: 7202242560 bytes, floor 2247483648
[2026-12-25T15:11:49Z] ACCOUNT {'trading': True, 'subaccounts': [1], 'cash': '107453/2500', 'own_resting': 0, 'series': True, 'open': 15, 'values': 8, 'forecast': {'26DEC25': [1032.2, '0.78%']}, 'metals': {'COPPERUSDT': 5.523, 'XPTUSDT': 1393.43, 'XPDUSDT': 941.95}, 'bot': True}
[2026-12-25T15:11:49Z] R1 the exchange trading PASS
[2026-12-25T15:11:49Z] R2 this key's one subaccount 1: Kalshi's listing of balances holds its rows alone PASS
[2026-12-25T15:11:49Z] R3 its cash on shard 0 at least 20 USD PASS
[2026-12-25T15:11:49Z] R4 none of the unit's own orders resting PASS
[2026-12-25T15:11:49Z] R5 the series at the fee type quadratic PASS
[2026-12-25T15:11:49Z] R6 an event open, at least 10 markets PASS
[2026-12-25T15:11:49Z] R7 Binance's prices of the three metals PASS
[2026-12-25T15:11:49Z] R8 a forecast made for every event open PASS
[2026-12-25T15:11:49Z] R9 the bot answers, its chat pinned PASS
[2026-12-25T15:11:49Z] G-READY PASS: 9 of 9
[2026-12-25T15:11:49Z] END ready; peak 56958976 bytes; refused 0; lookups 3, requests 12
ready exit=0
```

### 2.3 B-DEPLOY, whole (`logs/32-start.log`, `logs/32-deploy.log`)

```
Fri Dec 25 03:12:23 PM UTC 2026
Running as unit: tz89-deploy-1798211544.service; invocation ID: a0e365f43cbf450193fa38b3fa58f1bd
run exit=0
```

```
2026-12-25T15:12:24.382Z B-DEPLOY BEGIN pid 3577227
te1-bot.py: OK
k2-bot.py: OK
km1-bot.py: OK
gf1-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
tz78-gf0-gas-follow.py: OK
tz88-te0-truev.py: OK
te1-bot.service: OK
[2026-12-25T15:12:24Z] TE1 te1-bot.py host, python 3.12.3
[2026-12-25T15:12:24Z] KH1 Ubuntu 24.04 PASS
[2026-12-25T15:12:24Z] KH2 Python 3.12 PASS
[2026-12-25T15:12:24Z] KH3 not the capture host PASS
[2026-12-25T15:12:24Z] KH4 not the live host in Sofia PASS
[2026-12-25T15:12:24Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-25T15:12:24Z] KH PASS: 5 of 5
[2026-12-25T15:12:24Z] END host; peak 56926208 bytes; refused 0; lookups 0, requests 0
2026-12-25T15:12:24.965Z B-DEPLOY GF1 before: MainPID=3430748 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
2026-12-25T15:12:24.977Z B-DEPLOY KM1 before: MainPID=3430745 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled its stop record: none
te1-bot.py: OK
k2-bot.py: OK
km1-bot.py: OK
gf1-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
tz78-gf0-gas-follow.py: OK
tz88-te0-truev.py: OK
te1-bot.service: OK
[2026-12-25T15:12:27Z] TE1 te1-bot.py ready, python 3.12.3
[2026-12-25T15:12:27Z] MemAvailable read 1: 373411840 bytes, floor 201432000
[2026-12-25T15:12:27Z] available on /: 7201132544 bytes, floor 2247483648
[2026-12-25T15:12:30Z] ACCOUNT {'trading': True, 'subaccounts': [1], 'cash': '107453/2500', 'own_resting': 0, 'series': True, 'open': 15, 'values': 8, 'forecast': {'26DEC25': [1032.2, '0.78%']}, 'metals': {'COPPERUSDT': 5.523, 'XPTUSDT': 1393.37, 'XPDUSDT': 941.95}, 'bot': True}
[2026-12-25T15:12:30Z] R1 the exchange trading PASS
[2026-12-25T15:12:30Z] R2 this key's one subaccount 1: Kalshi's listing of balances holds its rows alone PASS
[2026-12-25T15:12:30Z] R3 its cash on shard 0 at least 20 USD PASS
[2026-12-25T15:12:30Z] R4 none of the unit's own orders resting PASS
[2026-12-25T15:12:30Z] R5 the series at the fee type quadratic PASS
[2026-12-25T15:12:30Z] R6 an event open, at least 10 markets PASS
[2026-12-25T15:12:30Z] R7 Binance's prices of the three metals PASS
[2026-12-25T15:12:30Z] R8 a forecast made for every event open PASS
[2026-12-25T15:12:30Z] R9 the bot answers, its chat pinned PASS
[2026-12-25T15:12:30Z] G-READY PASS: 9 of 9
[2026-12-25T15:12:30Z] END ready; peak 56950784 bytes; refused 0; lookups 3, requests 12
Removed "/etc/systemd/system/multi-user.target.wants/km1-bot.service".
[2026-12-25T15:12:33Z] SERVE exit 0; peak 128286720 bytes; refused 0; lookups 11, requests 32472
[2026-12-25T15:12:33Z] END serve; peak 128286720 bytes; refused 0; lookups 11, requests 32472
Removed "/etc/systemd/system/timers.target.wants/kalshi-attest.timer".
2026-12-25T15:12:34.692Z B-DEPLOY KM1 ended: MainPID=0 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=inactive SubState=dead UnitFileState=disabled its stop record: ended by TZ-89; the attestation's timer inactive disabled
2026-12-25T15:12:34.694Z B-DEPLOY G-PROVE: nothing resting on the subaccount; a hundredth of a contract bought, a bid nothing meets, two whole minutes looked at
[2026-12-25T15:12:35Z] TE1 te1-bot.py prove, python 3.12.3
[2026-12-25T15:12:35Z] MemAvailable read 1: 509300736 bytes, floor 201432000
[2026-12-25T15:12:35Z] available on /: 7201144832 bytes, floor 2247483648
[2026-12-25T15:12:38Z] R1 the exchange trading PASS
[2026-12-25T15:12:38Z] R2 this key's one subaccount 1: Kalshi's listing of balances holds its rows alone PASS
[2026-12-25T15:12:38Z] R3 its cash on shard 0 at least 20 USD PASS
[2026-12-25T15:12:38Z] R4 none of the unit's own orders resting PASS
[2026-12-25T15:12:38Z] R5 the series at the fee type quadratic PASS
[2026-12-25T15:12:38Z] R6 an event open, at least 10 markets PASS
[2026-12-25T15:12:38Z] R7 Binance's prices of the three metals PASS
[2026-12-25T15:12:38Z] R8 a forecast made for every event open PASS
[2026-12-25T15:12:38Z] R9 the bot answers, its chat pinned PASS
[2026-12-25T15:12:38Z] G-READY PASS: 9 of 9
[2026-12-25T15:14:00Z] ACCOUNT {'trading': True, 'subaccounts': [1], 'cash': '107453/2500', 'own_resting': 0, 'series': True, 'open': 15, 'values': 8, 'forecast': {'26DEC25': [1032.2, '0.78%']}, 'metals': {'COPPERUSDT': 5.523, 'XPTUSDT': 1393.37, 'XPDUSDT': 941.95}, 'bot': True}
[2026-12-25T15:14:00Z] G-ALONE PASS
[2026-12-25T15:14:00Z] G-BOOKS PASS
[2026-12-25T15:14:00Z] G-BUY PASS
[2026-12-25T15:14:00Z] G-FEE PASS
[2026-12-25T15:14:00Z] G-NONE PASS
[2026-12-25T15:14:00Z] G-LOOK PASS
[2026-12-25T15:14:00Z] PROVE record prove-1.json: resting 0; books [1, 1]; bought {'ticker': 'KXTRUEV-26DEC25-T1028.85', 'side': 'yes', 'price': '67/100', 'fill': '1/100', 'cost': '67/10000', 'fee': '1/5000', 'at_ask': '146', 'ms': 215}, on a connection opened before it True; a bid nothing meets: none; looked at {'minutes': [1798211580, 1798211640], 'sides': 30, 'edge': 0.086, 'not': 1}; stop None
[2026-12-25T15:14:00Z] G-PROVE PASS
[2026-12-25T15:14:00Z] END prove; peak 57016320 bytes; refused 0; lookups 8, requests 49
2026-12-25T15:14:00.961Z B-DEPLOY since=1798211640
Created symlink /etc/systemd/system/multi-user.target.wants/te1-bot.service → /etc/systemd/system/te1-bot.service.
[2026-12-25T15:14:32Z] TE1 te1-bot.py unit start, python 3.12.3
[2026-12-25T15:14:32Z] UNIT start MainPID=3578214 NRestarts=0 ExecMainStatus=0 MemoryPeak=46112768 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Fri 2026-12-25 15:14:01 UTC
[2026-12-25T15:14:32Z] UNIT FILE /etc/systemd/system/te1-bot.service byte for byte the service's copy: True
[2026-12-25T15:14:32Z] END unit; peak 57044992 bytes; refused 0; lookups 0, requests 0
2026-12-25T15:14:32.115Z B-DEPLOY G-UNIT read: MainPID=3578214 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled its stop record: none; its memory.low: 67108864
2026-12-25T15:14:32.170Z B-DEPLOY GF1 after: MainPID=3430748 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
2026-12-25T15:14:32.172Z B-DEPLOY G-UNIT PASS: TE1 runs
2026-12-25T15:14:32.223Z B-DEPLOY needrestart before: gf1-bot.service=restarted te1-bot.service=restarted ssh.service=restarted 
2026-12-25T15:14:32.241Z B-DEPLOY needrestart after: gf1-bot.service=0 te1-bot.service=0 ssh.service=restarted 
2026-12-25T15:14:32.243Z B-DEPLOY G-NEEDRESTART PASS
2026-12-25T15:14:32.245Z B-DEPLOY END exit=0
```

B-DEPLOY ran once, from 15:12:24 to 15:14:32 UTC, in the Executor's own attempt; no block was handed to the Boss.

### 2.4 G-LIVE, whole (`logs/34-live.log`)

```
Fri Dec 25 03:34:00 PM UTC 2026
[2026-12-25T15:34:01Z] TE1 te1-bot.py live 1798211640, python 3.12.3
[2026-12-25T15:34:01Z] LIVE events since 2026-12-25T15:14:00Z: fill:1 minute:21 not:1 result:1 start:1 value:8
[2026-12-25T15:34:01Z] LIVE event {"bought": 0, "ceil": "50", "code_sha256": "b25f4b3a2fd602321295d7636770b97bb0ab065ce0d27b64b0e7c7540528860e", "k": "start", "orders": 2, "t": 1798211642.285}
[2026-12-25T15:34:01Z] LIVE event {"coid": "te1-bdf142e01a980497", "fill": "10", "http": 201, "k": "result", "ms": 274, "oid": "01a2adc5...", "price": "13/100", "s": 1.3, "side": "yes", "status": "filled", "t": 1798211761.304, "ticker": "KXTRUEV-26DEC25-T1038.85", "why": null}
[2026-12-25T15:34:01Z] LIVE event {"ask": "13/100", "coid": "te1-bdf142e01a980497", "cost": "13/10", "count": "10", "fee": "99/1250", "k": "fill", "side": "yes", "t": 1798211765.279, "ticker": "KXTRUEV-26DEC25-T1038.85"}
[2026-12-25T15:34:01Z] LIVE the minutes' books read 1.69 s after them at most; signals seen None s after their orders at most
[2026-12-25T15:34:01Z] L1 the unit active and running PASS
[2026-12-25T15:34:01Z] L2 no stop record PASS
[2026-12-25T15:34:01Z] L3 one start, this code's; no error, no stop: starts 1, errors 0 PASS
[2026-12-25T15:34:01Z] L4 at least 15 whole minutes decided within 10 s each: 21 of 21 PASS
[2026-12-25T15:34:01Z] L5 no hold: 0 PASS
[2026-12-25T15:34:01Z] L6 every order answered: 0 of 1 lost PASS
[2026-12-25T15:34:01Z] G-LIVE PASS: 6 of 6
[2026-12-25T15:34:01Z] END live; peak 57167872 bytes; refused 0; lookups 0, requests 0
live exit=0
[2026-12-25T15:34:02Z] TE1 te1-bot.py status, python 3.12.3
[2026-12-25T15:34:02Z] STATUS started 2026-12-25T15:12:38Z; ceiling 50; orders {'none/none': 1, 'prove/filled': 1, 'rule/filled': 1}; settled 0, money 0; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; hold None; stop None
[2026-12-25T15:34:02Z] END status; peak 57090048 bytes; refused 0; lookups 0, requests 0
[2026-12-25T15:34:03Z] HOST `/`: 24566575104 bytes, 7201079296 available
[2026-12-25T15:34:03Z] HOST memory: MemTotal=1002115072 MemAvailable=483258368 SwapTotal=2516578304 SwapFree=2107899904
[2026-12-25T15:34:03Z] HOST km1-bot.service: MainPID=0 NRestarts=0 MemoryPeak=[not set] ActiveState=inactive UnitFileState=disabled
[2026-12-25T15:34:03Z] HOST gf1-bot.service: MainPID=3430748 NRestarts=0 MemoryPeak=48750592 ActiveState=active UnitFileState=enabled
[2026-12-25T15:34:03Z] HOST k2-bot.service: MainPID=0 NRestarts=0 MemoryPeak=0 ActiveState=failed UnitFileState=disabled
[2026-12-25T15:34:03Z] HOST kalshi-attest.timer: ActiveState=inactive UnitFileState=disabled
[2026-12-25T15:34:03Z] HOST te1-bot.service: MainPID=3578214 NRestarts=0 MemoryPeak=46112768 ActiveState=active UnitFileState=enabled
[2026-12-25T15:34:03Z] HOST wx2-bot.service: MainPID=0 NRestarts=0 MemoryPeak=[not set] ActiveState=failed UnitFileState=enabled
[2026-12-25T15:34:03Z] STUDIO installed True: studio-* users 8; units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']; trees ['/srv/studio', '/etc/studio', '/var/lib/studio', '/usr/local/libexec/studio']; Docker True
[2026-12-25T15:34:03Z] STUDIO PASS (1) studio-app.slice's limits, each at or under item 233's: MemoryHigh=419430400 MemoryMax=471859200 MemorySwapMax=1610612736 CPUWeight=20 IOWeight=20
[2026-12-25T15:34:03Z] STUDIO PASS (1) Docker and containerd in it: containerd.service=studio-app.slice docker.service=studio-app.slice
[2026-12-25T15:34:03Z] STUDIO FAIL (2) Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio
[2026-12-25T15:34:03Z] STUDIO PASS (2) / keeps 6 GB: 7201079296 bytes available
[2026-12-25T15:34:03Z] STUDIO PASS (4) no studio-* user in docker: docker: 
[2026-12-25T15:34:03Z] STUDIO PASS (4) Docker's socket root:docker 0660: [432, 0, 'docker']
[2026-12-25T15:34:03Z] STUDIO PASS (4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount outside the studio's paths: 3 containers
[2026-12-25T15:34:03Z] STUDIO PASS (4) one container published, on 80 and 443 alone: studio-caddy-1:[80, 443]
[2026-12-25T15:34:03Z] STUDIO PASS (4) listening beyond loopback: 22, 80 and 443 alone: ports [22, 80, 443]
[2026-12-25T15:34:03Z] STUDIO PASS (5) studio-* users: system, nologin, no SSH key, no sudo: users 8; breaching []; sudoers naming them []
[2026-12-25T15:34:03Z] STUDIO PASS (6) no apt upgrade since 2026-11-28: 82 commands, upgrades []
[2026-12-25T15:34:03Z] STUDIO PASS (6) nothing pip-installed into the system Python: 0 entries []
[2026-12-25T15:34:03Z] STUDIO PASS (7) our drop-ins and K2's unit file byte for byte: 00-btc-5m-twap.conf equal zz-btc-5m-twap-limits.conf equal zz-btc-5m-twap-swap.conf equal k2-bot.service equal
[2026-12-25T15:34:03Z] STUDIO PASS (7) the swap and vm.swappiness: ['/swapfile', 2516582400, True] swappiness 10
[2026-12-25T15:34:03Z] STUDIO PASS (7) time synchronized, the automatic reboot unset: synchronized True, automatic reboot []
[2026-12-25T15:34:03Z] STUDIO read, not judged: boot 2026-11-28T13:23:40Z; uninstall []; the studio's units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-publisher.service', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']
[2026-12-25T15:34:03Z] G-STUDIO FAIL: 14 of 15 conditions hold - reported to the Boss, not a gate of this run (TZ-72 section 0.6)
[2026-12-25T15:34:03Z] STUDIO READ: a report, which the run goes on past; TZ-72's reader ended 4
[2026-12-25T15:34:03Z] PEAK 22282240 bytes; refused by the hook 0; exit 0
read exit=0
```

`21` minutes are counted from `since=1798211640`, 15:14:00 UTC; the prove's record names that minute as its own second look, so the first of the `21` is the prove's and the unit's own are `20`, 15:15 to 15:34. The one `not` in the span is of the same kind: the prove's record counts one purchase of the rule's met and not made. The unit's purchase was sent `1.3` s after the whole minute 15:16. B-STOP was not called for.

### 2.5 B-RECORDS, whole (`logs/35-records-selftest.log`'s result lines, `logs/35-records.log`)

```
Fri Dec 25 03:34:06 PM UTC 2026
[2026-12-25T15:34:07Z] SELFTEST PASS: 60 checks
selftest exit=0
[2026-12-25T15:34:08Z] SELFTEST PASS: 20 checks of the exporter
selftest-live exit=0
```

```
Fri Dec 25 03:34:17 PM UTC 2026
inactive
[2026-12-25T15:34:17Z] equal c1361681aebb9be4c9acf0ed20b8f6b6c40ee945da8b8fe2f1dfa6869bf2eb9c /root/live-records-svc/tz84-live-records.py
[2026-12-25T15:34:17Z] equal 2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673 /root/live-records-svc/tz27-pairbook-archive.py
[2026-12-25T15:34:17Z] equal 8dd6c141bb3b97b536542c83820ad291578896cf0dd151f4dc9c2cf0cf13e332 /etc/systemd/system/live-records.service
[2026-12-25T15:34:17Z] equal 8f22d7f4430d960515f6ba8f45d7cdc222f36f62643b832e8451229a331646db /etc/systemd/system/live-records.timer
[2026-12-25T15:34:17Z] G-INSTALL PASS: 4 of 4; beside them nothing
run exit=0
[2026-12-25T07:35:36Z] NOTHING DUE: every source is published to 2026-12-24
[2026-12-25T12:41:20Z] NOTHING DUE: every source is published to 2026-12-24
[2026-12-25T15:34:17Z] DUE to 2026-12-24: te1; 8079437824 bytes free, MemAvailable 202366976
[2026-12-25T15:34:20Z] PUBLISHED te1--2026-12-24.tar.gz 2268 bytes sha256 dc085fa011b627781716a37d0dd8458de8f6ac42a68cca0e4fea3597ef9ad384: 4 files, 110 lines
[2026-12-25T15:34:22Z] PUBLISHED ledger--2026-12-24.jsonl 31078 bytes sha256 7f8826131baef292bbec0d76eb3fcd05d30341c4bd5c8b8ccb9fa77657615d33
[2026-12-25T15:34:22Z] RUN END: 1 of 1 due
asset te1 te1--2026-12-24.tar.gz 2268 dc085fa011b627781716a37d0dd8458de8f6ac42a68cca0e4fea3597ef9ad384 ['te1/orders.jsonl', 'te1/prove-1.json', 'te1/service.log', 'te1/state.json'] ['2026-12-24'] [] None
G-RECORDS PASS
ActiveState=active
UnitFileState=enabled
```

TE1's first asset is in the Release `live-records-2026-12`: `te1--2026-12-24.tar.gz`, `2,268` bytes, four files — its orders so far sent, its prove's record, its service log and its state — with the journal of 2026-12-24 named missing, as there is none. Its first whole day follows by the timer at 00:41 UTC.

### 2.6 The directories beside the session, §3.3 (`logs/33-scratch.log`, `logs/33-reclaim-scratch.log`)

```
[2026-12-25T15:15:06Z] running 3366529 started 2026-12-25T07:28:00Z claude
[2026-12-25T15:15:06Z] running 3366539 started 2026-12-25T07:28:02Z claude
[2026-12-25T15:15:06Z] running 3366548 started 2026-12-25T07:28:03Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-25T15:15:06Z] running 3366574 started 2026-12-25T07:28:05Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-25T15:15:06Z] 093ab08f-dd52-5c7a-90f0-106082dc85cb born 2026-12-25T06:51:09Z: earlier
[2026-12-25T15:15:06Z] 165eb305-ec92-46c9-96be-80267d89aceb born 2026-12-25T06:48:43Z: earlier
[2026-12-25T15:15:06Z] 257b3acd-0e4f-4b60-a34a-b4dd92e70a4d born 2026-12-25T06:28:43Z: earlier
[2026-12-25T15:15:06Z] 3de73894-ae41-48c2-9827-6030095219f5 born 2026-12-25T06:51:09Z: earlier
[2026-12-25T15:15:06Z] 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7 born 2026-12-21T21:30:51Z: earlier
[2026-12-25T15:15:06Z] 7ffb54c6-b868-4d44-b175-03a4220fd507 born 2026-12-25T06:28:43Z: earlier
[2026-12-25T15:15:06Z] 82ce2cfe-ef6b-4607-b58f-46c5e471d556 born 2026-12-21T21:30:50Z: earlier
[2026-12-25T15:15:06Z] 918ac4e6-65df-4fcd-ad37-bde4653a8f3f born 2026-12-25T06:28:43Z: earlier
[2026-12-25T15:15:06Z] 955bd5c7-2a07-48e2-b0d9-4b35131d5d08 born 2026-12-25T07:28:05Z: live, process [3366529, 3366539, 3366548, 3366574]
[2026-12-25T15:15:06Z] a2b39010-f43f-473e-ba99-bd2c8c601a2e born 2026-12-25T06:28:43Z: earlier
[2026-12-25T15:15:06Z] b956fe43-d637-5a7e-8f5a-f707aebe602a born 2026-12-25T06:48:43Z: earlier
[2026-12-25T15:15:06Z] bbead565-12ff-4919-8ad8-c51873dea60c born 2026-12-25T06:28:43Z: earlier
[2026-12-25T15:15:06Z] d40ab041-4414-44a6-bd8c-58f0908108a6 born 2026-12-25T06:26:46Z: earlier
[2026-12-25T15:15:06Z] daaf7947-ff3b-4b5f-b42c-cc98e9192a97 born 2026-12-25T06:28:43Z: earlier
[2026-12-25T15:15:06Z] f65c2469-2163-4e27-8788-e48fa68598cb born 2026-12-25T06:28:43Z: earlier
[2026-12-25T15:15:06Z] PEAK 28573696 bytes; refused by the hook 0; exit 0
exit=0
```

```
Fri Dec 25 03:15:22 PM UTC 2026
earlier: 14
[2026-12-25T15:15:22Z] reclaim: 6077 report tokens; forensic store holds 4232 files; the Release none: this run publishes no Release proved 0 assets
[2026-12-25T15:15:22Z] RECLAIM PASS: 35 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release none: this run publishes no Release that holds them; forensic store 4232 -> 4232 files
[2026-12-25T15:15:22Z] PEAK 29503488 bytes; refused by the hook 0; exit 0
093ab08f-dd52-5c7a-90f0-106082dc85cb exit=1
165eb305-ec92-46c9-96be-80267d89aceb exit=1
257b3acd-0e4f-4b60-a34a-b4dd92e70a4d exit=1
3de73894-ae41-48c2-9827-6030095219f5 exit=1
5f05e2cb-1416-5537-bd66-5e08e0bfe2e7 exit=1
7ffb54c6-b868-4d44-b175-03a4220fd507 exit=1
82ce2cfe-ef6b-4607-b58f-46c5e471d556 exit=1
918ac4e6-65df-4fcd-ad37-bde4653a8f3f exit=1
a2b39010-f43f-473e-ba99-bd2c8c601a2e exit=1
b956fe43-d637-5a7e-8f5a-f707aebe602a exit=1
bbead565-12ff-4919-8ad8-c51873dea60c exit=1
d40ab041-4414-44a6-bd8c-58f0908108a6 exit=1
daaf7947-ff3b-4b5f-b42c-cc98e9192a97 exit=1
f65c2469-2163-4e27-8788-e48fa68598cb exit=1
```

### 2.7 The closing reads, §3.6 (`logs/36-host.log`, `logs/36-refs.log`, `logs/36-print.log`)

```
Fri Dec 25 03:34:38 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     206820 kB
SwapTotal:       3174396 kB
SwapFree:        2642416 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8079368192
/var/lib/btc-recorder/btc-updown-5m/1795559700/manifest.json
10
3.12.3
MainPID=3356091
NRestarts=0
Id=adv3-bot.service
ActiveState=active

MainPID=3356297
NRestarts=0
Id=liq-guard.service
ActiveState=active

MainPID=3356444
NRestarts=0
Id=wx1-paper.service
ActiveState=active

Id=live-records.timer
ActiveState=active
4232
1
/root/btc-5m-twap       ec200f6 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz89-work/wt      3707cb1 [tz-89-te1-unit]
```

```
3707cb126bbbdf918a40ae791af096093373a906	refs/heads/tz-89-te1-unit
```

```
G-PRINT IPv4 grep exit=1
G-PRINT secret grep exit=1
G-PRINT UUID grep exit=1
```

G-PRINT's three `grep`s listed no file. `git worktree list` here still names this run's own worktree, removed in §7.

## 3. Publication

| what | value |
|---|---|
| branch | `tz-89-te1-unit` at `3707cb126bbbdf918a40ae791af096093373a906`, on `origin`, four files |
| pull request | #88, `https://github.com/seahomebatumi-ai/btc-5m-twap/pull/88`, open, not merged |
| Release of this TZ | none: this TZ publishes none of its own |
| by `live-records.service`, in `live-records-2026-12` | `te1--2026-12-24.tar.gz`, local SHA-256 `dc085fa011b627781716a37d0dd8458de8f6ac42a68cca0e4fea3597ef9ad384`, downloaded without a credential `dc085fa011b627781716a37d0dd8458de8f6ac42a68cca0e4fea3597ef9ad384`: equal; and `ledger--2026-12-24.jsonl`, `7f8826131baef292bbec0d76eb3fcd05d30341c4bd5c8b8ccb9fa77657615d33`, proved by the service |

`logs/31-branch.log`:

```
Preparing worktree (new branch 'tz-89-te1-unit')
branch 'tz-89-te1-unit' set up to track 'origin/main'.
HEAD is now at ec200f6 Add files via upload
patch exit=0
b25f4b3a2fd602321295d7636770b97bb0ab065ce0d27b64b0e7c7540528860e  engine/te1-bot.py
dbd2dc39854efdfb2d20709c673d51f6b42d0b793ce926d504f1fb98027c5897  deploy/systemd/te1-bot.service
022cfea2c424c0de7163556bedfddb638399f7de82653fd8319ede058bd888c0  research/tz89-te1-unit.py
c1361681aebb9be4c9acf0ed20b8f6b6c40ee945da8b8fe2f1dfa6869bf2eb9c  research/tz84-live-records.py
[tz-89-te1-unit 3707cb1] TZ-89: TE1's unit - Kalshi's market of Truflation's EV index by the metals' public prices, from subaccount 1 in KM1's place - engine/te1-bot.py, deploy/systemd/te1-bot.service; its record among the public ones, research/tz84-live-records.py; the run's instrument, research/tz89-te1-unit.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 4 files changed, 2097 insertions(+), 12 deletions(-)
 create mode 100644 deploy/systemd/te1-bot.service
 create mode 100644 engine/te1-bot.py
 create mode 100644 research/tz89-te1-unit.py
33	0	deploy/systemd/te1-bot.service
1985	0	engine/te1-bot.py
17	12	research/tz84-live-records.py
62	0	research/tz89-te1-unit.py
remote: 
remote: Create a pull request for 'tz-89-te1-unit' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-89-te1-unit        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-89-te1-unit -> tz-89-te1-unit
branch 'tz-89-te1-unit' set up to track 'origin/tz-89-te1-unit'.
push exit=0
3707cb126bbbdf918a40ae791af096093373a906	refs/heads/tz-89-te1-unit
```

`logs/31-pr.log`:

```
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/88
pr exit=0
```

**§4.2 separation self-check**, run before the report's commit:

```
$ git rev-list origin/main | grep -c 3707cb126bbbdf918a40ae791af096093373a906
0
$ git diff --name-only origin/main origin/tz-89-te1-unit
deploy/systemd/te1-bot.service
engine/te1-bot.py
research/tz84-live-records.py
research/tz89-te1-unit.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
exit=1
```

## 4. Gate

| gate | PASS | read | result |
|---|---|---|---|
| §0 | `ready=1`; the stage's sixteen lines; the self-tests; `FINGERPRINT PASS`; H1 to H4, the disk and the memory; `NUMBER PASS - 2 of 2`, no ref; §0.6's access, copy and `KH PASS: 5 of 5`; G-LOGINS; `G-READY PASS: 9 of 9` | `ready=1`; `16` lines; `4 checks` and `67 of 67` here, `4 checks` and `105 checks` there; `FINGERPRINT PASS`; six of six on the first read; `NUMBER PASS - 2 of 2`, no ref; every exit and hash as §0.6 names it, `KH PASS: 5 of 5`; `L1` to `L5` PASS, last line `0`; `G-READY PASS: 9 of 9` | **PASS** |
| **B-DEPLOY** | `G-READY PASS: 9 of 9`, twice; KM1 ended; `G-PROVE PASS`, each of its six gates; `G-UNIT PASS`; `END exit=0` | each of them | **PASS** |
| **G-LIVE** | `6 of 6` | `G-LIVE PASS: 6 of 6`, `live exit=0` | **PASS** |
| **G-NEEDRESTART** | `PASS` | `G-NEEDRESTART PASS`: `gf1-bot.service=0 te1-bot.service=0`, both `restarted` before it | **PASS** |
| **G-RECORDS** | `PASS` | `run exit=0`, `G-RECORDS PASS` | **PASS** |
| **G-PRINT** | three `exit=1` | three `exit=1` | **PASS** |

The gates are PASS or FAIL lines and have no deciding number. **§1.7's row the run took:** `B-DEPLOY END exit=0` — TE1 runs, KM1 has ended; G-LIVE twenty minutes after its start. **The verdict this TZ exists for:** TE1 runs by the bytes of Appendix A in KM1's place. This run judges none of its trades.

## 5. Validation

### V1 — §0.0, §0.1's script
`ready=1`; `16` of `16` files at their lines, bytes and SHA-256. The hashes are **asserted** by the script; the lines and bytes were compared from the log.
### V2 — the self-tests
`SELFTEST PASS: 4 checks` on each host, `67 of 67 checks` here; TE1's `SELFTEST PASS: 105 checks` on the Kalshi host, its peak `63492096` bytes. **Asserted.**
### V3 — `I0 fingerprint`
`FINGERPRINT PASS: revision 2026-12-25-b; anchors 6 of 6, 4 re-derived; rows 122: frozen 119 of 119 equal, tracked 2, reported 1`. **Asserted.**
### V4 — §0.3, §0.5
Six of six host conditions; `NUMBER PASS - 2 of 2`; `refs exit=0`, no ref. The number is **asserted** by the instrument; the host conditions are read off the log.
### V5 — §0.6
The access, `13` of `13` hashes, `KH PASS: 5 of 5`, G-LOGINS `5 of 5`, `studio exit=0`, `G-READY PASS: 9 of 9`. TE1's and K2's modes **assert** or exit on theirs; the shell's lines are read.
### V6 — §3.1
`patch exit=0`; four of four hashes as §0.1's; `--numstat` `33 0`, `1985 0`, `17 12` and `62 0`; `push exit=0`; `ls-remote` equals the worktree's `HEAD`; PR #88 opened. Read off the logs.
### V7 — B-DEPLOY
`G-READY PASS`; KM1 `inactive` and `disabled`; `G-PROVE PASS`; `G-UNIT PASS`; `G-NEEDRESTART PASS`; `END exit=0`. Read; each step but the last gated by Appendix D's `fail`.
### V8 — `live`
`G-LIVE PASS: 6 of 6`. Read.
### V9 — §3.3, §3.5, §3.6
`14` of `14` earlier directories removed, `exit=1` each; `60` and `20` checks, `G-INSTALL PASS: 4 of 4`, `G-RECORDS PASS`; G-PRINT three `exit=1`. The self-tests and the reclaim are **asserted**; the rest is read off the exits.
### V10 — every mode of the instrument's
Recorded, not asserted: `refused by the hook 0` in every one, the largest `PEAK` `39092224` bytes, under `65,679,360`.
### V11 — §9
`RECLAIM PASS`, `tz89-work exit=1` on both hosts, the worktree list: §7.

## 6. What could not be implemented as written

Nothing blocked the run, and no step was refused. Departures and observations:

1. **The model's identifier is not written here.** The TZ asks the report to say which of its two models ran; the session's standing instruction keeps model identifiers out of anything pushed to a repository. The header says it was the first of the two, and the chat names it.
2. **The commit and the pull request carry Claude Code's attribution line.** §3.1's `git commit` was run with a second `-m`, `Co-Authored-By: Claude Code <noreply@anthropic.com>`; the pull request was opened by `gh pr create --fill` as written, and its description then set through `gh api` to two sentences and an attribution line. The files, the subject and the title are the TZ's.
3. **The report cannot set the forecast against the last published value,** as TZ §8 asks: `ready` and `prove` print the forecast and the count of values, `8`, and `live` counts the journal's `value` lines without printing them. The unit's own record holds both, and §2 item 8 bars the Executor from printing it.
4. **G-STUDIO reads `14 of 15`**, at §0.6 and after G-LIVE, and gates nothing. Condition (2) fails — `Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio` — for the Boss to give the studio's architect.
5. **GF1's `MainPID` before the run, `3430748`, is not the `3212784` map §3 records from 2026-12-24,** and KM1's was `3430745`, three below it, each with `NRestarts=0`: both were started again between, close together. When and why was not read. G-NEEDRESTART read both units as `restarted` until this run's drop-in. GF1's process was the same before and after this run.
6. **The prove found one market to buy from, `books [1, 1]`**: of the event's fifteen, one stood quoted within `0.05` to `0.95` in the listing. It filled at the first try, with `146` contracts at the ask.
7. **`find … -print -quit` of §0.3 and §3.6 printed two different manifests,** `1794396600` and `1795559700`, one path each time as H1 asks. The cause was not looked for: §2 item 3 allows no other read of that store.
8. **Reads and requests beside the TZ's:** before §3.3's removal the Executor listed names and sizes in the fourteen earlier directories, checked that no process held a file open in them, and copied two scripts of the last report's to this session's scratchpad as the pattern of this one; `gh api` read and changed the pull request; and the service's asset was downloaded once more without a credential, as the contract's §5.1 asks of an upload (§3).
9. **How the blocks were run:** each was cut from the TZ's text by a short script into a file of the scratchpad and run from there, unchanged but for item 2. G-PRINT's output went to the scratchpad first and was then copied to `logs/36-print.log`. `logs/33-scratch.log`, `logs/01-selftest.log`, `logs/02-fingerprint.log` and `logs/05-number.log` hold an added `exit=` line.

## 7. Reclaim (TZ §9)

**The Kalshi host** (`logs/9-kalshi.log`):

```
kalshi tz89-work exit=1
```

**B-RECLAIM**, whole and unfiltered; the Executor ran it:

```
[2026-12-25T15:35:40Z] reclaim: 6114 report tokens; forensic store holds 4232 files; the Release none: this run publishes no Release proved 0 assets
[2026-12-25T15:35:40Z] reclaim: /root/tz89-work/wt skipped: no file but its HEAD's, and HEAD 3707cb126bbbdf918a40ae791af096093373a906 is its upstream's
[2026-12-25T15:35:40Z] R copied 35c5f5f546142f24a78efa16195da9613022b50ea082ee5db9d5b66504369e6f /root/btc-forensics/tz89-work--logs--00-ready.log
[2026-12-25T15:35:40Z] R copied 3842bd477921e2ed69cdf2ee1279c7c4ae8113b5fde7e92c8475af3226903d1d /root/btc-forensics/tz89-work--logs--01-selftest.log
[2026-12-25T15:35:40Z] R copied ed5b0cd1d792ad664689a43c7b7ab21cebcf1b6041067fdd35bacecac0c8de14 /root/btc-forensics/tz89-work--logs--01-stage.log
[2026-12-25T15:35:40Z] R copied 6488a2313f9fff45d0e8ff0c5ba7ba17075abf5121db5d1d8c7ff3fa52d3ee95 /root/btc-forensics/tz89-work--logs--02-fingerprint.log
[2026-12-25T15:35:40Z] R copied 7d9531c06703f9144665ed6186b8dd53088e696231a739825cff41a167545393 /root/btc-forensics/tz89-work--logs--03-host-gate.log
[2026-12-25T15:35:40Z] R copied 47c5de846b4145b4a1c51de8c1b1509f6101971c4d4a1a4b94e451cae74f2b7b /root/btc-forensics/tz89-work--logs--05-number.log
[2026-12-25T15:35:40Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz89-work--logs--05-refs.log
[2026-12-25T15:35:40Z] R copied 4d250ab0672c5a066518c0a8b7d400b48dfcc7350645d8139eaf347e27957364 /root/btc-forensics/tz89-work--logs--06-access.log
[2026-12-25T15:35:40Z] R copied 5d6dfa3116cc6a4f6deee5662d862b458df6645c24fe2b3310e40140b76c55e3 /root/btc-forensics/tz89-work--logs--06-logins.log
[2026-12-25T15:35:40Z] R copied fdc9c47edc86a507976bb775263277584fa58ad2d6e60b6e0bfe014b114d034f /root/btc-forensics/tz89-work--logs--06-ready.log
[2026-12-25T15:35:40Z] R copied 4154b0260a2de7e841a6eaa58ff0bb552b4bcf22f7978587df6584147514a711 /root/btc-forensics/tz89-work--logs--06-studio.log
[2026-12-25T15:35:40Z] R copied 9ae61865941ab1105a83c7a3bee23704c2451131ee74631fa6175fad8528c9e5 /root/btc-forensics/tz89-work--logs--06-te1-selftest.log
[2026-12-25T15:35:40Z] R copied fb477d1a77f2a3f4461d7056cf260bfb5ef5e4be84cc107e668dda4f605c0257 /root/btc-forensics/tz89-work--logs--31-branch.log
[2026-12-25T15:35:40Z] R copied c4a9c58b8ab02238dce191edf2aeb38d0c95ad5697538a459926ee382eff6feb /root/btc-forensics/tz89-work--logs--31-pr.log
[2026-12-25T15:35:40Z] R copied e9cba5ced172e164e09900c7c0d5b786016e967504d265a9e0b9d8b1572e1b39 /root/btc-forensics/tz89-work--logs--32-deploy.log
[2026-12-25T15:35:40Z] R copied b2a135e8620577cf62ee2665a7712dc9e8b1cb7b0dfa09b2344420a5da415650 /root/btc-forensics/tz89-work--logs--32-start.log
[2026-12-25T15:35:40Z] R copied 673329a91a8a8a7f6d2eaf8acd41e134e4fc9322cc733b3b4c4c222909f57d1b /root/btc-forensics/tz89-work--logs--33-reclaim-scratch.log
[2026-12-25T15:35:40Z] R copied a02023c5b1b7828d6730a5231ea4000b0822bf9fac12087fe0f1bd7bdbd94b9d /root/btc-forensics/tz89-work--logs--33-scratch.log
[2026-12-25T15:35:40Z] R copied 264d25cd3bb90fc3fffa3e523f417781947ceb5879da2867b3f5430e4b8c2d93 /root/btc-forensics/tz89-work--logs--34-live.log
[2026-12-25T15:35:40Z] R copied fba55ef594a882c1c1a7330573037a8c5fe5e45a244c3100e1b6ee03533efd94 /root/btc-forensics/tz89-work--logs--35-records-selftest.log
[2026-12-25T15:35:40Z] R copied 78a04a40e210e0d0d0a1c265343f7076e282427914278b4484e6f1ba4c4b5ec4 /root/btc-forensics/tz89-work--logs--35-records.log
[2026-12-25T15:35:40Z] R copied 983a2e2c249ccb6a4ccedec5ca6d397f2a8c634fab475991382bd29f0f9f960a /root/btc-forensics/tz89-work--logs--36-host.log
[2026-12-25T15:35:40Z] R copied 0d75220915a034509566b47c3e9e571db59a2e81d44d35d63dd2d69f1608561b /root/btc-forensics/tz89-work--logs--36-print.log
[2026-12-25T15:35:40Z] R copied eef153924a9ce08bf83942ea25dbebee120e87e0d1db8f1839bfedd1aa627856 /root/btc-forensics/tz89-work--logs--36-refs.log
[2026-12-25T15:35:40Z] R copied 4634d80bd2d3266579d7ee423762bf1ee54293436f7fbec60aab969dd9773d88 /root/btc-forensics/tz89-work--logs--9-kalshi.log
[2026-12-25T15:35:40Z] R copied 0df4e8fefd22c6c06bb79893747ef05c1d3d25b606b717a6a0be8b275f27380b /root/btc-forensics/tz89-work--stage--b-deploy.sh
[2026-12-25T15:35:40Z] R copied 245327980fe2797872b63ccf4becdad48cc18069bae0d25832ddf790c543934b /root/btc-forensics/tz89-work--stage--records.patch
[2026-12-25T15:35:40Z] R copied dbd2dc39854efdfb2d20709c673d51f6b42d0b793ce926d504f1fb98027c5897 /root/btc-forensics/tz89-work--stage--deploy--systemd--te1-bot.service
[2026-12-25T15:35:40Z] R copied 8a73546f8262e65a80e68689920579d03c131a78ecd94dd49191e108b5a9b5bf /root/btc-forensics/tz89-work--stage--engine--gf1-bot.py
[2026-12-25T15:35:40Z] R copied bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 /root/btc-forensics/tz89-work--stage--engine--k2-bot.py
[2026-12-25T15:35:40Z] R copied 184eb36eddabd61c0a1082d6c59bc4828f16c63c387392c11efaf0825517fcf2 /root/btc-forensics/tz89-work--stage--engine--km1-bot.py
[2026-12-25T15:35:40Z] R copied b25f4b3a2fd602321295d7636770b97bb0ab065ce0d27b64b0e7c7540528860e /root/btc-forensics/tz89-work--stage--engine--te1-bot.py
[2026-12-25T15:35:40Z] R copied dbd2dc39854efdfb2d20709c673d51f6b42d0b793ce926d504f1fb98027c5897 /root/btc-forensics/tz89-work--stage--engine--te1-bot.service
[2026-12-25T15:35:40Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz89-work--stage--engine--tz56-k0-favourite.py
[2026-12-25T15:35:40Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz89-work--stage--engine--tz58-kalshi-host.py
[2026-12-25T15:35:40Z] R copied f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c /root/btc-forensics/tz89-work--stage--engine--tz78-gf0-gas-follow.py
[2026-12-25T15:35:40Z] R copied a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0 /root/btc-forensics/tz89-work--stage--engine--tz88-te0-truev.py
[2026-12-25T15:35:40Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz89-work--stage--research--tz56-k0-favourite.py
[2026-12-25T15:35:40Z] R copied 3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34 /root/btc-forensics/tz89-work--stage--research--tz72-km1-v3.py
[2026-12-25T15:35:40Z] R copied 83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9 /root/btc-forensics/tz89-work--stage--research--tz79-gf1-unit.py
[2026-12-25T15:35:40Z] R copied 022cfea2c424c0de7163556bedfddb638399f7de82653fd8319ede058bd888c0 /root/btc-forensics/tz89-work--stage--research--tz89-te1-unit.py
[2026-12-25T15:35:40Z] RECLAIM PASS: 42 files considered, 41 named by a report, 0 kept by name, 41 copied, 0 already held, 0 left to the Release none: this run publishes no Release that holds them; forensic store 4232 -> 4273 files
[2026-12-25T15:35:40Z] PEAK 29487104 bytes; refused by the hook 0; exit 0
reclaim exit=0
```

**B-RECLAIM-OWN**, whole; the Executor ran it:

```
tz89-work exit=1
/root/btc-5m-twap       ec200f6 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```
