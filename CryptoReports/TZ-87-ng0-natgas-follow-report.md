# TZ-87 report — NG0's gate: following orders of fifty contracts and more in Kalshi's daily natural gas market, by days — **NO EARN**

**Canonical filename:** `TZ-87-ng0-natgas-follow-report.md`, from the TZ's `TZ-87-ng0-natgas-follow.md`. **Executed** 2026-12-24 on the capture host, B-RUN from 20:04:09 to 20:54:30 UTC, by **Claude Opus 5.6**, the model the TZ names first (`last_served_model` `claude-opus-5-6` in the session's own record).

**For the Boss:**

1. **The reading is NO EARN: the route closes.** No robot is built for this market, and it is not looked at again by a follower's rule (TZ §1.6). GF1 and GF2's gate are not moved by it.
2. **The rule lost.** Over 132 past dates it made 3,887 purchases and lost 132.05 USD at one contract each: −3.40 cents a contract over all purchases, −4.21 cents by days, 52 of 123 days above zero. Since 2026-10-01: 752 purchases, +8.16 USD, +1.09 cents a contract, +0.38 cents by days, too little to tell from zero (t 0.24). No real money was used.
3. **Your next action:** forward this report to the Architect. Pull request #86 is merged only after the Architect's verdict.

Every figure is quoted from a line the instrument printed. Every log of `/root/tz87-work/logs/` is kept in `/root/btc-forensics/` as `tz87-work--logs--<name>` (§3, reclaim).

## 0. Fingerprint

**Map revision read:** `2026-12-24-d`. **Anchors read from map §0:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3`: each the TZ header's. `I0 fingerprint` re-derived `A2`, `A4`, `A5` and `A6` (`logs/02-fingerprint.log`):

```
[2026-12-24T20:03:32Z] SYSTEM-MAP.md 1412 lines sha256 0bbfe32e63326a53ac376d65579b345b841cd9dd1c9c707e929b9918c8eef1a7, revision ['2026-12-24-d']; the least this TZ asks 2026-12-24-d
[2026-12-24T20:03:32Z] FINGERPRINT PASS: revision 2026-12-24-d; anchors 6 of 6, 4 re-derived; 120 rows, frozen 117 of 117 equal
[2026-12-24T20:03:32Z] PEAK 37552128 bytes; refused by the hooks 0; exit 0
```

**Every row of map §0's table**, as that log printed it from the primary checkout at `main` `ca4d443`: 120 rows, 117 `frozen` and every one equal, 2 `tracked`, 1 `reported`.

| path | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,412 | 684,336 | `0bbfe32e63326a53ac376d65579b345b841cd9dd1c9c707e929b9918c8eef1a7` | reported |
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
ready=1 ; map ['2026-12-24-d']; pull request 85 merged True; 8194633728 bytes free on /var/lib, 5661691000 needed; MemAvailable 180969472, 157499106 needed; 2026-12-24T20:03:20Z
```

**§0.1**, `logs/01-stage.log`:

```
/root/tz87-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz87-work/stage/research/tz78-gf0-gas-follow.py 1394 80003 f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c
/root/tz87-work/stage/research/tz87-ng0-natgas-follow.py 975 59271 534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474
```

The self-test, `logs/01-selftest.log`, its result lines:

```
[2026-12-24T20:03:31Z] SELFTEST PASS: 67 of 67 checks
[2026-12-24T20:03:31Z] SELFTEST PASS: 45 of 45 checks
[2026-12-24T20:03:32Z] SELFTEST PASS: 24 checks of TZ-87's own
[2026-12-24T20:03:32Z] PEAK 44101632 bytes; refused by the hooks 0; exit 0
```

**§0.3**, `logs/03-host-gate.log`, whole:

```
Thu Dec 24 08:03:33 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     193680 kB
SwapTotal:       3174396 kB
SwapFree:        2462372 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8194015232
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
4171
1
/root/btc-5m-twap       ca4d443 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/f65c2469-2163-4e27-8788-e48fa68598cb/scratchpad
total 52
drwx------ 11 root root  4096 Dec 24 20:02 .
drwx------ 57 root root 12288 Dec 23 06:26 ..
drwx------  3 root root  4096 Dec 24 17:35 257b3acd-0e4f-4b60-a34a-b4dd92e70a4d
drwx------  5 root root  4096 Dec 22 21:44 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7
drwx------  4 root root  4096 Dec 24 19:51 7ffb54c6-b868-4d44-b175-03a4220fd507
drwx------  3 root root  4096 Dec 21 21:30 82ce2cfe-ef6b-4607-b58f-46c5e471d556
drwx------  3 root root  4096 Dec 24 17:35 918ac4e6-65df-4fcd-ad37-bde4653a8f3f
drwx------  3 root root  4096 Dec 24 17:35 a2b39010-f43f-473e-ba99-bd2c8c601a2e
drwx------  3 root root  4096 Dec 24 17:35 bbead565-12ff-4919-8ad8-c51873dea60c
drwx------  4 root root  4096 Dec 24 17:30 daaf7947-ff3b-4b5f-b42c-cc98e9192a97
drwx------  4 root root  4096 Dec 24 20:02 f65c2469-2163-4e27-8788-e48fa68598cb
```

H1: one path. H2: `/dev/vda2`, `31612203008`, and `10`. H3: `3.12.3`. H4: `1`. The disk: `8194015232` bytes, at least `5,661,691,000`. The memory: `193680` kB, which is `198,328,320` bytes, at least `157,499,106`, on the first read. All six PASS.

**§0.5**, `logs/05-number.log` and `logs/05-refs.log`:

```
[2026-12-24T20:03:32Z] origin/main ca4d44398e96c34f353830d95f68f71411171b29: 202 paths under CryptoTZ/ and CryptoReports/; of the number TZ-87-: ['CryptoTZ/TZ-87-ng0-natgas-follow.md'] and []
[2026-12-24T20:03:32Z] NUMBER PASS - 2 of 2
[2026-12-24T20:03:32Z] PEAK 34402304 bytes; refused by the hooks 0; exit 0
refs exit=0
```

No `tz-87` ref existed.

## 1. Input

**Read:** the TZ at `main` `ca4d443`; the map's sections, rows and items the TZ's header names, and TZ-78 §1; and, from `api.elections.kalshi.com`, anonymously, the replies below, each requested in this run and kept before use. **Nothing was re-collected** from an earlier run but the rehearsal's two events, read already, as the TZ asks. The set: 132 events, 7,657 traded markets, 7,081 of them the archive's.

| file under `/root/tz87-work/` | bytes | SHA-256 |
|---|---|---|
| `run/raw-frame-kalshi.jsonl.gz` | 674,605 | `946be27bc7319c6fd0fe58ee8c6445cae75b5498284999906a0db129dcfecfaf` |
| `run/raw-census-kalshi.jsonl.gz` | 70,830,213 | `4f9ef36b304049a62c8f6676a560a4665f5f59923e9ad22858e58621bdc949c2` |
| `run/frame-kalshi.jsonl` | 1,412,963 | `9d8e8c27c77746d2b42f2508de0271b2aba61492b0449647b027ccde0efdfc97` |
| `run/census-kalshi.jsonl` | 5,263,390 | `f758d5fd121d00a471aa4a64585d92ac69c040d08e104f4a42b1311fe1591d9b` |
| `run/score.json` | 460,481 | `d08d74dbb82ea6854a60537de2c705246f1ae451906d5ac81e4c5c4a9cafe5aa` |
| `rehearsal/raw-frame-kalshi.jsonl.gz` | 7,750 | `86d2606d5b31241897809491d348be8248adae59edfe2a8db4cc335238dc325d` |
| `rehearsal/raw-census-kalshi.jsonl.gz` | 539,317 | `26aecc799a15aca64e60cdfaae9b67bcb261e738b7a4e215c8a219dd8637e5a1` |
| `rehearsal/frame-kalshi.jsonl` | 14,384 | `50ecd169f46d1d93efbeea21c773bc69c9207faaafc281f869d281253c8134d5` |
| `rehearsal/census-kalshi.jsonl` | 50,426 | `594d8b3e66761dd6a43c1b84fe1ce393074434dc3db084fec2c4c8d0b8fd5044` |
| `state.json` | 4,861 | `184fc97ed1d883ac922f6f16a00f9f6586d2dc7dd5d1bc3da3915a7f1cad4d8e` |
| `read-ledger.jsonl` | 1,709 | `05853b1ad575d1a5717253584f9d3a881936804b7e65e994b64e2fce71f1e44f` |
| `release-set.json` | 1,227 | `49b733403f535a5de7bb815af769fb8922ddb0683cfdf9d90a2f0307ce03e871` |
| `release-notes.md` | 436 | `9e29120b7f837277631984970c0539fd6b6ed66685d5aaafe8f3f4b5cd1c4519` |
| `verify.json` | 2,289 | `fb2dda3a2750b484e3630cb2adab85968619e9853bf3ef0a2119378178282224` |

`run/frame-kalshi.jsonl` and `run/census-kalshi.jsonl` hold 7,657 lines each, one a market. The logs, each kept in the forensic store:

