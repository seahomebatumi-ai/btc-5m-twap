# TZ-88 report — TE0's gate: buying what the metals' public prices say is too cheap in Kalshi's daily market of Truflation's electric-vehicle index, held to settlement — **EARN**

**Canonical filename:** `TZ-88-te0-truev-past-report.md`, from the TZ's `TZ-88-te0-truev-past.md`. **Executed** 2026-12-25 on the capture host, B-RUN from 06:28:19 to 06:39:00 UTC. **Model:** the one the TZ's header names first, read from the session's own record of the model last served; its identifier is given in the chat (§6 item 1).

**For the Boss:**

1. **The reading is EARN, and the units since October mean more than one cent: the live unit's TZ comes next** (TZ §1.6, first row). Nothing is started, stopped or moved by this run; KM1 runs as it did until the Architect's next TZ.
2. **The rule earned on dates no one had read.** Over 70 past dates it made 513 purchases, 392 won, +93.62 USD at one contract each: +18.25 cents a contract over all purchases, +16.22 cents by days, 47 of 52 days above zero. Since 2026-10-01: 96 purchases, 62 won, +11.95 USD, +12.44 cents a contract, +11.45 cents by days, 12 of 16 days above zero. No real money was used, and how many contracts stand at those prices was not measured (TZ §1.7).
3. **Your next action:** forward this report to the Architect. Pull request #87 is merged only after the Architect's verdict.

Every figure is quoted from a line the instrument printed. Every log of `/root/tz88-work/logs/` is kept in `/root/btc-forensics/` as `tz88-work--logs--<name>` (§3, reclaim).

## 0. Fingerprint