| log | bytes | SHA-256 |
|---|---|---|
| `logs/00-ready.log` | 178 | `057dea07df19d406beba79f44f5881d8a3d61d9d7ca651cadd5edcc51a1b0493` |
| `logs/01-selftest.log` | 20,168 | `7413f1f713382f5431cab778f81f2d70e0aa2dc0be25dbf0099b7b6682726a0e` |
| `logs/01-stage.log` | 391 | `8c16f567c0387c8b9b1aa92934c8667e8d764c30c283da4ae58b251382d89cc0` |
| `logs/02-fingerprint.log` | 21,733 | `ea879dd518b18b4152d52352828ca03a6fa4012d62a17e41342c7593d7899a18` |
| `logs/03-host-gate.log` | 1,307 | `208d0b288b70b381e11da27f5bca9cd7825e2b196de416a4f95fc2b7704a2a33` |
| `logs/05-number.log` | 311 | `a66342599780cc9301fe767cad6a8574dd3d0f3e5a412efc93ea3f41fc26be3f` |
| `logs/05-refs.log` | 12 | `e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361` |
| `logs/31-branch.log` | 1,761 | `2c9b553d7a9b9c8d2ec7b52fd399e144140851b6c109394b4ebd365e6625b0b0` |
| `logs/31-pr.log` | 66 | `6f4b0633528f2b193ccde54374b564b4692c4ec5d37ad9bc3562a76a956bd204` |
| `logs/32-reclaim-scratch.log` | 900 | `f464fa7d47477d856687bb70d9477501772924a39f597a912fd87ecb3c3236a2` |
| `logs/32-scratch.log` | 1,333 | `13d586b90d3bf9a9c65810b816ce66e468791fb1a696eacc41360ae05d147089` |
| `logs/33-run.log` | 55,201 | `ca0c35f2b9fe8f44637de6e906f67421bc967df2fd965ba8fcf07f5e2b2f859a` |
| `logs/34-upload.log` | 124 | `99847bb958409b29eb921f13173b66017d5e8eb1d5c522ebada285fb535d652b` |
| `logs/34-verify.log` | 1,999 | `e5155e63f884cdc834d70ce393834a903f2006e9026b1de9c9f3d02f5fa61370` |
| `logs/35-host.log` | 465 | `a6afe0bdcd38d16e1c1caec39832d14199b6b142b5fb880a6fd808fe762ee011` |
| `logs/35-refs.log` | 144 | `a8e093afe15f5a50583c44c9174f0cf243dfd5b8d4b733c2f0da18f4abeff0ae` |

## 2. Measurements

All from `logs/33-run.log`.

### 2.1 The rehearsal

```
== rehearse 2026-12-24T20:04:09Z
[2026-12-24T20:04:09Z] read ledger: {"at": "2026-12-24T20:04:09Z", "at_ns": 1798142649820213626, "file_sha256": "534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474", "head": "5734187bd2e94ba9dd28a4026f5861fe56006089", "mode": "rehearse"}
[2026-12-24T20:04:09Z] MemAvailable 220692480 bytes, floor 157499106; free 8159555584 bytes, gate 5661691000
[2026-12-24T20:04:10Z] wrote /root/tz87-work/rehearsal/frame-kalshi.jsonl 14384 bytes sha256 50ecd169f46d1d93efbeea21c773bc69c9207faaafc281f869d281253c8134d5
[2026-12-24T20:04:10Z] rehearsal frame: 77 rows; others {'volume': 22}; 3 pages, 0 replayed, 3 new, 1 s; markets by day {'2026-10-12T00:00:00Z': 19, '2026-12-23T00:00:00Z': 80}
[2026-12-24T20:04:42Z] census: 33528 candles; the trades of 0 markets do not add up to their volume, 0.00 contracts of 115576.21
[2026-12-24T20:04:42Z] wrote /root/tz87-work/rehearsal/census-kalshi.jsonl 50426 bytes sha256 594d8b3e66761dd6a43c1b84fe1ce393074434dc3db084fec2c4c8d0b8fd5044
[2026-12-24T20:04:42Z] rehearsal census: 77 rows, 1556 trades, 0 block trades, 1235 orders, 304 signals, 42 fills; 124 requests, 0 replayed, 124 new, 32 s
[2026-12-24T20:04:42Z] rehearsal retries {}, requests {'api.elections.kalshi.com': 127}
[2026-12-24T20:04:42Z] G-REHEARSAL KXTXERCOTPEAKD-26OCT12 rows      19, the Architect's 19: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXTXERCOTPEAKD-26OCT12 trades    164, the Architect's 164: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXTXERCOTPEAKD-26OCT12 orders    97, the Architect's 97: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXTXERCOTPEAKD-26OCT12 signals   19, the Architect's 19: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXTXERCOTPEAKD-26OCT12 purchases 4, the Architect's 4: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXTXERCOTPEAKD-26OCT12 won       3, the Architect's 3: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXTXERCOTPEAKD-26OCT12 money     21581/1000000, the Architect's 21581/1000000: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXNATGASD-26DEC2317 rows      58, the Architect's 58: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXNATGASD-26DEC2317 trades    1392, the Architect's 1392: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXNATGASD-26DEC2317 orders    1138, the Architect's 1138: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXNATGASD-26DEC2317 signals   285, the Architect's 285: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXNATGASD-26DEC2317 purchases 38, the Architect's 38: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXNATGASD-26DEC2317 won       30, the Architect's 30: equal
[2026-12-24T20:04:42Z] G-REHEARSAL KXNATGASD-26DEC2317 money     4249139/1000000, the Architect's 4249139/1000000: equal
[2026-12-24T20:04:42Z] G-REHEARSAL the halves of the venue: {"KXNATGASD-26DEC2317": false, "KXTXERCOTPEAKD-26OCT12": true}
[2026-12-24T20:04:42Z] G-REHEARSAL PASS: 14 of 14 figures equal
[2026-12-24T20:04:42Z] PEAK 37834752 bytes; refused by the hooks 0; exit 0
```

### 2.2 The frame

The 11 lines `answered 429`, each answered on the next attempt, are left out here and stand in the log.

```
== frame 2026-12-24T20:04:42Z
[2026-12-24T20:04:42Z] read ledger: {"at": "2026-12-24T20:04:42Z", "at_ns": 1798142682162088085, "file_sha256": "534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474", "head": "5734187bd2e94ba9dd28a4026f5861fe56006089", "mode": "frame"}
[2026-12-24T20:04:42Z] MemAvailable 251097088 bytes, floor 157499106; free 8158863360 bytes, gate 5661691000
[2026-12-24T20:05:48Z] wrote /root/tz87-work/run/frame-kalshi.jsonl 1412963 bytes sha256 9d8e8c27c77746d2b42f2508de0271b2aba61492b0449647b027ccde0efdfc97
[2026-12-24T20:05:48Z] frame: 7657 rows, 7081 of them the archive's; others {'volume': 3555}; 133 requests, 0 replayed; retries {'api.elections.kalshi.com': 11}
[2026-12-24T20:05:48Z] frame: markets listed by date {"03-29": 60, "03-30": 70, "03-31": 60, "04-01": 60, "04-02": 70, "04-05": 80, "04-06": 80, "04-07": 80, "04-08": 110, "04-15": 100, "04-16": 110, "04-20": 100, "04-21": 90, "04-22": 70, "04-23": 100, "04-27": 100, "04-29": 110, "04-30": 120, "05-04": 80, "05-05": 80, "05-06": 100, "05-07": 100, "05-11": 80, "05-12": 70, "05-13": 70, "05-14": 62, "05-18": 60, "05-19": 100, "05-20": 90, "05-21": 70, "05-26": 60, "05-27": 70, "05-28": 100, "06-01": 110, "06-02": 80, "06-03": 80, "06-04": 120, "06-08": 90, "06-09": 70, "06-10": 80, "06-11": 80, "06-15": 70, "06-16": 90, "06-17": 90, "06-18": 90, "06-22": 110, "06-23": 100, "06-24": 90, "06-25": 110, "06-29": 100, "06-30": 100, "07-01": 90, "07-02": 80, "07-06": 100, "07-07": 100, "07-08": 100, "07-09": 80, "07-13": 60, "07-14": 60, "07-15": 60, "07-16": 70, "07-20": 70, "07-21": 70, "07-22": 70, "07-23": 60, "07-27": 80, "07-28": 100, "07-29": 100, "07-30": 100, "08-03": 90, "08-04": 100, "08-05": 100, "08-06": 110, "08-10": 100, "08-11": 90, "08-12": 90, "08-13": 90, "08-17": 110, "08-18": 90, "08-19": 80, "08-20": 90, "08-24": 80, "08-25": 80, "08-26": 70, "08-27": 60, "08-31": 70, "09-01": 60, "09-02": 60, "09-03": 60, "09-08": 70, "09-09": 70, "09-10": 70, "09-14": 60, "09-15": 60, "09-16": 60, "09-17": 60, "09-21": 60, "09-22": 70, "09-23": 80, "09-24": 110, "09-28": 90, "09-29": 70, "09-30": 60, "10-01": 60, "10-05": 60, "10-06": 60, "10-07": 90, "10-08": 100, "10-13": 150, "10-14": 110, "10-15": 140, "10-19": 120, "10-20": 110, "10-21": 90, "10-22": 80, "10-26": 60, "10-27": 60, "10-28": 60, "10-29": 60, "11-02": 60, "11-03": 60, "11-04": 70, "11-05": 60, "11-09": 100, "11-10": 130, "11-30": 110, "12-02": 60, "12-08": 60, "12-10": 170, "12-14": 180, "12-16": 120, "12-22": 80}
[2026-12-24T20:05:48Z] G-FRAME PASS: 7657 rows over 132 dates; dates with no market 0
[2026-12-24T20:05:48Z] PEAK 44273664 bytes; refused by the hooks 0; exit 0
```

### 2.3 The census

```
== census 2026-12-24T20:05:48Z
[2026-12-24T20:05:48Z] read ledger: {"at": "2026-12-24T20:05:48Z", "at_ns": 1798142748472327346, "file_sha256": "534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474", "head": "5734187bd2e94ba9dd28a4026f5861fe56006089", "mode": "census"}
[2026-12-24T20:05:48Z] now 2026-12-24T20:05:48Z, after 2026-12-23T00:00:00Z
[2026-12-24T20:05:48Z] MemAvailable 245121024 bytes, floor 157499106; free 8156647424 bytes, gate 5661691000
[2026-12-24T20:07:10Z] census: 10 dates of 131 in 82 s; 1079 s projected for all
[2026-12-24T20:53:33Z] census: 4262263 candles; the trades of 0 markets do not add up to their volume, 0.00 contracts of 10570403.88
[2026-12-24T20:53:33Z] wrote /root/tz87-work/run/census-kalshi.jsonl 5263390 bytes sha256 f758d5fd121d00a471aa4a64585d92ac69c040d08e104f4a42b1311fe1591d9b
[2026-12-24T20:53:33Z] kalshi census: 7657 rows, 256429 trades, 0 block trades, 215322 orders, 37381 signals, 3887 fills; 13113 requests, 0 replayed, 13113 new, 2865 s; retries {}
[2026-12-24T20:53:33Z] kalshi fills by day, label-free: {'2026-03-29T00:00:00Z': 0, '2026-03-30T00:00:00Z': 2, '2026-03-31T00:00:00Z': 8, '2026-04-01T00:00:00Z': 8, '2026-04-02T00:00:00Z': 4, '2026-04-05T00:00:00Z': 2, '2026-04-06T00:00:00Z': 12, '2026-04-07T00:00:00Z': 14, '2026-04-08T00:00:00Z': 28, '2026-04-15T00:00:00Z': 0, '2026-04-16T00:00:00Z': 10, '2026-04-20T00:00:00Z': 20, '2026-04-21T00:00:00Z': 12, '2026-04-22T00:00:00Z': 14, '2026-04-23T00:00:00Z': 27, '2026-04-27T00:00:00Z': 11, '2026-04-29T00:00:00Z': 7, '2026-04-30T00:00:00Z': 30, '2026-05-04T00:00:00Z': 45, '2026-05-05T00:00:00Z': 45, '2026-05-06T00:00:00Z': 36, '2026-05-07T00:00:00Z': 43, '2026-05-11T00:00:00Z': 26, '2026-05-12T00:00:00Z': 28, '2026-05-13T00:00:00Z': 31, '2026-05-14T00:00:00Z': 15, '2026-05-18T00:00:00Z': 27, '2026-05-19T00:00:00Z': 63, '2026-05-20T00:00:00Z': 26, '2026-05-21T00:00:00Z': 27, '2026-05-26T00:00:00Z': 33, '2026-05-27T00:00:00Z': 29, '2026-05-28T00:00:00Z': 42, '2026-06-01T00:00:00Z': 41, '2026-06-02T00:00:00Z': 14, '2026-06-03T00:00:00Z': 17, '2026-06-04T00:00:00Z': 29, '2026-06-08T00:00:00Z': 56, '2026-06-09T00:00:00Z': 41, '2026-06-10T00:00:00Z': 33, '2026-06-11T00:00:00Z': 46, '2026-06-15T00:00:00Z': 41, '2026-06-16T00:00:00Z': 50, '2026-06-17T00:00:00Z': 53, '2026-06-18T00:00:00Z': 57, '2026-06-22T00:00:00Z': 41, '2026-06-23T00:00:00Z': 47, '2026-06-24T00:00:00Z': 41, '2026-06-25T00:00:00Z': 56, '2026-06-29T00:00:00Z': 39, '2026-06-30T00:00:00Z': 49, '2026-07-01T00:00:00Z': 24, '2026-07-02T00:00:00Z': 25, '2026-07-06T00:00:00Z': 35, '2026-07-07T00:00:00Z': 41, '2026-07-08T00:00:00Z': 33, '2026-07-09T00:00:00Z': 64, '2026-07-13T00:00:00Z': 33, '2026-07-14T00:00:00Z': 36, '2026-07-15T00:00:00Z': 31, '2026-07-16T00:00:00Z': 61, '2026-07-20T00:00:00Z': 44, '2026-07-21T00:00:00Z': 35, '2026-07-22T00:00:00Z': 34, '2026-07-23T00:00:00Z': 34, '2026-07-27T00:00:00Z': 26, '2026-07-28T00:00:00Z': 46, '2026-07-29T00:00:00Z': 32, '2026-07-30T00:00:00Z': 46, '2026-08-03T00:00:00Z': 24, '2026-08-04T00:00:00Z': 42, '2026-08-05T00:00:00Z': 22, '2026-08-06T00:00:00Z': 29, '2026-08-10T00:00:00Z': 45, '2026-08-11T00:00:00Z': 35, '2026-08-12T00:00:00Z': 36, '2026-08-13T00:00:00Z': 36, '2026-08-17T00:00:00Z': 30, '2026-08-18T00:00:00Z': 30, '2026-08-19T00:00:00Z': 35, '2026-08-20T00:00:00Z': 25, '2026-08-24T00:00:00Z': 33, '2026-08-25T00:00:00Z': 29, '2026-08-26T00:00:00Z': 37, '2026-08-27T00:00:00Z': 29, '2026-08-31T00:00:00Z': 26, '2026-09-01T00:00:00Z': 28, '2026-09-02T00:00:00Z': 30, '2026-09-03T00:00:00Z': 24, '2026-09-08T00:00:00Z': 38, '2026-09-09T00:00:00Z': 24, '2026-09-10T00:00:00Z': 27, '2026-09-14T00:00:00Z': 20, '2026-09-15T00:00:00Z': 19, '2026-09-16T00:00:00Z': 17, '2026-09-17T00:00:00Z': 18, '2026-09-21T00:00:00Z': 19, '2026-09-22T00:00:00Z': 17, '2026-09-23T00:00:00Z': 19, '2026-09-24T00:00:00Z': 56, '2026-09-28T00:00:00Z': 44, '2026-09-29T00:00:00Z': 18, '2026-09-30T00:00:00Z': 18, '2026-10-01T00:00:00Z': 24, '2026-10-05T00:00:00Z': 41, '2026-10-06T00:00:00Z': 25, '2026-10-07T00:00:00Z': 33, '2026-10-08T00:00:00Z': 28, '2026-10-13T00:00:00Z': 17, '2026-10-14T00:00:00Z': 0, '2026-10-15T00:00:00Z': 24, '2026-10-19T00:00:00Z': 28, '2026-10-20T00:00:00Z': 35, '2026-10-21T00:00:00Z': 28, '2026-10-22T00:00:00Z': 31, '2026-10-26T00:00:00Z': 30, '2026-10-27T00:00:00Z': 49, '2026-10-28T00:00:00Z': 13, '2026-10-29T00:00:00Z': 25, '2026-11-02T00:00:00Z': 22, '2026-11-03T00:00:00Z': 11, '2026-11-04T00:00:00Z': 22, '2026-11-05T00:00:00Z': 15, '2026-11-09T00:00:00Z': 48, '2026-11-10T00:00:00Z': 39, '2026-11-30T00:00:00Z': 0, '2026-12-02T00:00:00Z': 0, '2026-12-10T00:00:00Z': 32, '2026-12-14T00:00:00Z': 52, '2026-12-16T00:00:00Z': 44, '2026-12-22T00:00:00Z': 36}
[2026-12-24T20:53:33Z] G-CENSUS PASS: 7657 rows read over 131 days
[2026-12-24T20:53:33Z] PEAK 53358592 bytes; refused by the hooks 0; exit 0
```

The census counts 131 days because every market listed for 2026-12-08 was untraded and is no row; `score` prints that date with 0 purchases. **Every market's trades add up to the volume the venue states:** 0.00 contracts short of 10,570,403.88.

### 2.4 The rebuild

```
== recensus 2026-12-24T20:53:33Z
[2026-12-24T20:53:33Z] read ledger: {"at": "2026-12-24T20:53:33Z", "at_ns": 1798145613282200281, "file_sha256": "534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474", "head": "5734187bd2e94ba9dd28a4026f5861fe56006089", "mode": "recensus"}
[2026-12-24T20:53:33Z] wrote /root/tz87-work/recensus/frame-kalshi.jsonl 1412963 bytes sha256 9d8e8c27c77746d2b42f2508de0271b2aba61492b0449647b027ccde0efdfc97
[2026-12-24T20:53:34Z] census: 10 dates of 131 in 1 s; 10 s projected for all
[2026-12-24T20:54:26Z] census: 4262263 candles; the trades of 0 markets do not add up to their volume, 0.00 contracts of 10570403.88
[2026-12-24T20:54:26Z] wrote /root/tz87-work/recensus/census-kalshi.jsonl 5263390 bytes sha256 f758d5fd121d00a471aa4a64585d92ac69c040d08e104f4a42b1311fe1591d9b
[2026-12-24T20:54:26Z] frame-kalshi.jsonl 9d8e8c27c77746d2b42f2508de0271b2aba61492b0449647b027ccde0efdfc97 and 9d8e8c27c77746d2b42f2508de0271b2aba61492b0449647b027ccde0efdfc97: equal
[2026-12-24T20:54:26Z] census-kalshi.jsonl f758d5fd121d00a471aa4a64585d92ac69c040d08e104f4a42b1311fe1591d9b and f758d5fd121d00a471aa4a64585d92ac69c040d08e104f4a42b1311fe1591d9b: equal
[2026-12-24T20:54:26Z] DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte
[2026-12-24T20:54:26Z] PEAK 51703808 bytes; refused by the hooks 0; exit 0
```

### 2.5 The reading