**Map revision read:** `2026-12-25-a`. **Anchors read from map §0:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3`: each the TZ header's. `I0 fingerprint` re-derived `A2`, `A4`, `A5` and `A6` (`logs/02-fingerprint.log`):

```
[2026-12-25T06:27:45Z] SYSTEM-MAP.md 1419 lines sha256 bdcc593a69caa6c3bef27b0837972ac3e8f0eddef9e7d5c649b10522e0a14ad9, revision ['2026-12-25-a']; the least this TZ asks 2026-12-25-a
[2026-12-25T06:27:45Z] FINGERPRINT PASS: revision 2026-12-25-a; anchors 6 of 6, 4 re-derived; 121 rows, frozen 118 of 118 equal
[2026-12-25T06:27:45Z] PEAK 38555648 bytes; refused by the hooks 0; exit 0
```

**Every row of map §0's table**, as that log printed it from the primary checkout at `main` `d188b6c`: 121 rows, 118 `frozen` and every one equal, 2 `tracked`, 1 `reported`.

| path | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,419 | 695,831 | `bdcc593a69caa6c3bef27b0837972ac3e8f0eddef9e7d5c649b10522e0a14ad9` | reported |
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

### The gates before the work

**§0.0**, `logs/00-ready.log`; `mkdir` printed `exit=0`:

```
ready=1 ; map ['2026-12-25-a']; pull request 86 merged True; 8165167104 bytes free on /var/lib, 5661691000 needed; MemAvailable 232873984, 157499106 needed; 2026-12-25T06:27:31Z
```

**§0.1**, `logs/01-stage.log`:

```
/root/tz88-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz88-work/stage/research/tz78-gf0-gas-follow.py 1394 80003 f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c
/root/tz88-work/stage/research/tz88-te0-truev.py 1259 75446 a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0
```

The self-test, `logs/01-selftest.log`, its result lines:

```
[2026-12-25T06:27:32Z] SELFTEST PASS: 67 of 67 checks
[2026-12-25T06:27:33Z] SELFTEST PASS: 45 of 45 checks
[2026-12-25T06:27:45Z] SELFTEST PASS: 32 checks of TZ-88's own
[2026-12-25T06:27:45Z] PEAK 45494272 bytes; refused by the hooks 0; exit 0
```

**§0.3**, `logs/03-host-gate.log`, whole:

```
Fri Dec 25 06:27:49 AM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     223448 kB
SwapTotal:       3174396 kB
SwapFree:        2543044 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8164438016
/var/lib/btc-recorder/btc-updown-5m/1795559700/manifest.json
10
3.12.3
4202
1
/root/btc-5m-twap       d188b6c [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/d40ab041-4414-44a6-bd8c-58f0908108a6/scratchpad
total 56
drwx------ 12 root root  4096 Dec 25 06:26 .
drwx------ 57 root root 12288 Dec 23 06:26 ..
drwx------  3 root root  4096 Dec 24 20:04 257b3acd-0e4f-4b60-a34a-b4dd92e70a4d
drwx------  5 root root  4096 Dec 22 21:44 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7
drwx------  3 root root  4096 Dec 24 20:04 7ffb54c6-b868-4d44-b175-03a4220fd507
drwx------  3 root root  4096 Dec 21 21:30 82ce2cfe-ef6b-4607-b58f-46c5e471d556
drwx------  3 root root  4096 Dec 24 20:04 918ac4e6-65df-4fcd-ad37-bde4653a8f3f
drwx------  3 root root  4096 Dec 24 20:04 a2b39010-f43f-473e-ba99-bd2c8c601a2e
drwx------  3 root root  4096 Dec 24 20:04 bbead565-12ff-4919-8ad8-c51873dea60c
drwx------  4 root root  4096 Dec 25 06:26 d40ab041-4414-44a6-bd8c-58f0908108a6
drwx------  3 root root  4096 Dec 24 20:04 daaf7947-ff3b-4b5f-b42c-cc98e9192a97
drwx------  4 root root  4096 Dec 24 20:02 f65c2469-2163-4e27-8788-e48fa68598cb
```

H1: one path. H2: `/dev/vda2`, `31612203008`, and `10`. H3: `3.12.3`. H4: `1`. The disk: `8164438016` bytes, at least `5,661,691,000`. The memory: `223448` kB, which is `228,810,752` bytes, at least `157,499,106`, on the first read. All six PASS.

**§0.5**, `logs/05-number.log` and `logs/05-refs.log`:

```
[2026-12-25T06:27:45Z] origin/main d188b6cc08de18f9bbe73f36b83d28a07657a8c5: 204 paths under CryptoTZ/ and CryptoReports/; of the number TZ-88-: ['CryptoTZ/TZ-88-te0-truev-past.md'] and []
[2026-12-25T06:27:45Z] NUMBER PASS - 2 of 2
[2026-12-25T06:27:45Z] PEAK 35926016 bytes; refused by the hooks 0; exit 0
exit 0
refs exit=0
```

No `tz-88` ref existed.

## 1. Input

**Read:** the TZ at `main` `d188b6c`; the map's sections, rows and items the TZ's header names; and, anonymously, from `api.elections.kalshi.com` and `data.binance.vision`, the replies below, each requested in this run and kept before use. **Nothing was re-collected** from an earlier run but the rehearsal's two dates, read already, as the TZ asks. The set: 70 dates, 1,050 markets, 900 of them the archive's; 141 values a forecast may start from; 426 files of the metals' minutes.

| file under `/root/tz88-work/` | bytes | SHA-256 |
|---|---|---|
| `run/raw-frame-kalshi.jsonl.gz` | 201,917 | `9800a17591df5dc77a9ce51e4b629c38a63f2309e80babd8c153f51de67781db` |
| `run/raw-census-kalshi.jsonl.gz` | 22,467,550 | `0a571a7b1ade0212d1403ef9d9e5872e32e489c3a8b67a0a89e89719f66bfb0c` |
| `run/frame-kalshi.jsonl` | 187,059 | `474b9b942150c3ef1edc0fc8b77f379bb961530f6c5d0200a3cdde48d7a1f300` |
| `run/census-kalshi.jsonl` | 313,688 | `66b8f9414023a1d7bf053011542fcbb157d83996b6d4894b78b0e64c2b7d0def` |
| `run/score.json` | 81,078 | `4055aeac3ac9639307c93e2b169b6b53d9bad1295c4c7701d31d0dbc354a47f1` |
| `rehearsal/raw-frame-kalshi.jsonl.gz` | 11,867 | `41949d6d22f6b61d8bec8aa3f04451f3b7e160440bbb5c0cea0d6ae6aa084f3e` |
| `rehearsal/raw-census-kalshi.jsonl.gz` | 1,201,333 | `17e37356fbe17cd6e066ba0d74a8cd562ce57c5aa769ecbfdb9f98c6c934ef0c` |
| `rehearsal/frame-kalshi.jsonl` | 5,670 | `26350de04c8971fbdababfc7d204a7747bdfacbfa34a7d9dabafa1b7289d1af7` |
| `rehearsal/census-kalshi.jsonl` | 7,935 | `8146b23b733887158c7d5d7c8ad80e39c3986c788f63a8cfa9a9d5ea33dd4f72` |
| `state.json` | 646 | `f9fb5a2ec8f25240f338e7ac3c1d1c5376f4e11f69574d26a75fa2bb6136112c` |
| `read-ledger.jsonl` | 1,709 | `443168599dcaf67779ae305e28bb7d1e6b66069ba0a3f46d3775f43e0f28e2bc` |
| `release-set.json` | 1,227 | `3a845adf2b785b79b689e46c71b219b1001bfaff29bcdf09af934a448943d9ab` |
| `release-notes.md` | 498 | `9a44f2150ab36360b6e2cc9fc73dbbeda8747b188ff34d5a856d0159c53bf7e2` |
| `verify.json` | 2,289 | `27dd753fc62fd81516a44c30c85ee1bea20456c59fb0def6b48e9331b3e2697e` |

`run/frame-kalshi.jsonl` holds 1,191 lines, 1,050 markets and 141 values; `run/census-kalshi.jsonl` 1,050, one a market. The logs, each kept in the forensic store:

| log | bytes | SHA-256 |
|---|---|---|
| `logs/00-ready.log` | 178 | `13cbe18e6c891b1c32d8bd388288dd55b0449e4fbe240800e762ae71f6c3ad24` |
| `logs/01-selftest.log` | 21,369 | `423cfd74bf14342d4d694e4c9de0d98d95f250432ddef6f8d9d5dbcfbfbf05d1` |
| `logs/01-stage.log` | 384 | `de80727e41ef8935209f03f62d8c28df811604e091132e9f1fcec09b50e5c3b5` |
| `logs/02-fingerprint.log` | 21,918 | `541d93291a96659eec048c873ab8b2c7993037d952e90903e4e52565045723f0` |
| `logs/03-host-gate.log` | 1,387 | `baa547b30b05f21ccf8cf1a0bbaa73b8ed52bff1e931f2295577c1ea10bb2c80` |
| `logs/05-number.log` | 315 | `579b7d4e003cf02402110bc9dca5e085ed0d6bd74872768471478e9c146e4a1b` |
| `logs/05-refs.log` | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/31-branch.log` | 1,758 | `fde65685b58290e49079d6cd147f5c241e866e1cd1fbe978db2d0066f553cc8e` |
| `logs/31-pr.log` | 66 | `6ff8e38bbef5a7ac7adb8d36b46b5dcbbda3bcff6566dcb45afb8fec2dd5dab3` |
| `logs/32-reclaim-scratch.log` | 766 | `ef387404cbbdd148143efcf5723b8fb0df86da61774883a590766587ad39080b` |
| `logs/32-scratch.log` | 1,428 | `ce5ca6248fb25734af83b1965fd64b9fa94d44ec5653700f999dc78ddaa5cf0a` |
| `logs/33-run.log` | 40,168 | `de57255518caf516a0e5820afad02169e3d0dcce57a3e8f1571ea558d64f2d14` |
| `logs/34-upload.log` | 124 | `4436d60cd5c391f29f45e91fe1e4159ceb5db4d4cb509168345faaaa54741db3` |
| `logs/34-verify.log` | 1,999 | `eb086cebc222d3f73b61036259c9903d00213025c53d18e2a6f4d3b762a33c10` |
| `logs/35-host.log` | 462 | `35c4063da336dec5474b1c44941e466d6d247ad4fe128752a529b3fd9d20094c` |
| `logs/35-refs.log` | 141 | `1faa761fcfdbcab9911f67363318b8254bfc44be93977df4fff31b7105ae877a` |

## 2. Measurements

All from `logs/33-run.log`.

### 2.1 The rehearsal

```
== rehearse 2026-12-25T06:28:19Z
[2026-12-25T06:28:19Z] read ledger: {"at": "2026-12-25T06:28:19Z", "at_ns": 1798180099609114683, "file_sha256": "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0", "head": "6fbddfc153cd9606520d50c350d4affceb8a141b", "mode": "rehearse"}
[2026-12-25T06:28:19Z] MemAvailable 252248064 bytes, floor 157499106; free 8129400832 bytes, gate 5661691000
[2026-12-25T06:28:21Z] wrote /root/tz88-work/rehearsal/frame-kalshi.jsonl 5670 bytes sha256 26350de04c8971fbdababfc7d204a7747bdfacbfa34a7d9dabafa1b7289d1af7
[2026-12-25T06:28:21Z] rehearsal frame: 30 markets; left out {}; 9 requests, 0 replayed
[2026-12-25T06:28:37Z] census: 24 files of the metals' minutes, 8 days
[2026-12-25T06:28:46Z] wrote /root/tz88-work/rehearsal/census-kalshi.jsonl 7935 bytes sha256 8146b23b733887158c7d5d7c8ad80e39c3986c788f63a8cfa9a9d5ea33dd4f72
[2026-12-25T06:28:46Z] rehearsal census: 30 markets, 7275 candles, 9 purchases; 54 requests, 0 replayed; retries {}
[2026-12-25T06:28:46Z] G-REHEARSAL KXTRUEV-26SEP16 markets   15, the Architect's 15: equal
[2026-12-25T06:28:46Z] G-REHEARSAL KXTRUEV-26SEP16 candles   6568, the Architect's 6568: equal
[2026-12-25T06:28:46Z] G-REHEARSAL KXTRUEV-26SEP16 purchases 5, the Architect's 5: equal
[2026-12-25T06:28:46Z] G-REHEARSAL KXTRUEV-26SEP16 won       2, the Architect's 2: equal
[2026-12-25T06:28:46Z] G-REHEARSAL KXTRUEV-26SEP16 money     87973/1000000, the Architect's 87973/1000000: equal
[2026-12-25T06:28:46Z] G-REHEARSAL KXTRUEV-26DEC22 markets   15, the Architect's 15: equal
[2026-12-25T06:28:46Z] G-REHEARSAL KXTRUEV-26DEC22 candles   707, the Architect's 707: equal
[2026-12-25T06:28:46Z] G-REHEARSAL KXTRUEV-26DEC22 purchases 4, the Architect's 4: equal
[2026-12-25T06:28:46Z] G-REHEARSAL KXTRUEV-26DEC22 won       2, the Architect's 2: equal
[2026-12-25T06:28:46Z] G-REHEARSAL KXTRUEV-26DEC22 money     192301/500000, the Architect's 192301/500000: equal
[2026-12-25T06:28:46Z] G-REHEARSAL the halves of the venue: {"KXTRUEV-26DEC22": false, "KXTRUEV-26SEP16": true}
[2026-12-25T06:28:46Z] G-REHEARSAL PASS: 10 of 10 figures equal
[2026-12-25T06:28:46Z] PEAK 39874560 bytes; refused by the hooks 0; exit 0
```

### 2.2 The frame

The 12 lines `answered 429`, each answered on the next attempt, are left out here and stand in the log.

```
== frame 2026-12-25T06:28:46Z
[2026-12-25T06:28:46Z] read ledger: {"at": "2026-12-25T06:28:46Z", "at_ns": 1798180126240627656, "file_sha256": "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0", "head": "6fbddfc153cd9606520d50c350d4affceb8a141b", "mode": "frame"}
[2026-12-25T06:28:46Z] now 2026-12-25T06:28:46Z, after 2026-12-24T15:00:00Z
[2026-12-25T06:28:46Z] MemAvailable 246374400 bytes, floor 157499106; free 8128053248 bytes, gate 5661691000
[2026-12-25T06:29:57Z] wrote /root/tz88-work/run/frame-kalshi.jsonl 187059 bytes sha256 474b9b942150c3ef1edc0fc8b77f379bb961530f6c5d0200a3cdde48d7a1f300
[2026-12-25T06:29:57Z] frame: 1050 markets, 900 of them the archive's; 141 values; left out {}; 142 requests, 0 replayed; retries {'api.elections.kalshi.com': 12}
[2026-12-25T06:29:57Z] frame: markets listed by date {"04-17": 15, "04-19": 15, "04-21": 15, "04-23": 15, "04-27": 15, "04-29": 15, "05-01": 15, "05-07": 15, "05-11": 15, "05-13": 15, "05-15": 15, "05-19": 15, "05-21": 15, "05-25": 15, "05-27": 15, "05-29": 15, "06-01": 15, "06-03": 15, "06-05": 15, "06-09": 15, "06-11": 15, "07-23": 15, "07-27": 15, "07-29": 15, "07-31": 15, "08-03": 15, "08-05": 15, "08-07": 15, "08-11": 15, "08-13": 15, "08-17": 15, "08-19": 15, "08-21": 15, "08-25": 15, "08-27": 15, "08-31": 15, "09-01": 15, "09-03": 15, "09-07": 15, "09-09": 15, "09-11": 15, "09-15": 15, "09-17": 15, "09-21": 15, "09-23": 15, "09-25": 15, "09-29": 15, "10-01": 15, "10-05": 15, "10-07": 15, "10-09": 15, "10-13": 15, "10-15": 15, "10-19": 15, "10-21": 15, "10-23": 15, "10-27": 15, "10-29": 15, "11-03": 15, "11-05": 15, "11-09": 15, "12-01": 15, "12-03": 15, "12-07": 15, "12-09": 15, "12-11": 15, "12-15": 15, "12-17": 15, "12-21": 15, "12-23": 15}
[2026-12-25T06:29:57Z] G-FRAME PASS: 1050 markets over 70 dates; dates with no market 0
[2026-12-25T06:29:57Z] PEAK 38293504 bytes; refused by the hooks 0; exit 0
```

### 2.3 The census

```
== census 2026-12-25T06:29:57Z
[2026-12-25T06:29:57Z] read ledger: {"at": "2026-12-25T06:29:57Z", "at_ns": 1798180197591155121, "file_sha256": "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0", "head": "6fbddfc153cd9606520d50c350d4affceb8a141b", "mode": "census"}
[2026-12-25T06:29:57Z] now 2026-12-25T06:29:57Z, after 2026-12-24T15:00:00Z
[2026-12-25T06:29:57Z] MemAvailable 262217728 bytes, floor 157499106; free 8127512576 bytes, gate 5661691000
[2026-12-25T06:33:58Z] census: 426 files of the metals' minutes, 142 days
[2026-12-25T06:34:39Z] census: 10 dates of 70 in 41 s; 284 s projected for all
[2026-12-25T06:38:45Z] wrote /root/tz88-work/run/census-kalshi.jsonl 313688 bytes sha256 66b8f9414023a1d7bf053011542fcbb157d83996b6d4894b78b0e64c2b7d0def
[2026-12-25T06:38:45Z] census: 1050 markets, 214669 candles, 513 purchases, 0 minutes of a market with no value to start from; 1476 requests, 0 replayed, 1476 new, 527 s; retries {}
[2026-12-25T06:38:45Z] census: purchases by date, label-free: {"04-17": 0, "04-19": 0, "04-21": 0, "04-23": 0, "04-27": 11, "04-29": 14, "05-01": 15, "05-07": 18, "05-11": 15, "05-13": 14, "05-15": 13, "05-19": 14, "05-21": 9, "05-25": 17, "05-27": 14, "05-29": 12, "06-01": 15, "06-03": 16, "06-05": 10, "06-09": 18, "06-11": 21, "07-23": 1, "07-27": 16, "07-29": 19, "07-31": 12, "08-03": 13, "08-05": 8, "08-07": 0, "08-11": 17, "08-13": 15, "08-17": 7, "08-19": 6, "08-21": 6, "08-25": 3, "08-27": 1, "08-31": 3, "09-01": 4, "09-03": 1, "09-07": 2, "09-09": 7, "09-11": 5, "09-15": 4, "09-17": 6, "09-21": 2, "09-23": 6, "09-25": 5, "09-29": 2, "10-01": 5, "10-05": 2, "10-07": 3, "10-09": 5, "10-13": 5, "10-15": 0, "10-19": 1, "10-21": 2, "10-23": 0, "10-27": 0, "10-29": 1, "11-03": 10, "11-05": 8, "11-09": 5, "12-01": 4, "12-03": 7, "12-07": 6, "12-09": 6, "12-11": 6, "12-15": 8, "12-17": 6, "12-21": 3, "12-23": 3}
[2026-12-25T06:38:45Z] G-CENSUS PASS: 1050 markets read over 70 dates
[2026-12-25T06:38:45Z] PEAK 43462656 bytes; refused by the hooks 0; exit 0
```

The TZ's §6 expects `423` files and `1,473` requests where the run made `426` and `1,476` (§6 item 4).

### 2.4 The rebuild

```
== recensus 2026-12-25T06:38:45Z
[2026-12-25T06:38:45Z] read ledger: {"at": "2026-12-25T06:38:45Z", "at_ns": 1798180725152556228, "file_sha256": "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0", "head": "6fbddfc153cd9606520d50c350d4affceb8a141b", "mode": "recensus"}
[2026-12-25T06:38:45Z] wrote /root/tz88-work/recensus/frame-kalshi.jsonl 187059 bytes sha256 474b9b942150c3ef1edc0fc8b77f379bb961530f6c5d0200a3cdde48d7a1f300
[2026-12-25T06:38:46Z] census: 426 files of the metals' minutes, 142 days
[2026-12-25T06:38:47Z] census: 10 dates of 70 in 1 s; 9 s projected for all
[2026-12-25T06:38:57Z] wrote /root/tz88-work/recensus/census-kalshi.jsonl 313688 bytes sha256 66b8f9414023a1d7bf053011542fcbb157d83996b6d4894b78b0e64c2b7d0def
[2026-12-25T06:38:57Z] frame-kalshi.jsonl 474b9b942150c3ef1edc0fc8b77f379bb961530f6c5d0200a3cdde48d7a1f300 and 474b9b942150c3ef1edc0fc8b77f379bb961530f6c5d0200a3cdde48d7a1f300: equal
[2026-12-25T06:38:57Z] census-kalshi.jsonl 66b8f9414023a1d7bf053011542fcbb157d83996b6d4894b78b0e64c2b7d0def and 66b8f9414023a1d7bf053011542fcbb157d83996b6d4894b78b0e64c2b7d0def: equal
[2026-12-25T06:38:57Z] DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte
[2026-12-25T06:38:57Z] PEAK 41271296 bytes; refused by the hooks 0; exit 0
```

### 2.5 The reading

```
== score 2026-12-25T06:38:57Z
[2026-12-25T06:38:57Z] read ledger: {"at": "2026-12-25T06:38:57Z", "at_ns": 1798180737937103719, "file_sha256": "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0", "head": "6fbddfc153cd9606520d50c350d4affceb8a141b", "mode": "score"}
[2026-12-25T06:38:58Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 6fbddfc153cd9606520d50c350d4affceb8a141b on origin; this file a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0, committed
[2026-12-25T06:38:58Z] LOOK at 52 units of 70 dates: mean 0.162247178373 a contract, t 7.740451 against 0, 7.263373 against one cent, critical 2.934311245; 47 units above 0
[2026-12-25T06:38:58Z] SINCE 2026-10-01: 16 units, mean 0.114520462277
[2026-12-25T06:38:58Z] wrote /root/tz88-work/run/score.json 81078 bytes sha256 4055aeac3ac9639307c93e2b169b6b53d9bad1295c4c7701d31d0dbc354a47f1
[2026-12-25T06:38:58Z] READING EARN over 52 units; THE LIVE UNIT'S TZ COMES NEXT
[2026-12-25T06:38:58Z] PEAK 38813696 bytes; refused by the hooks 0; exit 0
```

### 2.6 The dates

70 lines, in date order: 52 units and 18 dates that are not.

```
[2026-12-25T06:38:58Z] date 2026-04-17: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-04-19: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-04-21: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-04-23: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-04-27: 11 purchases, 10 won, money 1.3980 at one contract each
[2026-12-25T06:38:58Z] date 2026-04-29: 14 purchases, 14 won, money 1.9954 at one contract each
[2026-12-25T06:38:58Z] date 2026-05-01: 15 purchases, 15 won, money 2.7944 at one contract each
[2026-12-25T06:38:58Z] date 2026-05-07: 18 purchases, 15 won, money 2.3557 at one contract each
[2026-12-25T06:38:58Z] date 2026-05-11: 15 purchases, 13 won, money 3.5541 at one contract each
[2026-12-25T06:38:58Z] date 2026-05-13: 14 purchases, 11 won, money 1.7644 at one contract each
[2026-12-25T06:38:58Z] date 2026-05-15: 13 purchases, 12 won, money 4.8245 at one contract each
[2026-12-25T06:38:58Z] date 2026-05-19: 14 purchases, 11 won, money 1.7164 at one contract each
[2026-12-25T06:38:58Z] date 2026-05-21: 9 purchases, 7 won, money 0.5066 at one contract each
[2026-12-25T06:38:58Z] date 2026-05-25: 17 purchases, 13 won, money 2.2006 at one contract each
[2026-12-25T06:38:58Z] date 2026-05-27: 14 purchases, 9 won, money 1.6896 at one contract each
[2026-12-25T06:38:58Z] date 2026-05-29: 12 purchases, 10 won, money 3.2885 at one contract each
[2026-12-25T06:38:58Z] date 2026-06-01: 15 purchases, 12 won, money 3.0447 at one contract each
[2026-12-25T06:38:58Z] date 2026-06-03: 16 purchases, 10 won, money 2.7592 at one contract each
[2026-12-25T06:38:58Z] date 2026-06-05: 10 purchases, 7 won, money 2.6491 at one contract each
[2026-12-25T06:38:58Z] date 2026-06-09: 18 purchases, 15 won, money 6.3296 at one contract each
[2026-12-25T06:38:58Z] date 2026-06-11: 21 purchases, 15 won, money 4.4126 at one contract each
[2026-12-25T06:38:58Z] date 2026-07-23: 1 purchases, 0 won, money -0.3147 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-07-27: 16 purchases, 15 won, money 5.4812 at one contract each
[2026-12-25T06:38:58Z] date 2026-07-29: 19 purchases, 15 won, money 6.5316 at one contract each
[2026-12-25T06:38:58Z] date 2026-07-31: 12 purchases, 10 won, money 1.1481 at one contract each
[2026-12-25T06:38:58Z] date 2026-08-03: 13 purchases, 9 won, money 4.1601 at one contract each
[2026-12-25T06:38:58Z] date 2026-08-05: 8 purchases, 7 won, money 1.8176 at one contract each
[2026-12-25T06:38:58Z] date 2026-08-07: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-08-11: 17 purchases, 13 won, money 1.4872 at one contract each
[2026-12-25T06:38:58Z] date 2026-08-13: 15 purchases, 13 won, money 1.6683 at one contract each
[2026-12-25T06:38:58Z] date 2026-08-17: 7 purchases, 6 won, money 1.7408 at one contract each
[2026-12-25T06:38:58Z] date 2026-08-19: 6 purchases, 6 won, money 1.5667 at one contract each
[2026-12-25T06:38:58Z] date 2026-08-21: 6 purchases, 6 won, money 0.9495 at one contract each
[2026-12-25T06:38:58Z] date 2026-08-25: 3 purchases, 2 won, money 0.9373 at one contract each
[2026-12-25T06:38:58Z] date 2026-08-27: 1 purchases, 1 won, money 0.3243 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-08-31: 3 purchases, 1 won, money -0.8234 at one contract each
[2026-12-25T06:38:58Z] date 2026-09-01: 4 purchases, 3 won, money 1.4111 at one contract each
[2026-12-25T06:38:58Z] date 2026-09-03: 1 purchases, 1 won, money 0.7680 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-09-07: 2 purchases, 1 won, money -0.0976 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-09-09: 7 purchases, 3 won, money 0.3870 at one contract each
[2026-12-25T06:38:58Z] date 2026-09-11: 5 purchases, 3 won, money 0.7044 at one contract each
[2026-12-25T06:38:58Z] date 2026-09-15: 4 purchases, 2 won, money 0.2197 at one contract each
[2026-12-25T06:38:58Z] date 2026-09-17: 6 purchases, 3 won, money 0.1444 at one contract each
[2026-12-25T06:38:58Z] date 2026-09-21: 2 purchases, 2 won, money 1.0825 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-09-23: 6 purchases, 5 won, money 2.3133 at one contract each
[2026-12-25T06:38:58Z] date 2026-09-25: 5 purchases, 3 won, money 0.6554 at one contract each
[2026-12-25T06:38:58Z] date 2026-09-29: 2 purchases, 1 won, money 0.1268 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-10-01: 5 purchases, 3 won, money 1.1208 at one contract each
[2026-12-25T06:38:58Z] date 2026-10-05: 2 purchases, 1 won, money 0.2201 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-10-07: 3 purchases, 1 won, money 0.3199 at one contract each
[2026-12-25T06:38:58Z] date 2026-10-09: 5 purchases, 3 won, money 1.1511 at one contract each
[2026-12-25T06:38:58Z] date 2026-10-13: 5 purchases, 1 won, money -0.5923 at one contract each
[2026-12-25T06:38:58Z] date 2026-10-15: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-10-19: 1 purchases, 1 won, money 0.8726 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-10-21: 2 purchases, 0 won, money -0.4396 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-10-23: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-10-27: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-10-29: 1 purchases, 0 won, money -0.4673 at one contract each - not a unit
[2026-12-25T06:38:58Z] date 2026-11-03: 10 purchases, 9 won, money 2.9311 at one contract each
[2026-12-25T06:38:58Z] date 2026-11-05: 8 purchases, 4 won, money -0.4860 at one contract each
[2026-12-25T06:38:58Z] date 2026-11-09: 5 purchases, 4 won, money 0.5257 at one contract each
[2026-12-25T06:38:58Z] date 2026-12-01: 4 purchases, 1 won, money -1.4190 at one contract each
[2026-12-25T06:38:58Z] date 2026-12-03: 7 purchases, 6 won, money 1.0388 at one contract each
[2026-12-25T06:38:58Z] date 2026-12-07: 6 purchases, 6 won, money 1.7629 at one contract each
[2026-12-25T06:38:58Z] date 2026-12-09: 6 purchases, 3 won, money 0.2169 at one contract each
[2026-12-25T06:38:58Z] date 2026-12-11: 6 purchases, 4 won, money 0.4055 at one contract each
[2026-12-25T06:38:58Z] date 2026-12-15: 8 purchases, 6 won, money 1.7004 at one contract each
[2026-12-25T06:38:58Z] date 2026-12-17: 6 purchases, 5 won, money 2.2775 at one contract each
[2026-12-25T06:38:58Z] date 2026-12-21: 3 purchases, 3 won, money 0.8489 at one contract each
[2026-12-25T06:38:58Z] date 2026-12-23: 3 purchases, 1 won, money -0.0421 at one contract each
```

### 2.7 Barred: the parts and the variants, which decide nothing

```
[2026-12-25T06:38:58Z] barred, parts: from 2026-10-01: {"a_contract": "0.1244", "above_0": 12, "chance": "0.671", "dates": 23, "mean": "0.1145", "money": "11.95", "paid": "0.508", "purchases": 96, "t": "2.44", "units": 16, "won": 62, "worst": "-1.42"}
[2026-12-25T06:38:58Z] barred, parts: from 2026-11-01: {"a_contract": "0.1356", "above_0": 9, "chance": "0.742", "dates": 12, "mean": "0.1158", "money": "9.76", "paid": "0.573", "purchases": 72, "t": "1.99", "units": 12, "won": 52, "worst": "-1.42"}
[2026-12-25T06:38:58Z] barred, parts: 2026-04: {"a_contract": "0.1357", "above_0": 2, "chance": "0.979", "dates": 6, "mean": "0.1348", "money": "3.39", "paid": "0.814", "purchases": 25, "t": "17.46", "units": 2, "won": 24, "worst": "0.00"}
[2026-12-25T06:38:58Z] barred, parts: 2026-05: {"a_contract": "0.1751", "above_0": 10, "chance": "0.780", "dates": 10, "mean": "0.1754", "money": "24.69", "paid": "0.637", "purchases": 141, "t": "5.94", "units": 10, "won": 116, "worst": "0.51"}
[2026-12-25T06:38:58Z] barred, parts: 2026-06: {"a_contract": "0.2399", "above_0": 5, "chance": "0.732", "dates": 5, "mean": "0.2404", "money": "19.20", "paid": "0.484", "purchases": 80, "t": "7.62", "units": 5, "won": 59, "worst": "2.65"}
[2026-12-25T06:38:58Z] barred, parts: 2026-07: {"a_contract": "0.2676", "above_0": 3, "chance": "0.839", "dates": 4, "mean": "0.2607", "money": "12.85", "paid": "0.551", "purchases": 48, "t": "3.16", "units": 3, "won": 40, "worst": "-0.31"}
[2026-12-25T06:38:58Z] barred, parts: 2026-08: {"a_contract": "0.1750", "above_0": 8, "chance": "0.812", "dates": 11, "mean": "0.1613", "money": "13.83", "paid": "0.624", "purchases": 79, "t": "2.64", "units": 9, "won": 64, "worst": "-0.82"}
[2026-12-25T06:38:58Z] barred, parts: 2026-09: {"a_contract": "0.1753", "above_0": 7, "chance": "0.577", "dates": 11, "mean": "0.1635", "money": "7.71", "paid": "0.426", "purchases": 44, "t": "2.94", "units": 7, "won": 27, "worst": "-0.10"}
[2026-12-25T06:38:58Z] barred, parts: 2026-10: {"a_contract": "0.0911", "above_0": 3, "chance": "0.457", "dates": 11, "mean": "0.1106", "money": "2.19", "paid": "0.314", "purchases": 24, "t": "1.36", "units": 4, "won": 10, "worst": "-0.59"}
[2026-12-25T06:38:58Z] barred, parts: 2026-11: {"a_contract": "0.1292", "above_0": 2, "chance": "0.813", "dates": 3, "mean": "0.1125", "money": "2.97", "paid": "0.597", "purchases": 23, "t": "1.10", "units": 3, "won": 17, "worst": "-0.49"}
[2026-12-25T06:38:58Z] barred, parts: 2026-12: {"a_contract": "0.1386", "above_0": 7, "chance": "0.708", "dates": 9, "mean": "0.1169", "money": "6.79", "paid": "0.562", "purchases": 49, "t": "1.60", "units": 9, "won": 35, "worst": "-1.42"}
[2026-12-25T06:38:58Z] barred, parts: twelve hours or more before the reading: {"a_contract": "0.2100", "above_0": 35, "chance": "0.769", "dates": 70, "mean": "0.2049", "money": "76.23", "paid": "0.574", "purchases": 363, "t": "7.25", "units": 38, "won": 289, "worst": "-1.42"}
[2026-12-25T06:38:58Z] barred, parts: the twelve hours before it: {"a_contract": "0.1150", "above_0": 13, "chance": "0.712", "dates": 70, "mean": "0.1080", "money": "16.22", "paid": "0.554", "purchases": 141, "t": "3.31", "units": 16, "won": 96, "worst": "-0.49"}
[2026-12-25T06:38:58Z] barred, parts: after it: {"a_contract": "0.1299", "chance": "0.842", "dates": 70, "money": "1.17", "paid": "0.638", "purchases": 9, "units": 1, "won": 7, "worst": "-0.61"}
[2026-12-25T06:38:58Z] barred, variants: the rule: {"a_contract": "0.1825", "above_0": 47, "chance": "0.755", "dates": 70, "mean": "0.1622", "money": "93.62", "paid": "0.570", "purchases": 513, "t": "7.74", "units": 52, "won": 392, "worst": "-1.42"}
[2026-12-25T06:38:58Z] barred, variants: an edge of 0.05: {"a_contract": "0.1534", "above_0": 50, "chance": "0.744", "dates": 70, "mean": "0.1362", "money": "89.92", "paid": "0.591", "purchases": 586, "t": "7.89", "units": 56, "won": 443, "worst": "-1.58"}
[2026-12-25T06:38:58Z] barred, variants: an edge of 0.12: {"a_contract": "0.2255", "above_0": 43, "chance": "0.771", "dates": 70, "mean": "0.2027", "money": "97.87", "paid": "0.545", "purchases": 434, "t": "8.23", "units": 48, "won": 340, "worst": "-1.42"}
[2026-12-25T06:38:58Z] barred, variants: asks under 0.80: {"a_contract": "0.2092", "above_0": 45, "chance": "0.701", "dates": 70, "mean": "0.1748", "money": "86.60", "paid": "0.485", "purchases": 414, "t": "6.87", "units": 51, "won": 293, "worst": "-1.59"}
[2026-12-25T06:38:58Z] barred, variants: ten minutes late: {"a_contract": "0.1693", "above_0": 46, "chance": "0.719", "dates": 70, "mean": "0.1624", "money": "70.10", "paid": "0.548", "purchases": 414, "t": "7.60", "units": 51, "won": 302, "worst": "-1.42"}
[2026-12-25T06:38:58Z] barred, variants: copper alone: {"a_contract": "0.1736", "above_0": 43, "chance": "0.758", "dates": 70, "mean": "0.1464", "money": "88.18", "paid": "0.574", "purchases": 508, "t": "6.50", "units": 52, "won": 386, "worst": "-1.42"}
```

### 2.8 The second runs, and the pack

`score`'s second run printed the same dates, parts, variants, look and reading; its closing lines, then both runs of `pack`:

```
== score 2026-12-25T06:38:58Z
[2026-12-25T06:38:58Z] read ledger: {"at": "2026-12-25T06:38:58Z", "at_ns": 1798180738564777895, "file_sha256": "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0", "head": "6fbddfc153cd9606520d50c350d4affceb8a141b", "mode": "score"}
[2026-12-25T06:38:58Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 6fbddfc153cd9606520d50c350d4affceb8a141b on origin; this file a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0, committed
[2026-12-25T06:38:59Z] LOOK at 52 units of 70 dates: mean 0.162247178373 a contract, t 7.740451 against 0, 7.263373 against one cent, critical 2.934311245; 47 units above 0
[2026-12-25T06:38:59Z] SINCE 2026-10-01: 16 units, mean 0.114520462277
[2026-12-25T06:38:59Z] unchanged /root/tz88-work/run/score.json 81078 bytes sha256 4055aeac3ac9639307c93e2b169b6b53d9bad1295c4c7701d31d0dbc354a47f1
[2026-12-25T06:38:59Z] READING EARN over 52 units; THE LIVE UNIT'S TZ COMES NEXT
[2026-12-25T06:38:59Z] PEAK 38813696 bytes; refused by the hooks 0; exit 0
== pack 2026-12-25T06:38:59Z
[2026-12-25T06:38:59Z] read ledger: {"at": "2026-12-25T06:38:59Z", "at_ns": 1798180739158194923, "file_sha256": "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0", "head": "6fbddfc153cd9606520d50c350d4affceb8a141b", "mode": "pack"}
[2026-12-25T06:38:59Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 6fbddfc153cd9606520d50c350d4affceb8a141b on origin; this file a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0, committed
[2026-12-25T06:38:59Z] wrote /root/tz88-work/release/tz88-frame.jsonl.gz 11096 bytes sha256 c65dd9abf8d5ebd4749b4477860f770d1e6360f658c64ec72ceae20ebcf8754e
[2026-12-25T06:38:59Z] asset tz88-frame.jsonl.gz                            11096 bytes sha256 c65dd9abf8d5ebd4749b4477860f770d1e6360f658c64ec72ceae20ebcf8754e
[2026-12-25T06:38:59Z] wrote /root/tz88-work/release/tz88-census.jsonl.gz 30016 bytes sha256 1d2ce0b41caad97f68b311fded0d635b2fc341995434e0f9bf8c450f3ce0447f
[2026-12-25T06:38:59Z] asset tz88-census.jsonl.gz                           30016 bytes sha256 1d2ce0b41caad97f68b311fded0d635b2fc341995434e0f9bf8c450f3ce0447f
[2026-12-25T06:38:59Z] asset tz88-raw-frame.jsonl.gz                       201917 bytes sha256 9800a17591df5dc77a9ce51e4b629c38a63f2309e80babd8c153f51de67781db
[2026-12-25T06:38:59Z] asset tz88-raw-census.jsonl.gz                    22467550 bytes sha256 0a571a7b1ade0212d1403ef9d9e5872e32e489c3a8b67a0a89e89719f66bfb0c
[2026-12-25T06:38:59Z] asset tz88-score.json                                81078 bytes sha256 4055aeac3ac9639307c93e2b169b6b53d9bad1295c4c7701d31d0dbc354a47f1
[2026-12-25T06:38:59Z] asset tz88-rehearsal-raw-frame.jsonl.gz              11867 bytes sha256 41949d6d22f6b61d8bec8aa3f04451f3b7e160440bbb5c0cea0d6ae6aa084f3e
[2026-12-25T06:38:59Z] asset tz88-rehearsal-raw-census.jsonl.gz           1201333 bytes sha256 17e37356fbe17cd6e066ba0d74a8cd562ce57c5aa769ecbfdb9f98c6c934ef0c
[2026-12-25T06:38:59Z] wrote /root/tz88-work/release-set.json 1227 bytes sha256 3a845adf2b785b79b689e46c71b219b1001bfaff29bcdf09af934a448943d9ab
[2026-12-25T06:38:59Z] wrote /root/tz88-work/release-notes.md 498 bytes sha256 9a44f2150ab36360b6e2cc9fc73dbbeda8747b188ff34d5a856d0159c53bf7e2
[2026-12-25T06:38:59Z] PACK: 7 assets, 24004857 bytes, at commit 6fbddfc153cd9606520d50c350d4affceb8a141b; set sha256 3a845adf2b785b79b689e46c71b219b1001bfaff29bcdf09af934a448943d9ab
[2026-12-25T06:38:59Z] PEAK 36061184 bytes; refused by the hooks 0; exit 0
== pack 2026-12-25T06:38:59Z
[2026-12-25T06:38:59Z] read ledger: {"at": "2026-12-25T06:38:59Z", "at_ns": 1798180739744517101, "file_sha256": "a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0", "head": "6fbddfc153cd9606520d50c350d4affceb8a141b", "mode": "pack"}
[2026-12-25T06:39:00Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 6fbddfc153cd9606520d50c350d4affceb8a141b on origin; this file a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0, committed
[2026-12-25T06:39:00Z] unchanged /root/tz88-work/release/tz88-frame.jsonl.gz 11096 bytes sha256 c65dd9abf8d5ebd4749b4477860f770d1e6360f658c64ec72ceae20ebcf8754e
[2026-12-25T06:39:00Z] asset tz88-frame.jsonl.gz                            11096 bytes sha256 c65dd9abf8d5ebd4749b4477860f770d1e6360f658c64ec72ceae20ebcf8754e
[2026-12-25T06:39:00Z] unchanged /root/tz88-work/release/tz88-census.jsonl.gz 30016 bytes sha256 1d2ce0b41caad97f68b311fded0d635b2fc341995434e0f9bf8c450f3ce0447f
[2026-12-25T06:39:00Z] asset tz88-census.jsonl.gz                           30016 bytes sha256 1d2ce0b41caad97f68b311fded0d635b2fc341995434e0f9bf8c450f3ce0447f
[2026-12-25T06:39:00Z] asset tz88-raw-frame.jsonl.gz                       201917 bytes sha256 9800a17591df5dc77a9ce51e4b629c38a63f2309e80babd8c153f51de67781db
[2026-12-25T06:39:00Z] asset tz88-raw-census.jsonl.gz                    22467550 bytes sha256 0a571a7b1ade0212d1403ef9d9e5872e32e489c3a8b67a0a89e89719f66bfb0c
[2026-12-25T06:39:00Z] asset tz88-score.json                                81078 bytes sha256 4055aeac3ac9639307c93e2b169b6b53d9bad1295c4c7701d31d0dbc354a47f1
[2026-12-25T06:39:00Z] asset tz88-rehearsal-raw-frame.jsonl.gz              11867 bytes sha256 41949d6d22f6b61d8bec8aa3f04451f3b7e160440bbb5c0cea0d6ae6aa084f3e
[2026-12-25T06:39:00Z] asset tz88-rehearsal-raw-census.jsonl.gz           1201333 bytes sha256 17e37356fbe17cd6e066ba0d74a8cd562ce57c5aa769ecbfdb9f98c6c934ef0c
[2026-12-25T06:39:00Z] unchanged /root/tz88-work/release-set.json 1227 bytes sha256 3a845adf2b785b79b689e46c71b219b1001bfaff29bcdf09af934a448943d9ab
[2026-12-25T06:39:00Z] unchanged /root/tz88-work/release-notes.md 498 bytes sha256 9a44f2150ab36360b6e2cc9fc73dbbeda8747b188ff34d5a856d0159c53bf7e2
[2026-12-25T06:39:00Z] PACK: 7 assets, 24004857 bytes, at commit 6fbddfc153cd9606520d50c350d4affceb8a141b; set sha256 3a845adf2b785b79b689e46c71b219b1001bfaff29bcdf09af934a448943d9ab
[2026-12-25T06:39:00Z] PEAK 36061184 bytes; refused by the hooks 0; exit 0
B-RUN END exit=0 at pack
```

## 3. Publication

- **Branch** `tz-88-te0-truev-past`, commit `6fbddfc153cd9606520d50c350d4affceb8a141b`, one new file, `1,259` lines, byte for byte Appendix A. **Pull request** https://github.com/seahomebatumi-ai/btc-5m-twap/pull/87, open, not merged.
- **Release** `tz-88-te0-inputs`, on the lightweight tag at that commit, not the latest: 7 assets, 24,004,857 bytes.

`logs/31-branch.log`, its deciding lines:

```
a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0  research/tz88-te0-truev.py
f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c  research/tz78-gf0-gas-follow.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  research/tz56-k0-favourite.py
1259	0	research/tz88-te0-truev.py
push exit=0
6fbddfc153cd9606520d50c350d4affceb8a141b	refs/heads/tz-88-te0-truev-past
```

`logs/31-pr.log`, `logs/34-upload.log`, `logs/34-verify.log`:

```
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/87
pr exit=0
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-88-te0-inputs
upload exit=0
Fri Dec 25 06:39:28 AM UTC 2026
[2026-12-25T06:41:29Z] V tz88-frame.jsonl.gz                          api True digest sha256:c65dd9abf8d5ebd4749b4477860f770d1e6360f658c64ec72ceae20ebcf8754e download True 11096 bytes
[2026-12-25T06:41:29Z] V tz88-census.jsonl.gz                         api True digest sha256:1d2ce0b41caad97f68b311fded0d635b2fc341995434e0f9bf8c450f3ce0447f download True 30016 bytes
[2026-12-25T06:41:30Z] V tz88-raw-frame.jsonl.gz                      api True digest sha256:9800a17591df5dc77a9ce51e4b629c38a63f2309e80babd8c153f51de67781db download True 201917 bytes
[2026-12-25T06:41:31Z] V tz88-raw-census.jsonl.gz                     api True digest sha256:0a571a7b1ade0212d1403ef9d9e5872e32e489c3a8b67a0a89e89719f66bfb0c download True 22467550 bytes
[2026-12-25T06:41:32Z] V tz88-score.json                              api True digest sha256:4055aeac3ac9639307c93e2b169b6b53d9bad1295c4c7701d31d0dbc354a47f1 download True 81078 bytes
[2026-12-25T06:41:32Z] V tz88-rehearsal-raw-frame.jsonl.gz            api True digest sha256:41949d6d22f6b61d8bec8aa3f04451f3b7e160440bbb5c0cea0d6ae6aa084f3e download True 11867 bytes
[2026-12-25T06:41:33Z] V tz88-rehearsal-raw-census.jsonl.gz           api True digest sha256:17e37356fbe17cd6e066ba0d74a8cd562ce57c5aa769ecbfdb9f98c6c934ef0c download True 1201333 bytes
[2026-12-25T06:41:33Z] tag tz-88-te0-inputs on origin: [['6fbddfc153cd9606520d50c350d4affceb8a141b', 'refs/tags/tz-88-te0-inputs']]; the pack's commit 6fbddfc153cd9606520d50c350d4affceb8a141b; the Release's target 6fbddfc153cd9606520d50c350d4affceb8a141b; assets beyond the set []
[2026-12-25T06:41:33Z] wrote /root/tz88-work/verify.json 2289 bytes sha256 27dd753fc62fd81516a44c30c85ee1bea20456c59fb0def6b48e9331b3e2697e
[2026-12-25T06:41:33Z] G-UPLOAD PASS: 7 of 7 assets by name, size, state and digest; G-DOWNLOAD PASS: 7 of 7 downloads, 24004857 bytes; G-TAG PASS: tz-88-te0-inputs at 6fbddfc153cd9606520d50c350d4affceb8a141b
[2026-12-25T06:41:33Z] PEAK 37380096 bytes; refused by the hooks 0; exit 0
```

Each asset's local SHA-256 is §2.8's `asset` line, and equals the API's digest and the anonymous download's.

**The §4.2 separation self-check,** read after the upload and before this report's commit:

```
$ git rev-list origin/main | grep -c 6fbddfc153cd9606520d50c350d4affceb8a141b
0
$ git diff --name-only origin/main origin/tz-88-te0-truev-past
research/tz88-te0-truev.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(nothing)
```

**The closing reads,** `logs/35-host.log` and `logs/35-refs.log`:

```
Fri Dec 25 06:41:33 AM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     235752 kB
SwapTotal:       3174396 kB
SwapFree:        2527536 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8103063552
/var/lib/btc-recorder/btc-updown-5m/1795559700/manifest.json
10
3.12.3
4202
1
/root/btc-5m-twap       d188b6c [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz88-work/wt      6fbddfc [tz-88-te0-truev-past]
6fbddfc153cd9606520d50c350d4affceb8a141b	refs/heads/tz-88-te0-truev-past
6fbddfc153cd9606520d50c350d4affceb8a141b	refs/tags/tz-88-te0-inputs
```

**The directories beside the session,** `logs/32-scratch.log` and `logs/32-reclaim-scratch.log`; the Executor ran B-RECLAIM-SCRATCH, refused nothing:

```
[2026-12-25T06:28:19Z] running 2952019 started 2026-12-21T21:30:45Z claude
[2026-12-25T06:28:19Z] running 2952029 started 2026-12-21T21:30:47Z claude
[2026-12-25T06:28:19Z] running 2952038 started 2026-12-21T21:30:48Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-25T06:28:19Z] running 2952064 started 2026-12-21T21:30:50Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-25T06:28:19Z] 257b3acd-0e4f-4b60-a34a-b4dd92e70a4d born 2026-12-24T20:04:09Z: earlier
[2026-12-25T06:28:19Z] 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7 born 2026-12-21T21:30:51Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-25T06:28:19Z] 7ffb54c6-b868-4d44-b175-03a4220fd507 born 2026-12-24T20:04:09Z: earlier
[2026-12-25T06:28:19Z] 82ce2cfe-ef6b-4607-b58f-46c5e471d556 born 2026-12-21T21:30:50Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-25T06:28:19Z] 918ac4e6-65df-4fcd-ad37-bde4653a8f3f born 2026-12-24T20:04:09Z: earlier
[2026-12-25T06:28:19Z] a2b39010-f43f-473e-ba99-bd2c8c601a2e born 2026-12-24T20:04:09Z: earlier
[2026-12-25T06:28:19Z] bbead565-12ff-4919-8ad8-c51873dea60c born 2026-12-24T20:04:09Z: earlier
[2026-12-25T06:28:19Z] daaf7947-ff3b-4b5f-b42c-cc98e9192a97 born 2026-12-24T20:04:09Z: earlier
[2026-12-25T06:28:19Z] f65c2469-2163-4e27-8788-e48fa68598cb born 2026-12-24T20:02:48Z: earlier
[2026-12-25T06:28:19Z] PEAK 36069376 bytes; refused by the hooks 0; exit 0
Fri Dec 25 06:28:43 AM UTC 2026
earlier: 7
[2026-12-25T06:28:43Z] reclaim: 6034 report tokens; forensic store holds 4202 files; the Release tz-88-te0-inputs proved 0 assets
[2026-12-25T06:28:43Z] RECLAIM PASS: 4 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release tz-88-te0-inputs that holds them; forensic store 4202 -> 4202 files
[2026-12-25T06:28:43Z] PEAK 36597760 bytes; refused by the hooks 0; exit 0
257b3acd-0e4f-4b60-a34a-b4dd92e70a4d exit=1
7ffb54c6-b868-4d44-b175-03a4220fd507 exit=1
918ac4e6-65df-4fcd-ad37-bde4653a8f3f exit=1
a2b39010-f43f-473e-ba99-bd2c8c601a2e exit=1
bbead565-12ff-4919-8ad8-c51873dea60c exit=1
daaf7947-ff3b-4b5f-b42c-cc98e9192a97 exit=1
f65c2469-2163-4e27-8788-e48fa68598cb exit=1
```

### Reclaim (TZ §9)

**B-RECLAIM**, whole and unfiltered; the Executor ran it:

```
Fri Dec 25 06:41:42 AM UTC 2026
[2026-12-25T06:41:42Z] reclaim: 6077 report tokens; forensic store holds 4202 files; the Release tz-88-te0-inputs proved 7 assets
[2026-12-25T06:41:42Z] reclaim: /root/tz88-work/wt skipped: no file but its HEAD's, and HEAD 6fbddfc153cd9606520d50c350d4affceb8a141b is its upstream's
[2026-12-25T06:41:42Z] R copied 443168599dcaf67779ae305e28bb7d1e6b66069ba0a3f46d3775f43e0f28e2bc /root/btc-forensics/tz88-work--read-ledger.jsonl
[2026-12-25T06:41:42Z] R copied 9a44f2150ab36360b6e2cc9fc73dbbeda8747b188ff34d5a856d0159c53bf7e2 /root/btc-forensics/tz88-work--release-notes.md
[2026-12-25T06:41:42Z] R copied 3a845adf2b785b79b689e46c71b219b1001bfaff29bcdf09af934a448943d9ab /root/btc-forensics/tz88-work--release-set.json
[2026-12-25T06:41:42Z] R copied f9fb5a2ec8f25240f338e7ac3c1d1c5376f4e11f69574d26a75fa2bb6136112c /root/btc-forensics/tz88-work--state.json
[2026-12-25T06:41:42Z] R copied 27dd753fc62fd81516a44c30c85ee1bea20456c59fb0def6b48e9331b3e2697e /root/btc-forensics/tz88-work--verify.json
[2026-12-25T06:41:42Z] R copied 13cbe18e6c891b1c32d8bd388288dd55b0449e4fbe240800e762ae71f6c3ad24 /root/btc-forensics/tz88-work--logs--00-ready.log
[2026-12-25T06:41:42Z] R copied 423cfd74bf14342d4d694e4c9de0d98d95f250432ddef6f8d9d5dbcfbfbf05d1 /root/btc-forensics/tz88-work--logs--01-selftest.log
[2026-12-25T06:41:42Z] R copied de80727e41ef8935209f03f62d8c28df811604e091132e9f1fcec09b50e5c3b5 /root/btc-forensics/tz88-work--logs--01-stage.log
[2026-12-25T06:41:42Z] R copied 541d93291a96659eec048c873ab8b2c7993037d952e90903e4e52565045723f0 /root/btc-forensics/tz88-work--logs--02-fingerprint.log
[2026-12-25T06:41:42Z] R copied baa547b30b05f21ccf8cf1a0bbaa73b8ed52bff1e931f2295577c1ea10bb2c80 /root/btc-forensics/tz88-work--logs--03-host-gate.log
[2026-12-25T06:41:42Z] R copied 579b7d4e003cf02402110bc9dca5e085ed0d6bd74872768471478e9c146e4a1b /root/btc-forensics/tz88-work--logs--05-number.log
[2026-12-25T06:41:42Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz88-work--logs--05-refs.log
[2026-12-25T06:41:42Z] R copied fde65685b58290e49079d6cd147f5c241e866e1cd1fbe978db2d0066f553cc8e /root/btc-forensics/tz88-work--logs--31-branch.log
[2026-12-25T06:41:42Z] R copied 6ff8e38bbef5a7ac7adb8d36b46b5dcbbda3bcff6566dcb45afb8fec2dd5dab3 /root/btc-forensics/tz88-work--logs--31-pr.log
[2026-12-25T06:41:42Z] R copied ef387404cbbdd148143efcf5723b8fb0df86da61774883a590766587ad39080b /root/btc-forensics/tz88-work--logs--32-reclaim-scratch.log
[2026-12-25T06:41:42Z] R copied ce5ca6248fb25734af83b1965fd64b9fa94d44ec5653700f999dc78ddaa5cf0a /root/btc-forensics/tz88-work--logs--32-scratch.log
[2026-12-25T06:41:42Z] R copied de57255518caf516a0e5820afad02169e3d0dcce57a3e8f1571ea558d64f2d14 /root/btc-forensics/tz88-work--logs--33-run.log
[2026-12-25T06:41:42Z] R copied 4436d60cd5c391f29f45e91fe1e4159ceb5db4d4cb509168345faaaa54741db3 /root/btc-forensics/tz88-work--logs--34-upload.log
[2026-12-25T06:41:42Z] R copied eb086cebc222d3f73b61036259c9903d00213025c53d18e2a6f4d3b762a33c10 /root/btc-forensics/tz88-work--logs--34-verify.log
[2026-12-25T06:41:42Z] R copied 35c4063da336dec5474b1c44941e466d6d247ad4fe128752a529b3fd9d20094c /root/btc-forensics/tz88-work--logs--35-host.log
[2026-12-25T06:41:42Z] R copied 1faa761fcfdbcab9911f67363318b8254bfc44be93977df4fff31b7105ae877a /root/btc-forensics/tz88-work--logs--35-refs.log
[2026-12-25T06:41:42Z] R copied 66b8f9414023a1d7bf053011542fcbb157d83996b6d4894b78b0e64c2b7d0def /root/btc-forensics/tz88-work--recensus--census-kalshi.jsonl
[2026-12-25T06:41:42Z] R copied 474b9b942150c3ef1edc0fc8b77f379bb961530f6c5d0200a3cdde48d7a1f300 /root/btc-forensics/tz88-work--recensus--frame-kalshi.jsonl
[2026-12-25T06:41:42Z] R copied 8146b23b733887158c7d5d7c8ad80e39c3986c788f63a8cfa9a9d5ea33dd4f72 /root/btc-forensics/tz88-work--rehearsal--census-kalshi.jsonl
[2026-12-25T06:41:42Z] R copied 26350de04c8971fbdababfc7d204a7747bdfacbfa34a7d9dabafa1b7289d1af7 /root/btc-forensics/tz88-work--rehearsal--frame-kalshi.jsonl
[2026-12-25T06:41:42Z] R release 17e37356fbe17cd6e066ba0d74a8cd562ce57c5aa769ecbfdb9f98c6c934ef0c /root/tz88-work/rehearsal/raw-census-kalshi.jsonl.gz is tz88-rehearsal-raw-census.jsonl.gz of tz-88-te0-inputs
[2026-12-25T06:41:42Z] R release 41949d6d22f6b61d8bec8aa3f04451f3b7e160440bbb5c0cea0d6ae6aa084f3e /root/tz88-work/rehearsal/raw-frame-kalshi.jsonl.gz is tz88-rehearsal-raw-frame.jsonl.gz of tz-88-te0-inputs
[2026-12-25T06:41:42Z] R release 1d2ce0b41caad97f68b311fded0d635b2fc341995434e0f9bf8c450f3ce0447f /root/tz88-work/release/tz88-census.jsonl.gz is tz88-census.jsonl.gz of tz-88-te0-inputs
[2026-12-25T06:41:42Z] R release c65dd9abf8d5ebd4749b4477860f770d1e6360f658c64ec72ceae20ebcf8754e /root/tz88-work/release/tz88-frame.jsonl.gz is tz88-frame.jsonl.gz of tz-88-te0-inputs
[2026-12-25T06:41:43Z] R release 0a571a7b1ade0212d1403ef9d9e5872e32e489c3a8b67a0a89e89719f66bfb0c /root/tz88-work/release/tz88-raw-census.jsonl.gz is tz88-raw-census.jsonl.gz of tz-88-te0-inputs
[2026-12-25T06:41:43Z] R release 9800a17591df5dc77a9ce51e4b629c38a63f2309e80babd8c153f51de67781db /root/tz88-work/release/tz88-raw-frame.jsonl.gz is tz88-raw-frame.jsonl.gz of tz-88-te0-inputs
[2026-12-25T06:41:43Z] R release 17e37356fbe17cd6e066ba0d74a8cd562ce57c5aa769ecbfdb9f98c6c934ef0c /root/tz88-work/release/tz88-rehearsal-raw-census.jsonl.gz is tz88-rehearsal-raw-census.jsonl.gz of tz-88-te0-inputs
[2026-12-25T06:41:43Z] R release 41949d6d22f6b61d8bec8aa3f04451f3b7e160440bbb5c0cea0d6ae6aa084f3e /root/tz88-work/release/tz88-rehearsal-raw-frame.jsonl.gz is tz88-rehearsal-raw-frame.jsonl.gz of tz-88-te0-inputs
[2026-12-25T06:41:43Z] R release 4055aeac3ac9639307c93e2b169b6b53d9bad1295c4c7701d31d0dbc354a47f1 /root/tz88-work/release/tz88-score.json is tz88-score.json of tz-88-te0-inputs
[2026-12-25T06:41:43Z] R copied 66b8f9414023a1d7bf053011542fcbb157d83996b6d4894b78b0e64c2b7d0def /root/btc-forensics/tz88-work--run--census-kalshi.jsonl
[2026-12-25T06:41:43Z] R copied 474b9b942150c3ef1edc0fc8b77f379bb961530f6c5d0200a3cdde48d7a1f300 /root/btc-forensics/tz88-work--run--frame-kalshi.jsonl
[2026-12-25T06:41:43Z] R release 0a571a7b1ade0212d1403ef9d9e5872e32e489c3a8b67a0a89e89719f66bfb0c /root/tz88-work/run/raw-census-kalshi.jsonl.gz is tz88-raw-census.jsonl.gz of tz-88-te0-inputs
[2026-12-25T06:41:43Z] R release 9800a17591df5dc77a9ce51e4b629c38a63f2309e80babd8c153f51de67781db /root/tz88-work/run/raw-frame-kalshi.jsonl.gz is tz88-raw-frame.jsonl.gz of tz-88-te0-inputs
[2026-12-25T06:41:43Z] R release 4055aeac3ac9639307c93e2b169b6b53d9bad1295c4c7701d31d0dbc354a47f1 /root/tz88-work/run/score.json is tz88-score.json of tz-88-te0-inputs
[2026-12-25T06:41:43Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz88-work--stage--research--tz56-k0-favourite.py
[2026-12-25T06:41:43Z] R copied f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c /root/btc-forensics/tz88-work--stage--research--tz78-gf0-gas-follow.py
[2026-12-25T06:41:43Z] R copied a3a472b7a567583aca70dbc58ca4ba5c42de2039ad3013e0680f0a7057d77df0 /root/btc-forensics/tz88-work--stage--research--tz88-te0-truev.py
[2026-12-25T06:41:43Z] RECLAIM PASS: 47 files considered, 42 named by a report, 0 kept by name, 30 copied, 0 already held, 12 left to the Release tz-88-te0-inputs that holds them; forensic store 4202 -> 4232 files
[2026-12-25T06:41:43Z] PEAK 37642240 bytes; refused by the hooks 0; exit 0
reclaim exit=0
```

**B-RECLAIM-OWN**, whole; the Executor ran it:

```
Fri Dec 25 06:41:43 AM UTC 2026
tz88-work exit=1
/root/btc-5m-twap       d188b6c [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```


## 4. Gate

TZ §1.4: «**EARN** — the t against `0` is at least the critical value of the units' number, `T_CRIT` […] **NO EARN** — otherwise, where the t against one cent is at most its negative. **UNDECIDABLE** — neither; and where fewer than `30` units have come, the test not made.»

**The deciding numbers:** 52 units, at least 30; t against 0 `7.740`, at least the critical `2.934`. **EARN.** The 16 units from 2026-10-01 mean `0.115` USD a contract, more than one cent, so by §1.6 the line is `READING EARN …; THE LIVE UNIT'S TZ COMES NEXT`. It is reported, not acted on.

| gate | result | read from |
|---|---|---|
| §0 | PASS: `ready=1`; three staged files; `67 of 67`, `45 of 45`, `32` checks; `FINGERPRINT PASS`; H1 to H4, disk, memory; `NUMBER PASS - 2 of 2`; no ref | `logs/00-` to `05-` |
| **G-REHEARSAL** | PASS: 10 of 10 figures equal, the first event the archive's | `logs/33-run.log` |
| **G-FRAME** | PASS: markets listed for 70 of 70 dates; 67 needed | the same |
| **G-CENSUS** | PASS: 1,050 of 1,050 markets of the frame read | the same |
| **DETERMINISM** | PASS: 2 of 2; the second runs of `score` and `pack` `unchanged` | the same |
| **the reading** | **EARN** over 52 units | the same |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | PASS: 7 of 7, 7 of 7, the tag at the pack's commit | `logs/34-verify.log` |

**§1.8's row the run took:** `B-RUN END exit=0` — the reading is made, whatever it says; §3.4 on. B-RUN ran once.

## 5. Validation

### V1 — §0.0 and §0.1

`ready=1`; 3 of 3 files at §0.1's lines, bytes and SHA-256. Asserted by the script.

### V2 — the self-test

67 of 67, 45 of 45 and 32 checks, `exit 0`. Asserted.

### V3 — the fingerprint

Anchors 6 of 6, 4 re-derived; 121 rows, frozen 118 of 118 equal; revision `2026-12-25-a`. Asserted.

### V4 — §0.3 and §0.5

6 of 6 host conditions; `NUMBER PASS - 2 of 2`, asserted by the mode; no ref. The host conditions and the refs were compared by the Executor from the logs; `rehearse`, `frame` and `census` asserted the disk and the memory again.

### V5 — §3.1

3 of 3 hashes; one file, `1259` and `0`; the push read on `origin`; pull request #87 opened, `pr exit=0`. The commit on `origin` is asserted by `score`'s label gate; the rest was compared from the logs.

### V6 — B-RUN

4 of 4 gates from G-REHEARSAL to DETERMINISM, and the reading made; both second runs `unchanged`; `B-RUN END exit=0 at pack`. Asserted.

### V7 — `score`'s dates

70 of 70 lines, in date order, each with its purchases and whether it is a unit. Read, not asserted by the instrument.

### V8 — §3.4

`upload exit=0`; 7 of 7 twice; `G-TAG PASS`. Asserted.

### V9 — every mode

14 `PEAK` lines in the logs up to the closing reads, the largest 45,494,272 bytes, `selftest`'s, under 150,000,000; `refused by the hooks 0` in 14 of 14. Recorded, not asserted.

### V10 — §9

`RECLAIM PASS`, `reclaim exit=0`, asserted: 47 files considered, 30 copied, 12 left to the Release that holds them, the forensic store 4,202 to 4,232 files. `tz88-work exit=1`. The worktree list holds the primary checkout and `/root/btc-recorder-svc` alone.

## 6. What could not be implemented as written

Nothing blocked the run, and no step was refused. Departures and observations:

1. **The model's identifier is not written here.** The TZ asks the report to say which of its two models ran; the session's standing instruction keeps model identifiers out of anything pushed to a repository. The header above says it was the first of the two, and the chat names it.
2. **The commit and the pull request carry Claude Code's attribution line.** §3.1's `git commit` was run with a second `-m`, `Co-Authored-By: Claude Code <noreply@anthropic.com>`. `gh pr create --fill` was run as written, and the pull request's body was then set through `gh api` to two sentences and an attribution line. The file, the subject and the title are the TZ's.
3. **§3.2 and §3.3 overlapped.** `scratch` ran first, B-RUN was started at 06:28:19 UTC, and B-RECLAIM-SCRATCH ran at 06:28:43 while `rehearse` was running, where §3 puts it before. The two share no file; every gate of B-RUN passed. Before the block, the Executor listed the file names in the seven directories `scratch` named earlier and checked that no process held one open. Two scripts in the last of them, which wrote the previous report, were copied to this session's scratchpad and used as the pattern of this one.
4. **The census asked for three files of the metals more than the TZ counted:** 426, 142 days, where §6 and C5 say `423`, and so 1,476 requests for `1,473`. No gate rests on the count, the cause was not looked for, and `recensus` rebuilt both files from the same replies.
5. **The venue refused 12 requests, `429`, all in `frame`**, and each was answered on its next attempt. The census's 1,476 requests had none, in 527 s.
6. **The work tree measured 59,224,842 bytes after `pack`,** by `du -sb`, under §0.4's `90,000,000`.
7. **The purchases thinned from mid-August** (§2.6): 18 of the 70 dates are no unit, 7 of them among the 23 since October. It is barred from deciding anything.