```
== score 2026-12-24T20:54:26Z
[2026-12-24T20:54:26Z] read ledger: {"at": "2026-12-24T20:54:26Z", "at_ns": 1798145666834082369, "file_sha256": "534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474", "head": "5734187bd2e94ba9dd28a4026f5861fe56006089", "mode": "score"}
[2026-12-24T20:54:27Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 5734187bd2e94ba9dd28a4026f5861fe56006089 on origin; this file 534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474, committed
[2026-12-24T20:54:27Z] LOOK at 123 units of 132 dates: mean -0.042098022220 a contract, t -3.655328 against 0, -4.523618 against one cent, critical 2.858983996; 52 units above 0
[2026-12-24T20:54:27Z] SINCE 2026-10-01: 25 units, mean 0.003788943104
[2026-12-24T20:54:27Z] wrote /root/tz87-work/run/score.json 460481 bytes sha256 d08d74dbb82ea6854a60537de2c705246f1ae451906d5ac81e4c5c4a9cafe5aa
[2026-12-24T20:54:27Z] READING NO EARN over 123 units; THE ROUTE CLOSES
[2026-12-24T20:54:27Z] PEAK 43454464 bytes; refused by the hooks 0; exit 0
```

### 2.6 The dates

132 lines, in date order: 123 units and 9 dates that are not.

```
[2026-12-24T20:54:27Z] date 2026-03-29: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-24T20:54:27Z] date 2026-03-30: 2 purchases, 1 won, money -0.6095 at one contract each - not a unit
[2026-12-24T20:54:27Z] date 2026-03-31: 8 purchases, 4 won, money -2.7392 at one contract each
[2026-12-24T20:54:27Z] date 2026-04-01: 8 purchases, 3 won, money -3.4745 at one contract each
[2026-12-24T20:54:27Z] date 2026-04-02: 4 purchases, 2 won, money -1.0090 at one contract each - not a unit
[2026-12-24T20:54:27Z] date 2026-04-05: 2 purchases, 2 won, money 0.7074 at one contract each - not a unit
[2026-12-24T20:54:27Z] date 2026-04-06: 12 purchases, 7 won, money -2.2787 at one contract each
[2026-12-24T20:54:27Z] date 2026-04-07: 14 purchases, 1 won, money -9.7637 at one contract each
[2026-12-24T20:54:27Z] date 2026-04-08: 28 purchases, 15 won, money -6.2827 at one contract each
[2026-12-24T20:54:27Z] date 2026-04-15: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-24T20:54:27Z] date 2026-04-16: 10 purchases, 8 won, money 1.8468 at one contract each
[2026-12-24T20:54:27Z] date 2026-04-20: 20 purchases, 14 won, money 0.4306 at one contract each
[2026-12-24T20:54:27Z] date 2026-04-21: 12 purchases, 7 won, money -0.8079 at one contract each
[2026-12-24T20:54:27Z] date 2026-04-22: 14 purchases, 8 won, money -2.3140 at one contract each
[2026-12-24T20:54:27Z] date 2026-04-23: 27 purchases, 14 won, money -3.5595 at one contract each
[2026-12-24T20:54:27Z] date 2026-04-27: 11 purchases, 5 won, money -2.2004 at one contract each
[2026-12-24T20:54:27Z] date 2026-04-29: 7 purchases, 5 won, money -0.0330 at one contract each
[2026-12-24T20:54:27Z] date 2026-04-30: 30 purchases, 19 won, money -2.6498 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-04: 45 purchases, 29 won, money -0.9478 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-05: 45 purchases, 31 won, money -1.0900 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-06: 36 purchases, 24 won, money -0.5742 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-07: 43 purchases, 22 won, money -10.3218 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-11: 26 purchases, 9 won, money -9.4898 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-12: 28 purchases, 17 won, money -2.9644 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-13: 31 purchases, 25 won, money 4.4436 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-14: 15 purchases, 7 won, money -4.0198 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-18: 27 purchases, 23 won, money 3.1323 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-19: 63 purchases, 36 won, money -6.8529 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-20: 26 purchases, 14 won, money -3.4880 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-21: 27 purchases, 17 won, money -1.5117 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-26: 33 purchases, 25 won, money 2.9951 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-27: 29 purchases, 14 won, money -4.2600 at one contract each
[2026-12-24T20:54:27Z] date 2026-05-28: 42 purchases, 23 won, money -7.2423 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-01: 41 purchases, 21 won, money -7.0186 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-02: 14 purchases, 10 won, money 0.6377 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-03: 17 purchases, 10 won, money -3.2713 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-04: 29 purchases, 20 won, money -2.0739 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-08: 56 purchases, 40 won, money -1.0903 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-09: 41 purchases, 32 won, money 2.3789 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-10: 33 purchases, 25 won, money 1.5399 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-11: 46 purchases, 30 won, money -1.5686 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-15: 41 purchases, 29 won, money 0.3748 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-16: 50 purchases, 33 won, money -2.5052 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-17: 53 purchases, 33 won, money -3.4087 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-18: 57 purchases, 40 won, money -0.2127 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-22: 41 purchases, 26 won, money -2.0838 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-23: 47 purchases, 28 won, money -5.5635 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-24: 41 purchases, 28 won, money -0.2172 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-25: 56 purchases, 41 won, money 2.5026 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-29: 39 purchases, 22 won, money -7.0147 at one contract each
[2026-12-24T20:54:27Z] date 2026-06-30: 49 purchases, 40 won, money 2.7835 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-01: 24 purchases, 19 won, money 0.9776 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-02: 25 purchases, 19 won, money 1.2568 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-06: 35 purchases, 29 won, money 3.5795 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-07: 41 purchases, 30 won, money 0.7367 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-08: 33 purchases, 20 won, money -3.2569 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-09: 64 purchases, 40 won, money -4.6337 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-13: 33 purchases, 22 won, money 0.2510 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-14: 36 purchases, 27 won, money 1.4874 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-15: 31 purchases, 22 won, money 2.4100 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-16: 61 purchases, 45 won, money 0.1413 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-20: 44 purchases, 31 won, money 0.2791 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-21: 35 purchases, 27 won, money 3.0765 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-22: 34 purchases, 26 won, money 2.5283 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-23: 34 purchases, 30 won, money 3.9415 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-27: 26 purchases, 19 won, money 0.0107 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-28: 46 purchases, 35 won, money 1.1624 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-29: 32 purchases, 24 won, money 2.2645 at one contract each
[2026-12-24T20:54:27Z] date 2026-07-30: 46 purchases, 34 won, money 0.3332 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-03: 24 purchases, 21 won, money 4.3114 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-04: 42 purchases, 28 won, money -2.0809 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-05: 22 purchases, 17 won, money 1.1117 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-06: 29 purchases, 23 won, money 1.6514 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-10: 45 purchases, 28 won, money -6.0979 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-11: 35 purchases, 25 won, money -0.3968 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-12: 36 purchases, 31 won, money 4.3827 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-13: 36 purchases, 23 won, money -2.7326 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-17: 30 purchases, 22 won, money -0.3384 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-18: 30 purchases, 17 won, money -5.9342 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-19: 35 purchases, 19 won, money -8.5990 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-20: 25 purchases, 18 won, money -0.5136 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-24: 33 purchases, 23 won, money -2.2766 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-25: 29 purchases, 22 won, money -0.5486 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-26: 37 purchases, 29 won, money 0.4132 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-27: 29 purchases, 19 won, money -1.9883 at one contract each
[2026-12-24T20:54:27Z] date 2026-08-31: 26 purchases, 16 won, money -3.2638 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-01: 28 purchases, 17 won, money -4.1829 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-02: 30 purchases, 20 won, money -3.9441 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-03: 24 purchases, 16 won, money -1.3618 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-08: 38 purchases, 26 won, money -3.5590 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-09: 24 purchases, 14 won, money -3.1708 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-10: 27 purchases, 17 won, money -2.4243 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-14: 20 purchases, 14 won, money -0.9079 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-15: 19 purchases, 15 won, money 0.1442 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-16: 17 purchases, 14 won, money 0.5618 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-17: 18 purchases, 11 won, money -2.2345 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-21: 19 purchases, 15 won, money 0.6110 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-22: 17 purchases, 11 won, money -2.8475 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-23: 19 purchases, 18 won, money 2.5762 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-24: 56 purchases, 33 won, money -9.2073 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-28: 44 purchases, 24 won, money -4.2408 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-29: 18 purchases, 14 won, money -0.8416 at one contract each
[2026-12-24T20:54:27Z] date 2026-09-30: 18 purchases, 18 won, money 3.9083 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-01: 24 purchases, 16 won, money -1.7814 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-05: 41 purchases, 31 won, money 1.8782 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-06: 25 purchases, 20 won, money 1.2846 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-07: 33 purchases, 26 won, money 0.7226 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-08: 28 purchases, 19 won, money -1.2339 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-13: 17 purchases, 13 won, money 0.7559 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-14: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-24T20:54:27Z] date 2026-10-15: 24 purchases, 19 won, money -1.2625 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-19: 28 purchases, 21 won, money 1.1202 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-20: 35 purchases, 25 won, money -0.7919 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-21: 28 purchases, 22 won, money 0.0938 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-22: 31 purchases, 24 won, money 0.3662 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-26: 30 purchases, 23 won, money 1.4322 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-27: 49 purchases, 33 won, money -2.7881 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-28: 13 purchases, 7 won, money -2.6064 at one contract each
[2026-12-24T20:54:27Z] date 2026-10-29: 25 purchases, 14 won, money -4.2287 at one contract each
[2026-12-24T20:54:27Z] date 2026-11-02: 22 purchases, 16 won, money 0.0098 at one contract each
[2026-12-24T20:54:27Z] date 2026-11-03: 11 purchases, 9 won, money 1.4723 at one contract each
[2026-12-24T20:54:27Z] date 2026-11-04: 22 purchases, 18 won, money 1.4074 at one contract each
[2026-12-24T20:54:27Z] date 2026-11-05: 15 purchases, 9 won, money -0.7354 at one contract each
[2026-12-24T20:54:27Z] date 2026-11-09: 48 purchases, 40 won, money 5.8008 at one contract each
[2026-12-24T20:54:27Z] date 2026-11-10: 39 purchases, 28 won, money -0.0153 at one contract each
[2026-12-24T20:54:27Z] date 2026-11-30: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-24T20:54:27Z] date 2026-12-02: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-24T20:54:27Z] date 2026-12-08: 0 purchases, 0 won, money 0.0000 at one contract each - not a unit
[2026-12-24T20:54:27Z] date 2026-12-10: 32 purchases, 28 won, money 2.4266 at one contract each
[2026-12-24T20:54:27Z] date 2026-12-14: 52 purchases, 38 won, money 0.9650 at one contract each
[2026-12-24T20:54:27Z] date 2026-12-16: 44 purchases, 36 won, money 4.6008 at one contract each
[2026-12-24T20:54:27Z] date 2026-12-22: 36 purchases, 24 won, money -0.7318 at one contract each
```

### 2.7 Barred: the parts and the variants, which decide nothing

```
[2026-12-24T20:54:27Z] barred, parts: settled on the future, to 2026-08-30: {"a_contract": "-0.0396", "above_0": 32, "dates": 85, "mean": "-0.0534", "money": "-105.83", "purchases": 2673, "t": "-3.37", "units": 80, "won": 1803, "worst": "-10.32"}
[2026-12-24T20:54:27Z] barred, parts: settled on Pyth's index, from 2026-08-31: {"a_contract": "-0.0216", "above_0": 20, "dates": 47, "mean": "-0.0210", "money": "-26.22", "purchases": 1214, "t": "-1.46", "units": 43, "won": 872, "worst": "-9.21"}
[2026-12-24T20:54:27Z] barred, parts: from 2026-10-01: {"a_contract": "0.0109", "above_0": 15, "dates": 29, "mean": "0.0038", "money": "8.16", "purchases": 752, "t": "0.24", "units": 25, "won": 559, "worst": "-4.23"}
[2026-12-24T20:54:27Z] barred, parts: 2026-03: {"a_contract": "-0.3349", "dates": 3, "money": "-3.35", "purchases": 10, "units": 1, "won": 5}
[2026-12-24T20:54:27Z] barred, parts: 2026-04: {"a_contract": "-0.1577", "above_0": 2, "dates": 15, "mean": "-0.1664", "money": "-31.39", "purchases": 199, "t": "-2.55", "units": 12, "won": 110, "worst": "-9.76"}
[2026-12-24T20:54:27Z] barred, parts: 2026-05: {"a_contract": "-0.0818", "above_0": 3, "dates": 15, "mean": "-0.0872", "money": "-42.19", "purchases": 516, "t": "-2.36", "units": 15, "won": 316, "worst": "-10.32"}
[2026-12-24T20:54:27Z] barred, parts: 2026-06: {"a_contract": "-0.0344", "above_0": 6, "dates": 18, "mean": "-0.0389", "money": "-25.81", "purchases": 751, "t": "-2.01", "units": 18, "won": 508, "worst": "-7.02"}
[2026-12-24T20:54:27Z] barred, parts: 2026-07: {"a_contract": "0.0243", "above_0": 16, "dates": 18, "mean": "0.0310", "money": "16.55", "purchases": 680, "t": "2.35", "units": 18, "won": 499, "worst": "-4.63"}
[2026-12-24T20:54:27Z] barred, parts: 2026-08: {"a_contract": "-0.0422", "above_0": 5, "dates": 17, "mean": "-0.0359", "money": "-22.90", "purchases": 543, "t": "-1.38", "units": 17, "won": 381, "worst": "-8.60"}
[2026-12-24T20:54:27Z] barred, parts: 2026-09: {"a_contract": "-0.0714", "above_0": 5, "dates": 17, "mean": "-0.0513", "money": "-31.12", "purchases": 436, "t": "-1.97", "units": 17, "won": 297, "worst": "-9.21"}
[2026-12-24T20:54:27Z] barred, parts: 2026-10: {"a_contract": "-0.0163", "above_0": 8, "dates": 16, "mean": "-0.0236", "money": "-7.04", "purchases": 431, "t": "-1.17", "units": 15, "won": 313, "worst": "-4.23"}
[2026-12-24T20:54:27Z] barred, parts: 2026-11: {"a_contract": "0.0506", "above_0": 4, "dates": 7, "mean": "0.0449", "money": "7.94", "purchases": 157, "t": "1.50", "units": 6, "won": 120, "worst": "-0.74"}
[2026-12-24T20:54:27Z] barred, parts: 2026-12: {"a_contract": "0.0443", "above_0": 3, "dates": 6, "mean": "0.0447", "money": "7.26", "purchases": 164, "t": "1.59", "units": 4, "won": 126, "worst": "-0.73"}
[2026-12-24T20:54:27Z] barred, variants: the rule: {"a_contract": "-0.0340", "above_0": 52, "dates": 132, "mean": "-0.0421", "money": "-132.05", "purchases": 3887, "t": "-3.66", "units": 123, "won": 2675, "worst": "-10.32"}
[2026-12-24T20:54:27Z] barred, variants: from 10 contracts, GF0's rule: {"a_contract": "-0.0322", "above_0": 49, "dates": 132, "mean": "-0.0345", "money": "-187.16", "purchases": 5815, "t": "-4.02", "units": 126, "won": 3938, "worst": "-11.89"}
[2026-12-24T20:54:27Z] barred, variants: from 25 contracts: {"a_contract": "-0.0364", "above_0": 45, "dates": 132, "mean": "-0.0390", "money": "-176.85", "purchases": 4859, "t": "-4.02", "units": 124, "won": 3286, "worst": "-12.17"}
[2026-12-24T20:54:27Z] barred, variants: from 100 contracts: {"a_contract": "-0.0224", "above_0": 46, "dates": 132, "mean": "-0.0302", "money": "-62.21", "purchases": 2779, "t": "-2.44", "units": 120, "won": 1953, "worst": "-10.17"}
[2026-12-24T20:54:27Z] barred, variants: ten minutes: {"a_contract": "-0.0318", "above_0": 50, "dates": 132, "mean": "-0.0394", "money": "-113.35", "purchases": 3560, "t": "-3.44", "units": 122, "won": 2463, "worst": "-10.70"}
[2026-12-24T20:54:27Z] barred, variants: an hour: {"a_contract": "-0.0329", "above_0": 52, "dates": 132, "mean": "-0.0391", "money": "-132.65", "purchases": 4031, "t": "-3.61", "units": 123, "won": 2779, "worst": "-10.19"}
[2026-12-24T20:54:27Z] barred, variants: asks under 0.80: {"a_contract": "-0.0379", "above_0": 47, "dates": 132, "mean": "-0.0425", "money": "-116.76", "purchases": 3084, "t": "-3.77", "units": 121, "won": 1930, "worst": "-7.41"}
```

### 2.8 The second runs, and the pack

`score`'s second run printed the same dates, parts, variants, look and reading; its closing lines, then both runs of `pack`:

```
== score 2026-12-24T20:54:27Z
[2026-12-24T20:54:27Z] read ledger: {"at": "2026-12-24T20:54:27Z", "at_ns": 1798145667899794992, "file_sha256": "534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474", "head": "5734187bd2e94ba9dd28a4026f5861fe56006089", "mode": "score"}
[2026-12-24T20:54:28Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 5734187bd2e94ba9dd28a4026f5861fe56006089 on origin; this file 534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474, committed
[2026-12-24T20:54:28Z] LOOK at 123 units of 132 dates: mean -0.042098022220 a contract, t -3.655328 against 0, -4.523618 against one cent, critical 2.858983996; 52 units above 0
[2026-12-24T20:54:28Z] SINCE 2026-10-01: 25 units, mean 0.003788943104
[2026-12-24T20:54:28Z] unchanged /root/tz87-work/run/score.json 460481 bytes sha256 d08d74dbb82ea6854a60537de2c705246f1ae451906d5ac81e4c5c4a9cafe5aa
[2026-12-24T20:54:28Z] READING NO EARN over 123 units; THE ROUTE CLOSES
[2026-12-24T20:54:28Z] PEAK 43458560 bytes; refused by the hooks 0; exit 0
== pack 2026-12-24T20:54:28Z
[2026-12-24T20:54:29Z] read ledger: {"at": "2026-12-24T20:54:29Z", "at_ns": 1798145669094511706, "file_sha256": "534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474", "head": "5734187bd2e94ba9dd28a4026f5861fe56006089", "mode": "pack"}
[2026-12-24T20:54:29Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 5734187bd2e94ba9dd28a4026f5861fe56006089 on origin; this file 534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474, committed
[2026-12-24T20:54:29Z] wrote /root/tz87-work/release/tz87-frame.jsonl.gz 62406 bytes sha256 471338e01a4fc4dd01fe4f87bf9d279899892658f014a5b3ba129d417ac264b5
[2026-12-24T20:54:29Z] asset tz87-frame.jsonl.gz                            62406 bytes sha256 471338e01a4fc4dd01fe4f87bf9d279899892658f014a5b3ba129d417ac264b5
[2026-12-24T20:54:29Z] wrote /root/tz87-work/release/tz87-census.jsonl.gz 757191 bytes sha256 a01bf11975c6f409d846557c27199ff241e90beeffc98c03a0cd8cfe1d6598d3
[2026-12-24T20:54:29Z] asset tz87-census.jsonl.gz                          757191 bytes sha256 a01bf11975c6f409d846557c27199ff241e90beeffc98c03a0cd8cfe1d6598d3
[2026-12-24T20:54:29Z] asset tz87-raw-frame.jsonl.gz                       674605 bytes sha256 946be27bc7319c6fd0fe58ee8c6445cae75b5498284999906a0db129dcfecfaf
[2026-12-24T20:54:29Z] asset tz87-raw-census.jsonl.gz                    70830213 bytes sha256 4f9ef36b304049a62c8f6676a560a4665f5f59923e9ad22858e58621bdc949c2
[2026-12-24T20:54:29Z] asset tz87-score.json                               460481 bytes sha256 d08d74dbb82ea6854a60537de2c705246f1ae451906d5ac81e4c5c4a9cafe5aa
[2026-12-24T20:54:29Z] asset tz87-rehearsal-raw-frame.jsonl.gz               7750 bytes sha256 86d2606d5b31241897809491d348be8248adae59edfe2a8db4cc335238dc325d
[2026-12-24T20:54:29Z] asset tz87-rehearsal-raw-census.jsonl.gz            539317 bytes sha256 26aecc799a15aca64e60cdfaae9b67bcb261e738b7a4e215c8a219dd8637e5a1
[2026-12-24T20:54:29Z] wrote /root/tz87-work/release-set.json 1227 bytes sha256 49b733403f535a5de7bb815af769fb8922ddb0683cfdf9d90a2f0307ce03e871
[2026-12-24T20:54:29Z] wrote /root/tz87-work/release-notes.md 436 bytes sha256 9e29120b7f837277631984970c0539fd6b6ed66685d5aaafe8f3f4b5cd1c4519
[2026-12-24T20:54:29Z] PACK: 7 assets, 73331963 bytes, at commit 5734187bd2e94ba9dd28a4026f5861fe56006089; set sha256 49b733403f535a5de7bb815af769fb8922ddb0683cfdf9d90a2f0307ce03e871
[2026-12-24T20:54:29Z] PEAK 34156544 bytes; refused by the hooks 0; exit 0
== pack 2026-12-24T20:54:29Z
[2026-12-24T20:54:29Z] read ledger: {"at": "2026-12-24T20:54:29Z", "at_ns": 1798145669907329928, "file_sha256": "534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474", "head": "5734187bd2e94ba9dd28a4026f5861fe56006089", "mode": "pack"}
[2026-12-24T20:54:30Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 5734187bd2e94ba9dd28a4026f5861fe56006089 on origin; this file 534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474, committed
[2026-12-24T20:54:30Z] unchanged /root/tz87-work/release/tz87-frame.jsonl.gz 62406 bytes sha256 471338e01a4fc4dd01fe4f87bf9d279899892658f014a5b3ba129d417ac264b5
[2026-12-24T20:54:30Z] asset tz87-frame.jsonl.gz                            62406 bytes sha256 471338e01a4fc4dd01fe4f87bf9d279899892658f014a5b3ba129d417ac264b5
[2026-12-24T20:54:30Z] unchanged /root/tz87-work/release/tz87-census.jsonl.gz 757191 bytes sha256 a01bf11975c6f409d846557c27199ff241e90beeffc98c03a0cd8cfe1d6598d3
[2026-12-24T20:54:30Z] asset tz87-census.jsonl.gz                          757191 bytes sha256 a01bf11975c6f409d846557c27199ff241e90beeffc98c03a0cd8cfe1d6598d3
[2026-12-24T20:54:30Z] asset tz87-raw-frame.jsonl.gz                       674605 bytes sha256 946be27bc7319c6fd0fe58ee8c6445cae75b5498284999906a0db129dcfecfaf
[2026-12-24T20:54:30Z] asset tz87-raw-census.jsonl.gz                    70830213 bytes sha256 4f9ef36b304049a62c8f6676a560a4665f5f59923e9ad22858e58621bdc949c2
[2026-12-24T20:54:30Z] asset tz87-score.json                               460481 bytes sha256 d08d74dbb82ea6854a60537de2c705246f1ae451906d5ac81e4c5c4a9cafe5aa
[2026-12-24T20:54:30Z] asset tz87-rehearsal-raw-frame.jsonl.gz               7750 bytes sha256 86d2606d5b31241897809491d348be8248adae59edfe2a8db4cc335238dc325d
[2026-12-24T20:54:30Z] asset tz87-rehearsal-raw-census.jsonl.gz            539317 bytes sha256 26aecc799a15aca64e60cdfaae9b67bcb261e738b7a4e215c8a219dd8637e5a1
[2026-12-24T20:54:30Z] unchanged /root/tz87-work/release-set.json 1227 bytes sha256 49b733403f535a5de7bb815af769fb8922ddb0683cfdf9d90a2f0307ce03e871
[2026-12-24T20:54:30Z] unchanged /root/tz87-work/release-notes.md 436 bytes sha256 9e29120b7f837277631984970c0539fd6b6ed66685d5aaafe8f3f4b5cd1c4519
[2026-12-24T20:54:30Z] PACK: 7 assets, 73331963 bytes, at commit 5734187bd2e94ba9dd28a4026f5861fe56006089; set sha256 49b733403f535a5de7bb815af769fb8922ddb0683cfdf9d90a2f0307ce03e871
[2026-12-24T20:54:30Z] PEAK 34287616 bytes; refused by the hooks 0; exit 0
B-RUN END exit=0 at pack
```

## 3. Publication

- **Branch** `tz-87-ng0-natgas-follow`, commit `5734187bd2e94ba9dd28a4026f5861fe56006089`, one new file, `975` lines, byte for byte Appendix A. **Pull request** https://github.com/seahomebatumi-ai/btc-5m-twap/pull/86, open, not merged.
- **Release** `tz-87-ng0-inputs`, on the lightweight tag at that commit, not the latest: 7 assets, 73,331,963 bytes.

`logs/31-branch.log`, its deciding lines:

```
534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474  research/tz87-ng0-natgas-follow.py
f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c  research/tz78-gf0-gas-follow.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  research/tz56-k0-favourite.py
975	0	research/tz87-ng0-natgas-follow.py
push exit=0
5734187bd2e94ba9dd28a4026f5861fe56006089	refs/heads/tz-87-ng0-natgas-follow
5734187bd2e94ba9dd28a4026f5861fe56006089
```

`logs/31-pr.log`, `logs/34-upload.log`, `logs/34-verify.log`:

```
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/86
pr exit=0
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-87-ng0-inputs
upload exit=0
Thu Dec 24 08:54:49 PM UTC 2026
[2026-12-24T20:56:54Z] V tz87-frame.jsonl.gz                          api True digest sha256:471338e01a4fc4dd01fe4f87bf9d279899892658f014a5b3ba129d417ac264b5 download True 62406 bytes
[2026-12-24T20:56:54Z] V tz87-census.jsonl.gz                         api True digest sha256:a01bf11975c6f409d846557c27199ff241e90beeffc98c03a0cd8cfe1d6598d3 download True 757191 bytes
[2026-12-24T20:56:55Z] V tz87-raw-frame.jsonl.gz                      api True digest sha256:946be27bc7319c6fd0fe58ee8c6445cae75b5498284999906a0db129dcfecfaf download True 674605 bytes
[2026-12-24T20:56:58Z] V tz87-raw-census.jsonl.gz                     api True digest sha256:4f9ef36b304049a62c8f6676a560a4665f5f59923e9ad22858e58621bdc949c2 download True 70830213 bytes
[2026-12-24T20:56:58Z] V tz87-score.json                              api True digest sha256:d08d74dbb82ea6854a60537de2c705246f1ae451906d5ac81e4c5c4a9cafe5aa download True 460481 bytes
[2026-12-24T20:56:59Z] V tz87-rehearsal-raw-frame.jsonl.gz            api True digest sha256:86d2606d5b31241897809491d348be8248adae59edfe2a8db4cc335238dc325d download True 7750 bytes
[2026-12-24T20:56:59Z] V tz87-rehearsal-raw-census.jsonl.gz           api True digest sha256:26aecc799a15aca64e60cdfaae9b67bcb261e738b7a4e215c8a219dd8637e5a1 download True 539317 bytes
[2026-12-24T20:57:00Z] tag tz-87-ng0-inputs on origin: [['5734187bd2e94ba9dd28a4026f5861fe56006089', 'refs/tags/tz-87-ng0-inputs']]; the pack's commit 5734187bd2e94ba9dd28a4026f5861fe56006089; the Release's target 5734187bd2e94ba9dd28a4026f5861fe56006089; assets beyond the set []
[2026-12-24T20:57:00Z] wrote /root/tz87-work/verify.json 2289 bytes sha256 fb2dda3a2750b484e3630cb2adab85968619e9853bf3ef0a2119378178282224
[2026-12-24T20:57:00Z] G-UPLOAD PASS: 7 of 7 assets by name, size, state and digest; G-DOWNLOAD PASS: 7 of 7 downloads, 73331963 bytes; G-TAG PASS: tz-87-ng0-inputs at 5734187bd2e94ba9dd28a4026f5861fe56006089
[2026-12-24T20:57:00Z] PEAK 36786176 bytes; refused by the hooks 0; exit 0
```

Each asset's local SHA-256 is §2.8's `asset` line, and equals the API's digest and the anonymous download's.

**The §4.2 separation self-check,** read after the upload and before this report's commit:

```
$ git rev-list origin/main | grep -c 5734187bd2e94ba9dd28a4026f5861fe56006089
0
$ git diff --name-only origin/main origin/tz-87-ng0-natgas-follow
research/tz87-ng0-natgas-follow.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(nothing)
```

**The closing reads,** `logs/35-host.log` and `logs/35-refs.log`:

```
Thu Dec 24 08:57:00 PM UTC 2026
1
2026-08-02 07:24:32
MemTotal:         978640 kB
MemAvailable:     211408 kB
SwapTotal:       3174396 kB
SwapFree:        2443164 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8069525504
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
4172
1
/root/btc-5m-twap       ca4d443 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz87-work/wt      5734187 [tz-87-ng0-natgas-follow]
5734187bd2e94ba9dd28a4026f5861fe56006089	refs/heads/tz-87-ng0-natgas-follow
5734187bd2e94ba9dd28a4026f5861fe56006089	refs/tags/tz-87-ng0-inputs
```

**The directories beside the session,** `logs/32-scratch.log` and `logs/32-reclaim-scratch.log`; the Executor ran B-RECLAIM-SCRATCH, refused nothing:

```
[2026-12-24T20:03:53Z] running 2952019 started 2026-12-21T21:30:45Z claude
[2026-12-24T20:03:53Z] running 2952029 started 2026-12-21T21:30:47Z claude
[2026-12-24T20:03:53Z] running 2952038 started 2026-12-21T21:30:48Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-24T20:03:53Z] running 2952064 started 2026-12-21T21:30:50Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-24T20:03:53Z] 257b3acd-0e4f-4b60-a34a-b4dd92e70a4d born 2026-12-24T17:35:24Z: earlier
[2026-12-24T20:03:53Z] 5f05e2cb-1416-5537-bd66-5e08e0bfe2e7 born 2026-12-21T21:30:51Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-24T20:03:53Z] 7ffb54c6-b868-4d44-b175-03a4220fd507 born 2026-12-24T19:51:25Z: earlier
[2026-12-24T20:03:53Z] 82ce2cfe-ef6b-4607-b58f-46c5e471d556 born 2026-12-21T21:30:50Z: live, process [2952019, 2952029, 2952038, 2952064]
[2026-12-24T20:03:53Z] 918ac4e6-65df-4fcd-ad37-bde4653a8f3f born 2026-12-24T17:35:24Z: earlier
[2026-12-24T20:03:53Z] a2b39010-f43f-473e-ba99-bd2c8c601a2e born 2026-12-24T17:35:24Z: earlier
[2026-12-24T20:03:53Z] bbead565-12ff-4919-8ad8-c51873dea60c born 2026-12-24T17:35:24Z: earlier
[2026-12-24T20:03:53Z] daaf7947-ff3b-4b5f-b42c-cc98e9192a97 born 2026-12-24T17:30:07Z: earlier
[2026-12-24T20:03:53Z] PEAK 34291712 bytes; refused by the hooks 0; exit 0
Thu Dec 24 08:04:09 PM UTC 2026
earlier: 6
[2026-12-24T20:04:09Z] reclaim: 5991 report tokens; forensic store holds 4171 files; the Release tz-87-ng0-inputs proved 0 assets
[2026-12-24T20:04:09Z] R copied 0d75220915a034509566b47c3e9e571db59a2e81d44d35d63dd2d69f1608561b /root/btc-forensics/daaf7947-ff3b-4b5f-b42c-cc98e9192a97--scratchpad--print.tmp
[2026-12-24T20:04:09Z] RECLAIM PASS: 20 files considered, 1 named by a report, 0 kept by name, 1 copied, 0 already held, 0 left to the Release tz-87-ng0-inputs that holds them; forensic store 4171 -> 4172 files
[2026-12-24T20:04:09Z] PEAK 34557952 bytes; refused by the hooks 0; exit 0
257b3acd-0e4f-4b60-a34a-b4dd92e70a4d exit=1
7ffb54c6-b868-4d44-b175-03a4220fd507 exit=1
918ac4e6-65df-4fcd-ad37-bde4653a8f3f exit=1
a2b39010-f43f-473e-ba99-bd2c8c601a2e exit=1
bbead565-12ff-4919-8ad8-c51873dea60c exit=1
daaf7947-ff3b-4b5f-b42c-cc98e9192a97 exit=1
```

### Reclaim (TZ §9)

**B-RECLAIM**, whole and unfiltered; the Executor ran it:

```
Thu Dec 24 08:58:05 PM UTC 2026
[2026-12-24T20:58:05Z] reclaim: 6034 report tokens; forensic store holds 4172 files; the Release tz-87-ng0-inputs proved 7 assets
[2026-12-24T20:58:05Z] reclaim: /root/tz87-work/wt skipped: no file but its HEAD's, and HEAD 5734187bd2e94ba9dd28a4026f5861fe56006089 is its upstream's
[2026-12-24T20:58:05Z] R copied 05853b1ad575d1a5717253584f9d3a881936804b7e65e994b64e2fce71f1e44f /root/btc-forensics/tz87-work--read-ledger.jsonl
[2026-12-24T20:58:05Z] R copied 9e29120b7f837277631984970c0539fd6b6ed66685d5aaafe8f3f4b5cd1c4519 /root/btc-forensics/tz87-work--release-notes.md
[2026-12-24T20:58:05Z] R copied 49b733403f535a5de7bb815af769fb8922ddb0683cfdf9d90a2f0307ce03e871 /root/btc-forensics/tz87-work--release-set.json
[2026-12-24T20:58:05Z] R copied 184fc97ed1d883ac922f6f16a00f9f6586d2dc7dd5d1bc3da3915a7f1cad4d8e /root/btc-forensics/tz87-work--state.json
[2026-12-24T20:58:05Z] R copied fb2dda3a2750b484e3630cb2adab85968619e9853bf3ef0a2119378178282224 /root/btc-forensics/tz87-work--verify.json
[2026-12-24T20:58:05Z] R copied 057dea07df19d406beba79f44f5881d8a3d61d9d7ca651cadd5edcc51a1b0493 /root/btc-forensics/tz87-work--logs--00-ready.log
[2026-12-24T20:58:05Z] R copied 7413f1f713382f5431cab778f81f2d70e0aa2dc0be25dbf0099b7b6682726a0e /root/btc-forensics/tz87-work--logs--01-selftest.log
[2026-12-24T20:58:05Z] R copied 8c16f567c0387c8b9b1aa92934c8667e8d764c30c283da4ae58b251382d89cc0 /root/btc-forensics/tz87-work--logs--01-stage.log
[2026-12-24T20:58:05Z] R copied ea879dd518b18b4152d52352828ca03a6fa4012d62a17e41342c7593d7899a18 /root/btc-forensics/tz87-work--logs--02-fingerprint.log
[2026-12-24T20:58:05Z] R copied 208d0b288b70b381e11da27f5bca9cd7825e2b196de416a4f95fc2b7704a2a33 /root/btc-forensics/tz87-work--logs--03-host-gate.log
[2026-12-24T20:58:05Z] R copied a66342599780cc9301fe767cad6a8574dd3d0f3e5a412efc93ea3f41fc26be3f /root/btc-forensics/tz87-work--logs--05-number.log
[2026-12-24T20:58:05Z] R copied e28bc8bf5b66b1e3297a8c0f0d42710b4efd8f5cbc8a288ff7cbda21574fb361 /root/btc-forensics/tz87-work--logs--05-refs.log
[2026-12-24T20:58:05Z] R copied 2c9b553d7a9b9c8d2ec7b52fd399e144140851b6c109394b4ebd365e6625b0b0 /root/btc-forensics/tz87-work--logs--31-branch.log
[2026-12-24T20:58:05Z] R copied 6f4b0633528f2b193ccde54374b564b4692c4ec5d37ad9bc3562a76a956bd204 /root/btc-forensics/tz87-work--logs--31-pr.log
[2026-12-24T20:58:05Z] R copied f464fa7d47477d856687bb70d9477501772924a39f597a912fd87ecb3c3236a2 /root/btc-forensics/tz87-work--logs--32-reclaim-scratch.log
[2026-12-24T20:58:05Z] R copied 13d586b90d3bf9a9c65810b816ce66e468791fb1a696eacc41360ae05d147089 /root/btc-forensics/tz87-work--logs--32-scratch.log
[2026-12-24T20:58:05Z] R copied ca0c35f2b9fe8f44637de6e906f67421bc967df2fd965ba8fcf07f5e2b2f859a /root/btc-forensics/tz87-work--logs--33-run.log
[2026-12-24T20:58:05Z] R copied 99847bb958409b29eb921f13173b66017d5e8eb1d5c522ebada285fb535d652b /root/btc-forensics/tz87-work--logs--34-upload.log
[2026-12-24T20:58:05Z] R copied e5155e63f884cdc834d70ce393834a903f2006e9026b1de9c9f3d02f5fa61370 /root/btc-forensics/tz87-work--logs--34-verify.log
[2026-12-24T20:58:05Z] R copied a6afe0bdcd38d16e1c1caec39832d14199b6b142b5fb880a6fd808fe762ee011 /root/btc-forensics/tz87-work--logs--35-host.log
[2026-12-24T20:58:05Z] R copied a8e093afe15f5a50583c44c9174f0cf243dfd5b8d4b733c2f0da18f4abeff0ae /root/btc-forensics/tz87-work--logs--35-refs.log
[2026-12-24T20:58:05Z] R copied f758d5fd121d00a471aa4a64585d92ac69c040d08e104f4a42b1311fe1591d9b /root/btc-forensics/tz87-work--recensus--census-kalshi.jsonl
[2026-12-24T20:58:05Z] R copied 9d8e8c27c77746d2b42f2508de0271b2aba61492b0449647b027ccde0efdfc97 /root/btc-forensics/tz87-work--recensus--frame-kalshi.jsonl
[2026-12-24T20:58:05Z] R copied 594d8b3e66761dd6a43c1b84fe1ce393074434dc3db084fec2c4c8d0b8fd5044 /root/btc-forensics/tz87-work--rehearsal--census-kalshi.jsonl
[2026-12-24T20:58:05Z] R copied 50ecd169f46d1d93efbeea21c773bc69c9207faaafc281f869d281253c8134d5 /root/btc-forensics/tz87-work--rehearsal--frame-kalshi.jsonl
[2026-12-24T20:58:05Z] R release 26aecc799a15aca64e60cdfaae9b67bcb261e738b7a4e215c8a219dd8637e5a1 /root/tz87-work/rehearsal/raw-census-kalshi.jsonl.gz is tz87-rehearsal-raw-census.jsonl.gz of tz-87-ng0-inputs
[2026-12-24T20:58:05Z] R release 86d2606d5b31241897809491d348be8248adae59edfe2a8db4cc335238dc325d /root/tz87-work/rehearsal/raw-frame-kalshi.jsonl.gz is tz87-rehearsal-raw-frame.jsonl.gz of tz-87-ng0-inputs
[2026-12-24T20:58:05Z] R release a01bf11975c6f409d846557c27199ff241e90beeffc98c03a0cd8cfe1d6598d3 /root/tz87-work/release/tz87-census.jsonl.gz is tz87-census.jsonl.gz of tz-87-ng0-inputs
[2026-12-24T20:58:05Z] R release 471338e01a4fc4dd01fe4f87bf9d279899892658f014a5b3ba129d417ac264b5 /root/tz87-work/release/tz87-frame.jsonl.gz is tz87-frame.jsonl.gz of tz-87-ng0-inputs
[2026-12-24T20:58:05Z] R release 4f9ef36b304049a62c8f6676a560a4665f5f59923e9ad22858e58621bdc949c2 /root/tz87-work/release/tz87-raw-census.jsonl.gz is tz87-raw-census.jsonl.gz of tz-87-ng0-inputs
[2026-12-24T20:58:05Z] R release 946be27bc7319c6fd0fe58ee8c6445cae75b5498284999906a0db129dcfecfaf /root/tz87-work/release/tz87-raw-frame.jsonl.gz is tz87-raw-frame.jsonl.gz of tz-87-ng0-inputs
[2026-12-24T20:58:05Z] R release 26aecc799a15aca64e60cdfaae9b67bcb261e738b7a4e215c8a219dd8637e5a1 /root/tz87-work/release/tz87-rehearsal-raw-census.jsonl.gz is tz87-rehearsal-raw-census.jsonl.gz of tz-87-ng0-inputs
[2026-12-24T20:58:05Z] R release 86d2606d5b31241897809491d348be8248adae59edfe2a8db4cc335238dc325d /root/tz87-work/release/tz87-rehearsal-raw-frame.jsonl.gz is tz87-rehearsal-raw-frame.jsonl.gz of tz-87-ng0-inputs
[2026-12-24T20:58:05Z] R release d08d74dbb82ea6854a60537de2c705246f1ae451906d5ac81e4c5c4a9cafe5aa /root/tz87-work/release/tz87-score.json is tz87-score.json of tz-87-ng0-inputs
[2026-12-24T20:58:06Z] R copied f758d5fd121d00a471aa4a64585d92ac69c040d08e104f4a42b1311fe1591d9b /root/btc-forensics/tz87-work--run--census-kalshi.jsonl
[2026-12-24T20:58:06Z] R copied 9d8e8c27c77746d2b42f2508de0271b2aba61492b0449647b027ccde0efdfc97 /root/btc-forensics/tz87-work--run--frame-kalshi.jsonl
[2026-12-24T20:58:06Z] R release 4f9ef36b304049a62c8f6676a560a4665f5f59923e9ad22858e58621bdc949c2 /root/tz87-work/run/raw-census-kalshi.jsonl.gz is tz87-raw-census.jsonl.gz of tz-87-ng0-inputs
[2026-12-24T20:58:06Z] R release 946be27bc7319c6fd0fe58ee8c6445cae75b5498284999906a0db129dcfecfaf /root/tz87-work/run/raw-frame-kalshi.jsonl.gz is tz87-raw-frame.jsonl.gz of tz-87-ng0-inputs
[2026-12-24T20:58:06Z] R release d08d74dbb82ea6854a60537de2c705246f1ae451906d5ac81e4c5c4a9cafe5aa /root/tz87-work/run/score.json is tz87-score.json of tz-87-ng0-inputs
[2026-12-24T20:58:06Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz87-work--stage--research--tz56-k0-favourite.py
[2026-12-24T20:58:06Z] R copied f931ec1929f7ecabf58f4058880d94b775fe50ca140d01f39ab1cc23ce65994c /root/btc-forensics/tz87-work--stage--research--tz78-gf0-gas-follow.py
[2026-12-24T20:58:06Z] R copied 534d6e2c1797ab1a26cac00ab54871d307a19e950ddcdfe73e0ee5d42a6f0474 /root/btc-forensics/tz87-work--stage--research--tz87-ng0-natgas-follow.py
[2026-12-24T20:58:06Z] RECLAIM PASS: 47 files considered, 42 named by a report, 0 kept by name, 30 copied, 0 already held, 12 left to the Release tz-87-ng0-inputs that holds them; forensic store 4172 -> 4202 files
[2026-12-24T20:58:06Z] PEAK 36470784 bytes; refused by the hooks 0; exit 0
reclaim exit=0
```

**B-RECLAIM-OWN**, whole; the Executor ran it:

```
Thu Dec 24 08:58:17 PM UTC 2026
tz87-work exit=1
/root/btc-5m-twap       ca4d443 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```


## 4. Gate

TZ §1.4: «**EARN** — the t against `0` is at least the critical value of the units' number, `T_CRIT` […] **NO EARN** — otherwise, where the t against one cent is at most its negative. **UNDECIDABLE** — neither; and where fewer than `30` units have come, the test not made.»

**The deciding numbers:** 123 units; t against 0 `−3.655`, not at least `2.859`; t against one cent `−4.524`, at most `−2.859`. **NO EARN.** By §1.6, `READING NO EARN …; THE ROUTE CLOSES`: no unit, and the market is not looked at again by a follower's rule. The line is reported, not acted on.

| gate | result | read from |
|---|---|---|
| §0 | PASS: `ready=1`; three staged files; `67 of 67`, `45 of 45`, `24` checks; `FINGERPRINT PASS`; H1 to H4, disk, memory; `NUMBER PASS - 2 of 2`; no ref | `logs/00-` to `05-` |
| **G-REHEARSAL** | PASS: 14 of 14 figures equal, the first event the archive's | `logs/33-run.log` |
| **G-FRAME** | PASS: markets listed for 132 of 132 dates; 129 needed | the same |
| **G-CENSUS** | PASS: 7,657 of 7,657 rows' records; 0.00 of 10,570,403.88 contracts in no trade read | the same |
| **DETERMINISM** | PASS: 2 of 2; the second runs of `score` and `pack` `unchanged` | the same |
| **the reading** | **NO EARN** over 123 units | the same |
| **G-UPLOAD, G-DOWNLOAD, G-TAG** | PASS: 7 of 7, 7 of 7, the tag at the pack's commit | `logs/34-verify.log` |

**§1.8's row the run took:** `B-RUN END exit=0` — the reading is made, whatever it says; §3.4 on. B-RUN ran once.

## 5. Validation

### V1 — §0.0 and §0.1

`ready=1`; 3 of 3 files at §0.1's lines, bytes and SHA-256. Asserted by the script.

### V2 — the self-test

67 of 67, 45 of 45 and 24 checks, `exit 0`. Asserted.

### V3 — the fingerprint

Anchors 6 of 6, 4 re-derived; 120 rows, frozen 117 of 117 equal; revision `2026-12-24-d`. Asserted.

### V4 — §0.3 and §0.5

6 of 6 host conditions; `NUMBER PASS - 2 of 2`, asserted by the mode; no ref. The host conditions and the refs were compared by the Executor from the logs; `rehearse` and `frame` asserted the disk and the memory again.

### V5 — §3.1

3 of 3 hashes; one file, `975` and `0`; the push read on `origin`; pull request #86 opened, `pr exit=0`. The commit on `origin` is asserted by `score`'s label gate; the rest was compared from the logs.

### V6 — B-RUN

4 of 4 gates from G-REHEARSAL to DETERMINISM, and the reading made; both second runs `unchanged`; `B-RUN END exit=0 at pack`. Asserted.

### V7 — `score`'s dates

132 of 132 lines, in date order, each with its purchases and whether it is a unit. Read, not asserted by the instrument.

### V8 — §3.4

`upload exit=0`; 7 of 7 twice; `G-TAG PASS`. Asserted.

### V9 — every mode

14 `PEAK` lines in the logs up to the closing reads, the largest 53,358,592 bytes, `census`'s, under 150,000,000; `refused by the hooks 0` in 14 of 14. Recorded, not asserted.

### V10 — §9

`RECLAIM PASS`, `reclaim exit=0`, asserted: 47 files considered, 30 copied, 12 left to the Release that holds them, the forensic store 4,172 to 4,202 files. `tz87-work exit=1`. The worktree list holds the primary checkout and `/root/btc-recorder-svc` alone.

## 6. What could not be implemented as written

Nothing blocked the run, and no step was refused. Departures and observations:

1. **The commit and the pull request carry Claude Code's attribution line.** §3.1's `git commit` was run with a second `-m`, `Co-Authored-By: Claude Code <noreply@anthropic.com>`, and `gh pr create --fill` with a `--body` of two sentences and the same kind of line, as the session's standing instruction asks. The file, the subject and the title are the TZ's.
2. **The TZ's modelled upper bound was passed in two places, harmlessly.** The set held `4,262,263` candles where §5 and C4 bound them at `3,486,252`, and the Release is `73,331,963` bytes where §5 and §6 say under `70,000,000`. The limits that gate held: the tree measured `120,766,136` bytes after `pack`, by `du -sb`, under §0.4's `130,000,000`, and the largest peak is V9's.
3. **The venue refused 11 requests, `429`, all in `frame`**, and each was answered on its next attempt. The census's 13,113 requests had none, in 2,865 s.
4. **Before B-RECLAIM-SCRATCH** the Executor listed the file names in the six directories `scratch` named earlier and checked that no process held one open. No file was opened.
5. **Since October the units mean +0.38 cents where the earlier ones lose.** That is barred from deciding anything: the look is one, over every unit, and §1.6's October term applies to an EARN alone.
