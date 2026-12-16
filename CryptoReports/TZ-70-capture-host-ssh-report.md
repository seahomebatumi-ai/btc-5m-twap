# TZ-70 — the capture host's SSH by key alone, and the recorder retired — report

**Executed 2026-12-16, 15:35 to 17:45 UTC, on the capture host, by Claude Opus 5.5 (the model TZ-70 names).**

**Verdict, as read:** **the recorder is retired** — G-RECORDER PASS, 5 of 5. **Root's login is not key-only**: G-PRE read `OPEN`; B-SSH's one run ended `B-SSH NOKEY exit=4` — the Boss's key added to root's `authorized_keys`, no login of root by that key within 900 s, nothing else changed; B-WAIT's 120-minute bound had passed with no run ended, so B-SSH was not handed again (§1.6's row, B-WAIT's bound); G-SSH FAIL, 1 of 6, a read of the state left unchanged. G-PRINT PASS; RECLAIM PASS, the forensic store 3648 -> 3676 files.

**For the Boss:** the recorder is stopped for good. Root on the Warsaw server still takes a password over SSH, exactly as before; your Termius key (SHA256:MLSVOayu…) is now among root's keys, but Termius logged in by password, not by it, so nothing else was changed. Your next action: none — the Architect decides the repeat.

## 0. Fingerprint

Map revision read: `2026-12-14-b` (required `2026-12-14-b`). Anchors, from map §0, equal to the TZ's: `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3` — `A2`, `A4`, `A5`, `A6` re-derived by `I0 fingerprint`. Primary checkout at `0668c5b` (`origin/main`).

`FINGERPRINT PASS: revision 2026-12-14-b; anchors 6 of 6, 4 re-derived; rows 96: frozen 93 of 93 equal, tracked 2, reported 1; literals 2 of 2 equal` — `tz70-work--logs--02-fingerprint.log` (SHA-256 `28317df79ef87674f86d9d496964b2d952a666b8cd9f34b39ef01efc6fddff4e`).

| file | lines | bytes | SHA-256 | map row |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1283 | 435426 | `80bff677fbb385f0ced60aaff3eb34e99b51df059fa50ef010d30506b49c3a39` | reported |
| `BTC-EXECUTOR-INSTRUCTIONS.md` | 235 | 11255 | `6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617` | frozen equal |
| `research/twap-divergence.py` | 1135 | 50928 | `6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473` | frozen equal |
| `research/selftest-twap-divergence.py` | 376 | 16736 | `ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a` | frozen equal |
| `research/tz02-distribution.py` | 334 | 14511 | `f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4` | tracked |
| `research/pfair.py` | 441 | 19357 | `729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68` | frozen equal |
| `research/selftest-pfair.py` | 619 | 32559 | `b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa` | frozen equal |
| `research/tz06-calibration.py` | 577 | 27138 | `715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f` | frozen equal |
| `research/tz07a-variance-time.py` | 623 | 28414 | `513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771` | frozen equal |
| `research/tz07b-settlement-dispersion.py` | 515 | 24926 | `424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc` | frozen equal |
| `research/tz08a-out-of-sample.py` | 745 | 38822 | `37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c` | frozen equal |
| `research/tz09-disk-inventory.py` | 894 | 41004 | `b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6` | frozen equal |
| `research/tz10b-sigma-or-link.py` | 1224 | 61018 | `406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088` | frozen equal |
| `research/tz11a-student-link.py` | 1231 | 64732 | `0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839` | frozen equal |
| `research/tz12-sized-gate.py` | 1157 | 61637 | `d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999` | frozen equal |
| `research/tz13-sized-gate-test3.py` | 1074 | 53901 | `a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd` | frozen equal |
| `research/tz14-quote-inventory.py` | 2124 | 109972 | `978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02` | frozen equal |
| `research/tz15-phase2-gate.py` | 1517 | 73799 | `66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3` | frozen equal |
| `research/tz16a-phase2-decisive-gate.py` | 2198 | 111192 | `3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125` | frozen equal |
| `research/tz17-settlement-chain.py` | 1102 | 38622 | `e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92` | frozen equal |
| `research/tz18a-chainbook-capture.py` | 1683 | 69517 | `e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae` | frozen equal |
| `research/tz20-capture-under-systemd.py` | 771 | 36528 | `104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7` | frozen equal |
| `research/tz21-recorder-memory.py` | 1284 | 59009 | `d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f` | frozen equal |
| `research/tz23-maker-m0.py` | 1184 | 54885 | `6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f` | frozen equal |
| `research/tz24-nesting-b2.py` | 1535 | 76142 | `4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b` | frozen equal |
| `research/tz26-nesting-b3-capture.py` | 2492 | 118466 | `caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec` | frozen equal |
| `research/tz27-pairbook-archive.py` | 2078 | 106284 | `2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673` | frozen equal |
| `research/tz28-pairbook-archive-timer.py` | 1438 | 74576 | `46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4` | frozen equal |
| `research/tz29-maker-m0-second-look.py` | 1225 | 68959 | `18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905` | frozen equal |
| `research/tz30-nesting-b3-measure.py` | 2518 | 131119 | `93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab` | frozen equal |
| `research/tz31-who-earns.py` | 1523 | 84775 | `7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765` | frozen equal |
| `research/tz32-our-quoting.py` | 2576 | 138209 | `6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61` | frozen equal |
| `research/tz33-reward-book-capture.py` | 3542 | 175160 | `a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670` | frozen equal |
| `research/tz34-rewardbook-archive-timer.py` | 1791 | 99388 | `1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72` | frozen equal |
| `research/tz35-advisor-deploy.py` | 802 | 42049 | `d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5` | frozen equal |
| `research/tz36-advisor-trust.py` | 582 | 32925 | `a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5` | frozen equal |
| `research/tz37-capital-allocation.py` | 808 | 51269 | `eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb` | frozen equal |
| `research/tz38-adv3-pit-validation.py` | 1782 | 90181 | `579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b` | frozen equal |
| `research/tz39-advisor-checks.py` | 1139 | 73892 | `18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3` | frozen equal |
| `research/tz40-advisor-strong.py` | 1436 | 95474 | `4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b` | frozen equal |
| `research/tz42-advisor-registry.py` | 2088 | 134077 | `b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f` | frozen equal |
| `research/tz43-l0-our-quote.py` | 3056 | 152905 | `48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf` | frozen equal |
| `research/tz44-l0-inputs-release.py` | 1616 | 90703 | `0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190` | frozen equal |
| `research/tz45-l0-rule-w.py` | 4299 | 233655 | `4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4` | frozen equal |
| `research/tz46-capture-room.py` | 1644 | 88254 | `363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6` | frozen equal |
| `research/tz49-live-host.py` | 2127 | 113254 | `efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b` | frozen equal |
| `research/tz53-l1-account.py` | 3324 | 188378 | `e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94` | frozen equal |
| `research/tz54-liq-guard.py` | 3323 | 188349 | `fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf` | frozen equal |
| `research/tz55-liq-guard-v2.py` | 3323 | 188383 | `1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35` | frozen equal |
| `research/tz66-liq-guard-v3.py` | 3323 | 188377 | `9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681` | frozen equal |
| `research/tz68-liq-guard-v3-clean.py` | 3323 | 188399 | `11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7` | frozen equal |
| `research/tz69-liq-guard-v3-panel.py` | 3323 | 188399 | `4b6a5a67ca9f97a6a387e1db51e024cd92e9755197acbe270a8928918d3ea3ab` | frozen equal |
| `research/tz56-k0-favourite.py` | 2269 | 116543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` | frozen equal |
| `research/tz57-k0-poly-second-look.py` | 751 | 40826 | `8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942` | frozen equal |
| `research/tz60-k0-poly-third-look.py` | 1242 | 70681 | `0f7c57f77a62e30f9f1232e3cbb239d72e98b227861a4b122fc60b7c06a078cf` | frozen equal |
| `research/tz61-v2-round-trip.py` | 1670 | 91355 | `cf2fb258d0ca5b06e5cb93dca9d49a31af7bd3b1d1113e6c3f0fdf71c7f1de2f` | frozen equal |
| `research/tz73-sofia-retire.py` | 2244 | 128089 | `9c25eb9a3ad855a2e20c4ccf34ed078359db5c23f3a812b164c2e8e59953d88a` | frozen equal |
| `research/tz58-kalshi-host.py` | 2359 | 118906 | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` | frozen equal |
| `research/tz59-k2-unit.py` | 537 | 25600 | `e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4` | frozen equal |
| `research/tz62-km0-maker.py` | 895 | 50054 | `2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72` | frozen equal |
| `research/tz63a-k2-balance.py` | 793 | 40440 | `6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3` | frozen equal |
| `docs/l1-sign.html` | 218 | 11846 | `f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528` | frozen equal |
| `research/recorder/recorder.py` | 651 | 27821 | `0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7` | frozen equal |
| `research/recorder/config.py` | 112 | 4773 | `8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d` | frozen equal |
| `research/recorder/manifest.py` | 254 | 10002 | `79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045` | frozen equal |
| `research/recorder/analyze.py` | 813 | 34705 | `eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d` | frozen equal |
| `research/recorder/probe.py` | 227 | 9324 | `50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2` | frozen equal |
| `research/recorder/selftest.py` | 573 | 30591 | `c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90` | frozen equal |
| `deploy/systemd/btc-recorder.service` | 23 | 707 | `3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1` | frozen equal |
| `deploy/systemd/btc-chainbook.service` | 22 | 724 | `a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2` | frozen equal |
| `deploy/systemd/btc-pairbook.service` | 22 | 761 | `ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8` | frozen equal |
| `deploy/systemd/btc-pairbook-archive.service` | 17 | 794 | `2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7` | frozen equal |
| `deploy/systemd/btc-pairbook-archive.timer` | 13 | 417 | `07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913` | frozen equal |
| `deploy/systemd/btc-rewardbook.service` | 23 | 817 | `7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec` | frozen equal |
| `deploy/systemd/btc-rewardbook-archive.service` | 17 | 810 | `a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f` | frozen equal |
| `deploy/systemd/btc-rewardbook-archive.timer` | 12 | 435 | `7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824` | frozen equal |
| `deploy/systemd/adv3-bot.service` | 27 | 863 | `82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66` | frozen equal |
| `deploy/systemd/l1-bot.service` | 29 | 1014 | `a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266` | frozen equal |
| `engine/l1-bot.py` | 3656 | 188968 | `98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214` | frozen equal |
| `deploy/systemd/liq-guard.service` | 30 | 1086 | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` | frozen equal |
| `guard/liq-guard.py` | 4693 | 266328 | `063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb` | frozen equal |
| `deploy/systemd/k2-bot.service` | 30 | 1082 | `d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222` | frozen equal |
| `engine/k2-bot.py` | 3012 | 160168 | `bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906` | frozen equal |
| `engine/km1-bot.py` | 3595 | 210313 | `83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499` | frozen equal |
| `engine/kalshi-attest.py` | 409 | 18997 | `2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1` | frozen equal |
| `research/tz64-km1-unit.py` | 1027 | 57219 | `eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0` | frozen equal |
| `research/tz71a-km1-v2.py` | 1046 | 58211 | `eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110` | frozen equal |
| `research/tz72-km1-v3.py` | 1063 | 59536 | `3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34` | frozen equal |
| `deploy/systemd/km1-bot.service` | 32 | 1329 | `4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6` | frozen equal |
| `deploy/systemd/kalshi-attest.service` | 24 | 1069 | `068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642` | frozen equal |
| `deploy/systemd/kalshi-attest.timer` | 14 | 447 | `64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367` | frozen equal |
| `advisor/RULE-ADV-3.txt` | 33 | 3203 | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` | frozen equal |
| `advisor/adv3.py` | 895 | 51834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` | frozen equal |
| `advisor/adv3-bot.py` | 2548 | 157438 | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` | frozen equal |
| `advisor/selftest-adv3.py` | 256 | 19111 | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` | frozen equal |
| `.gitignore` | 5 | 252 | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` | tracked |

## 1. Input

- `CryptoTZ/TZ-70-capture-host-ssh.md` on `main` at `0668c5b`, 3,011 lines; Appendix A extracted by §0.1's script: `research/tz70-capture-host-ssh.py` 2,256 lines, 117,502 bytes, `e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07` — `tz70-work--logs--01-stage.log` (SHA-256 `25246aba05fae74c125aea5c374b04764142e997243fecc56f08705d29f6208d`).
- `SYSTEM-MAP.md` §0, §1, §2.3, §3, the §6 rows, the §7 items and the §9 rows TZ-70's header names, read in full; `BTC-EXECUTOR-INSTRUCTIONS.md`.
- Read on the host, counts and states alone: the recorder's unit and the manifests of the intervals opening from 2026-11-30 00:00 UTC; sshd's configuration in force, its files, the accounts, their keys by fingerprint and passwords by class, btmp by record count, and the journal's acceptances of sshd from its first entry (2026-10-06 07:32:00), read in 159.4 s. **Nothing was re-collected; no venue was called.**

## 2. Measurements

### 2.1 §0 — self-test, number, refs

- `I0 selftest`: `SELFTEST PASS: 144 checks, 144 passed; refused by the hook: 0`, PEAK 24,535,040 bytes — `tz70-work--logs--01-selftest.log` (SHA-256 `dd09f7ce987fbcc46232edfccb1b23e49fb32f3f5559a88ddf85c3149dd6a50d`).
- `I0 number`: `NUMBER PASS - 2 of 2` — `tz70-work--logs--05-number.log` (SHA-256 `edf072cf54217b0aa7940123350d34962160745a788e75ea8a30563ac1c2e1d5`).
- `I0 refs`: `REFS 384 lines; refs/heads/tz-70-capture-host-ssh absent` (map §1 read 385 on 2026-12-14; printed, no threshold) — `tz70-work--logs--05-refs.log` (SHA-256 `4a1788c228d0d2dd6ea39e172dd5e3dcb8deccb86f1fa9f0249626aa004f1149`).

### 2.2 §0.3 — host gate

Free space over the recorder's floor: `8,545,677,312 − 2,000,000,000 = 6,545,677,312` bytes. MemAvailable 258,456 kB = 264,658,944 bytes at the first read (gate 119,900,000).

`tz70-work--logs--03-host-gate.log` (SHA-256 `ffffc76b6e675913dbf310b5b686e8dd0b230807fc7ad5260f835e8bbfe92ece`), whole:

```
Wed Dec 16 03:36:28 PM UTC 2026
1797435388
1
MemTotal:         978640 kB
MemAvailable:     258456 kB
SwapTotal:       3174396 kB
SwapFree:        2360936 kB
2026-08-02 07:24:32
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8545677312
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
MainPID=1301345
Result=success
NRestarts=0
Id=btc-recorder.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:24 UTC

MainPID=0
Result=success
NRestarts=0
Id=btc-rewardbook.service
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

Result=success
Id=btc-rewardbook-archive.timer
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

MainPID=1301335
Result=success
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:24 UTC

MainPID=1301593
Result=success
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:28 UTC

MainPID=1301404
Result=success
NRestarts=0
Id=ssh.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:24 UTC

Result=success
Id=ssh.socket
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=
disabled
exit=1
2094374104	/var/lib/btc-recorder
898756193	/root/btc-forensics
3648
1
/usr/sbin/sshd
/usr/bin/ssh
/usr/bin/tmux
/usr/bin/journalctl
/usr/bin/systemd-run
/usr/bin/timeout
tmux 3.4
OpenSSH_9.6p1 Ubuntu-3ubuntu13.20, OpenSSL 3.0.13 30 Jan 2024
btc-tz70 socket exit=1
drop-in exit=1
1
/root/btc-5m-twap       0668c5b [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/ea3abc49-2fe1-585a-b5c2-1a89a33882ae/scratchpad
total 44
drwx------  9 root root  4096 Dec 16 15:35 .
drwx------ 56 root root 12288 Dec 16 15:35 ..
drwx------  5 root root  4096 Dec 13 22:01 23f9a8ae-09e5-5034-b8f3-232a7edd8356
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  3 root root  4096 Dec 16 15:35 437dbb6e-7894-49e4-8dd7-db14cd657ebc
drwx------  3 root root  4096 Dec 13 22:01 6d79a1da-1495-4ff8-a161-a098afd66ddd
drwx------  3 root root  4096 Dec 14 08:44 a41d6013-df52-4e14-8a5d-75f4fd6661f1
drwx------  5 root root  4096 Dec 14 09:01 b650d309-7785-4977-9658-f57be0f54488
drwx------  5 root root  4096 Dec 16 15:35 ea3abc49-2fe1-585a-b5c2-1a89a33882ae
```

### 2.3 §3.1 to §3.3

`tz70-work--logs--31-branch.log` (SHA-256 `7b2da452c8e7abfa75276202ece9a269e1cfaeb2f76f36e90baf0c53a97d20d9`), whole:

```
Preparing worktree (new branch 'tz-70-capture-host-ssh')
branch 'tz-70-capture-host-ssh' set up to track 'origin/main'.
HEAD is now at 0668c5b Add files via upload
e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07  /root/tz70-work/wt/research/tz70-capture-host-ssh.py
e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07  /root/tz70-work/stage/research/tz70-capture-host-ssh.py
[tz-70-capture-host-ssh 806e898] TZ-70: the capture host's SSH by key alone, and the recorder retired - research/tz70-capture-host-ssh.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 1 file changed, 2256 insertions(+)
 create mode 100644 research/tz70-capture-host-ssh.py
2256	0	research/tz70-capture-host-ssh.py
remote: 
remote: Create a pull request for 'tz-70-capture-host-ssh' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-70-capture-host-ssh        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-70-capture-host-ssh -> tz-70-capture-host-ssh
branch 'tz-70-capture-host-ssh' set up to track 'origin/tz-70-capture-host-ssh'.
push exit=0
Wed Dec 16 03:36:45 PM UTC 2026
806e89846631482775cb56592e9fffc527b9fe7c	refs/heads/tz-70-capture-host-ssh
```

`tz70-work--logs--31-pr.log` (SHA-256 `61a13b5979df7aed08406162769a5e85cce90d19b85a0a778d9c630cf1211826`), whole:

```
Warning: 1 uncommitted change
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/71
exit=0
```

`I selftest` from the worktree: `SELFTEST PASS: 144 checks, 144 passed; refused by the hook: 0`, PEAK 24,408,064 bytes — `tz70-work--logs--32-selftest.log` (SHA-256 `df6a05b451122163f7ee5a9e87a5e072faa08d4fd38300c095ea91942300f120`).

`tz70-work--logs--33-scratch.log` (SHA-256 `3c46bf684a461d7669331ac15310b730c23163a43da4bab297a7dca031bb8166`), whole:

```
[2026-12-16T15:37:26Z] TZ-70 tz70-capture-host-ssh.py scratch /tmp/claude-0/-root-btc-5m-twap/ea3abc49-2fe1-585a-b5c2-1a89a33882ae, python 3.12.3
[2026-12-16T15:37:26Z] running 1479557 started 2026-12-10T13:35:57Z claude
[2026-12-16T15:37:26Z] running 1479567 started 2026-12-10T13:35:59Z claude
[2026-12-16T15:37:26Z] running 1479594 started 2026-12-10T13:36:00Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-16T15:37:26Z] running 1479620 started 2026-12-10T13:36:02Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-16T15:37:26Z] running 2283732 started 2026-12-16T15:35:02Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-16T15:37:26Z] 23f9a8ae-09e5-5034-b8f3-232a7edd8356 born 2026-12-13T22:01:25Z: earlier
[2026-12-16T15:37:26Z] 32911952-a537-47a1-a09b-97a7f24164f4 born 2026-12-10T13:36:02Z: live, process [1479557, 1479567, 1479594, 1479620]
[2026-12-16T15:37:26Z] 437dbb6e-7894-49e4-8dd7-db14cd657ebc born 2026-12-16T15:35:02Z: live, process [2283732]
[2026-12-16T15:37:26Z] 6d79a1da-1495-4ff8-a161-a098afd66ddd born 2026-12-13T22:01:25Z: earlier
[2026-12-16T15:37:26Z] a41d6013-df52-4e14-8a5d-75f4fd6661f1 born 2026-12-14T08:44:01Z: earlier
[2026-12-16T15:37:26Z] b650d309-7785-4977-9658-f57be0f54488 born 2026-12-14T08:42:18Z: earlier
[2026-12-16T15:37:26Z] PEAK 24145920 bytes; refused by the hook 0; exit 0
scratch exit=0
```

`tz70-work--logs--33-reclaim-scratch.log` (SHA-256 `fbdf208fcc15724ea138db3b228d595398db11365af763821a6b3c879280cb68`), whole:

```
Wed Dec 16 03:37:36 PM UTC 2026
[2026-12-16T15:37:36Z] TZ-70 tz70-capture-host-ssh.py reclaim /tmp/claude-0/-root-btc-5m-twap/23f9a8ae-09e5-5034-b8f3-232a7edd8356 /tmp/claude-0/-root-btc-5m-twap/6d79a1da-1495-4ff8-a161-a098afd66ddd /tmp/claude-0/-root-btc-5m-twap/a41d6013-df52-4e14-8a5d-75f4fd6661f1 /tmp/claude-0/-root-btc-5m-twap/b650d309-7785-4977-9658-f57be0f54488, python 3.12.3
[2026-12-16T15:37:36Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/23f9a8ae-09e5-5034-b8f3-232a7edd8356, an earlier session's directory of 5 files: nothing of it is kept
[2026-12-16T15:37:36Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/6d79a1da-1495-4ff8-a161-a098afd66ddd, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-16T15:37:36Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/a41d6013-df52-4e14-8a5d-75f4fd6661f1, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-16T15:37:36Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/b650d309-7785-4977-9658-f57be0f54488, an earlier session's directory of 7 files: nothing of it is kept
[2026-12-16T15:37:36Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3648 -> 3648 files
[2026-12-16T15:37:36Z] PEAK 24285184 bytes; refused by the hook 0; exit 0
/tmp/claude-0/-root-btc-5m-twap/23f9a8ae-09e5-5034-b8f3-232a7edd8356 exit=1
/tmp/claude-0/-root-btc-5m-twap/6d79a1da-1495-4ff8-a161-a098afd66ddd exit=1
/tmp/claude-0/-root-btc-5m-twap/a41d6013-df52-4e14-8a5d-75f4fd6661f1 exit=1
/tmp/claude-0/-root-btc-5m-twap/b650d309-7785-4977-9658-f57be0f54488 exit=1
```

### 2.4 §3.4 — the recorder

`tz70-work--logs--34-recorder-before.log` (SHA-256 `756258eceed9950ca78caae558bd952b87af9d9c4247fa0389171b8dce33e8d4`), whole:

```
[2026-12-16T15:37:39Z] TZ-70 tz70-capture-host-ssh.py recorder before, python 3.12.3
[2026-12-16T15:37:39Z] RECORDER before ActiveEnterTimestamp=Wed 2026-12-09 06:35:24 UTC
[2026-12-16T15:37:39Z] RECORDER before ActiveState=active
[2026-12-16T15:37:39Z] RECORDER before Id=btc-recorder.service
[2026-12-16T15:37:39Z] RECORDER before InactiveEnterTimestamp=Wed 2026-12-09 06:35:24 UTC
[2026-12-16T15:37:39Z] RECORDER before LoadState=loaded
[2026-12-16T15:37:39Z] RECORDER before MainPID=1301345
[2026-12-16T15:37:39Z] RECORDER before NRestarts=0
[2026-12-16T15:37:39Z] RECORDER before Result=success
[2026-12-16T15:37:39Z] RECORDER before SubState=running
[2026-12-16T15:37:39Z] RECORDER before UnitFileState=enabled
[2026-12-16T15:37:39Z] RECORDER before processes on its command line: 1; its unit file file mode 0644 uid 0 bytes 707, at map section 0's SHA-256
[2026-12-16T15:37:40Z] RECORDER before intervals opening from 2026-11-30T00:00:00Z: 4796, with a manifest 4795, holding any message 167; by stream twap60 167 twap30 0 chainlink 167 binance 167; the last holding one 2026-11-30T13:50:00Z
[2026-12-16T15:37:40Z] PEAK 27680768 bytes; refused by the hook 0; exit 0
recorder before exit=0
```

`tz70-work--logs--34-B-RECORDER.log` (SHA-256 `61b7a300a1fbc62fc38351988ea56971645b05d912d810996d43f00b0450b375`), whole:

```
2026-12-16T15:37:47.666853248Z
Removed "/etc/systemd/system/multi-user.target.wants/btc-recorder.service".
disable exit=0
```

`tz70-work--logs--34-recorder-after.log` (SHA-256 `0c2c30e1cbc3626cf634b700cf84dc4f8e6ed2fd16732f2ae2c72c960e459253`), whole:

```
[2026-12-16T15:37:48Z] TZ-70 tz70-capture-host-ssh.py recorder after, python 3.12.3
[2026-12-16T15:37:48Z] RECORDER after ActiveEnterTimestamp=
[2026-12-16T15:37:48Z] RECORDER after ActiveState=inactive
[2026-12-16T15:37:48Z] RECORDER after Id=btc-recorder.service
[2026-12-16T15:37:48Z] RECORDER after InactiveEnterTimestamp=
[2026-12-16T15:37:48Z] RECORDER after LoadState=loaded
[2026-12-16T15:37:48Z] RECORDER after MainPID=0
[2026-12-16T15:37:48Z] RECORDER after NRestarts=0
[2026-12-16T15:37:48Z] RECORDER after Result=success
[2026-12-16T15:37:48Z] RECORDER after SubState=dead
[2026-12-16T15:37:48Z] RECORDER after UnitFileState=disabled
[2026-12-16T15:37:48Z] RECORDER after processes on its command line: 0; its unit file file mode 0644 uid 0 bytes 707, at map section 0's SHA-256
[2026-12-16T15:37:49Z] RECORDER after intervals opening from 2026-11-30T00:00:00Z: 4796, with a manifest 4795, holding any message 167; by stream twap60 167 twap30 0 chainlink 167 binance 167; the last holding one 2026-11-30T13:50:00Z
[2026-12-16T15:37:49Z] G-RECORDER R1 ActiveState inactive: PASS
[2026-12-16T15:37:49Z] G-RECORDER R2 UnitFileState disabled: PASS
[2026-12-16T15:37:49Z] G-RECORDER R3 MainPID 0: PASS
[2026-12-16T15:37:49Z] G-RECORDER R4 no process runs the recorder's command line: PASS
[2026-12-16T15:37:49Z] G-RECORDER R5 its unit file kept, byte for byte: PASS
[2026-12-16T15:37:49Z] G-RECORDER PASS: 5 of 5
[2026-12-16T15:37:49Z] PEAK 27549696 bytes; refused by the hook 0; exit 0
recorder after exit=0
```

### 2.5 §3.5 — `ssh before`

`tz70-work--logs--35-ssh-before.log` (SHA-256 `15dff80b19142cc269601b3507efb79af28ad488ebaaee4cafa75e86a2bdf98b`), whole:

```
Wed Dec 16 03:37:54 PM UTC 2026
[2026-12-16T15:37:54Z] TZ-70 tz70-capture-host-ssh.py ssh before, python 3.12.3
[2026-12-16T15:40:34Z] SSH before sshd -t exit 0
[2026-12-16T15:40:34Z] SSH before in force for root, from an address outside: port 22
[2026-12-16T15:40:34Z] SSH before in force for root, from an address outside: permitrootlogin yes
[2026-12-16T15:40:34Z] SSH before in force for root, from an address outside: pubkeyauthentication yes
[2026-12-16T15:40:34Z] SSH before in force for root, from an address outside: passwordauthentication yes
[2026-12-16T15:40:34Z] SSH before in force for root, from an address outside: kbdinteractiveauthentication no
[2026-12-16T15:40:34Z] SSH before in force for root, from an address outside: authenticationmethods any
[2026-12-16T15:40:34Z] SSH before in force for root, from an address outside: usepam yes
[2026-12-16T15:40:34Z] SSH before in force for root, from an address outside: permitemptypasswords no
[2026-12-16T15:40:34Z] SSH before in force for root, from an address outside: authorizedkeysfile .ssh/authorized_keys .ssh/authorized_keys2
[2026-12-16T15:40:34Z] SSH before in force for root, from an address outside: maxauthtries 6
[2026-12-16T15:40:34Z] SSH before in force for ai_developer: passwordauthentication yes, kbdinteractiveauthentication no
[2026-12-16T15:40:34Z] SSH before in force for linuxuser: passwordauthentication yes, kbdinteractiveauthentication no
[2026-12-16T15:40:34Z] SSH before sshd_config: present; Include lines [(12, '/etc/ssh/sshd_config.d/*.conf')]; lines setting an authentication keyword [(71, 'kbdinteractiveauthentication', 'no'), (94, 'usepam', 'yes'), (132, 'permitrootlogin', 'yes')]; Match lines in sshd's files 0
[2026-12-16T15:40:34Z] SSH before the drop-ins' directory: ['50-cloud-init.conf']
[2026-12-16T15:40:34Z] SSH before drop-in 50-cloud-init.conf: file mode 0600 uid 0 bytes 27 sha256 6bf43c7543d384fe7c3442bd97b1c91b9da62b51521184b6c1e421a7ef8bac1d, read by sshd True, sets [('passwordauthentication', 'yes')]
[2026-12-16T15:40:34Z] SSH before Include of the drop-ins before every password keyword of sshd_config: True
[2026-12-16T15:40:34Z] SSH before /etc/ssh/sshd_config.d/00-btc-5m-twap.conf: absent; guard tz70-ssh-revert.timer: inactive
[2026-12-16T15:40:34Z] SSH before ssh.service {'ActiveState': 'active', 'UnitFileState': 'enabled', 'MainPID': '1301404'}; ssh.socket {'ActiveState': 'inactive', 'UnitFileState': 'disabled'}
[2026-12-16T15:40:34Z] SSH before methods sshd offers root: ['publickey,password'] (read from loopback)
[2026-12-16T15:40:34Z] SSH before account root uid 0 shell /bin/bash password P
[2026-12-16T15:40:34Z] SSH before account linuxuser uid 1000 shell /bin/bash password L
[2026-12-16T15:40:34Z] SSH before account ai_developer uid 1001 shell /bin/bash password P
[2026-12-16T15:40:34Z] SSH before ai_developer's authorized_keys: 1 key lines
[2026-12-16T15:40:34Z] SSH before ai_developer's authorized_keys #1: ssh-ed25519 256 bits SHA256:nASn+RFUHI9m31HWQdGme4TYwyK2iikzajXVE7V5uQo, options no, comment yes
[2026-12-16T15:40:34Z] SSH before ai_developer's authorized_keys2: absent
[2026-12-16T15:40:34Z] SSH before linuxuser's authorized_keys: 0 key lines
[2026-12-16T15:40:34Z] SSH before linuxuser's authorized_keys2: absent
[2026-12-16T15:40:34Z] SSH before root's authorized_keys: 0 key lines
[2026-12-16T15:40:34Z] SSH before root's authorized_keys2: absent
[2026-12-16T15:40:34Z] SSH before /var/log/btmp: 222869 failed login records
[2026-12-16T15:40:34Z] SSH before /var/log/btmp.1: 533117 failed login records
[2026-12-16T15:40:34Z] SSH before the journal from 2026-10-06 07:32:00, read in 159.4 s: read
[2026-12-16T15:40:34Z] SSH before accepted root by password: 244 logins from 7 addresses, the first 2026-10-06T19:56:18Z, the last 2026-12-14T09:00:08Z
[2026-12-16T15:40:34Z] SSH before accounts other than root that logged in by password: []
[2026-12-16T15:40:34Z] G-PRE OPEN
[2026-12-16T15:40:34Z] PEAK 24403968 bytes; refused by the hook 0; exit 0
ssh before exit=0
```

### 2.6 §3.6 — B-SSH and B-WAIT

`tz70-work--logs--35-B-SSH.log` (SHA-256 `a626df66088262c76f9b8ada8ba386d61bcbca4b778378efc40b10cb7d02407e`), whole:

```
[2026-12-16T17:24:50Z] B-SSH started
[2026-12-16T17:28:49Z] the Boss's key ssh-ed25519 256 bits SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE: added; root's authorized keys e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 -> e53ebe489187585883016360e38210b338bd22c56d7a2595dfe4f71d17b05ecc
[2026-12-16T17:32:35Z] a login of root by password after 2026-12-16T17:28:49Z: told the Boss to choose the key
[2026-12-16T17:43:52Z] no login of root by the key SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE within 900 s
[2026-12-16T17:43:52Z] B-SSH NOKEY exit=4
```

`tz70-work--logs--36-wait.log` (SHA-256 `8ff77758b34799d4627fe3363f61dab52ea4d9bb45ba6a461001f8f97f13e5c8`), whole:

```
Wed Dec 16 03:40:44 PM UTC 2026
waiting for run 1 of B-SSH to end
read 0 15:40:45: runs ended 0
read 1 15:41:45: runs ended 0
read 2 15:42:45: runs ended 0
read 3 15:43:45: runs ended 0
read 4 15:44:45: runs ended 0
read 5 15:45:45: runs ended 0
read 6 15:46:45: runs ended 0
read 7 15:47:45: runs ended 0
read 8 15:48:45: runs ended 0
read 9 15:49:45: runs ended 0
read 10 15:50:45: runs ended 0
read 11 15:51:45: runs ended 0
read 12 15:52:45: runs ended 0
read 13 15:53:45: runs ended 0
read 14 15:54:45: runs ended 0
read 15 15:55:45: runs ended 0
read 16 15:56:45: runs ended 0
read 17 15:57:45: runs ended 0
read 18 15:58:45: runs ended 0
read 19 15:59:45: runs ended 0
read 20 16:00:45: runs ended 0
read 21 16:01:45: runs ended 0
read 22 16:02:45: runs ended 0
read 23 16:03:45: runs ended 0
read 24 16:04:45: runs ended 0
read 25 16:05:45: runs ended 0
read 26 16:06:45: runs ended 0
read 27 16:07:45: runs ended 0
read 28 16:08:45: runs ended 0
read 29 16:09:45: runs ended 0
read 30 16:10:45: runs ended 0
read 31 16:11:45: runs ended 0
read 32 16:12:45: runs ended 0
read 33 16:13:45: runs ended 0
read 34 16:14:45: runs ended 0
read 35 16:15:45: runs ended 0
read 36 16:16:45: runs ended 0
read 37 16:17:45: runs ended 0
read 38 16:18:45: runs ended 0
read 39 16:19:45: runs ended 0
read 40 16:20:45: runs ended 0
read 41 16:21:45: runs ended 0
read 42 16:22:45: runs ended 0
read 43 16:23:45: runs ended 0
read 44 16:24:45: runs ended 0
read 45 16:25:45: runs ended 0
read 46 16:26:45: runs ended 0
read 47 16:27:45: runs ended 0
read 48 16:28:45: runs ended 0
read 49 16:29:45: runs ended 0
read 50 16:30:45: runs ended 0
read 51 16:31:45: runs ended 0
read 52 16:32:45: runs ended 0
read 53 16:33:45: runs ended 0
read 54 16:34:45: runs ended 0
read 55 16:35:45: runs ended 0
read 56 16:36:45: runs ended 0
read 57 16:37:45: runs ended 0
read 58 16:38:45: runs ended 0
read 59 16:39:45: runs ended 0
read 60 16:40:45: runs ended 0
read 61 16:41:45: runs ended 0
read 62 16:42:45: runs ended 0
read 63 16:43:45: runs ended 0
read 64 16:44:45: runs ended 0
read 65 16:45:45: runs ended 0
read 66 16:46:45: runs ended 0
read 67 16:47:45: runs ended 0
read 68 16:48:45: runs ended 0
read 69 16:49:45: runs ended 0
read 70 16:50:45: runs ended 0
read 71 16:51:45: runs ended 0
read 72 16:52:45: runs ended 0
read 73 16:53:45: runs ended 0
read 74 16:54:45: runs ended 0
read 75 16:55:45: runs ended 0
read 76 16:56:45: runs ended 0
read 77 16:57:45: runs ended 0
read 78 16:58:45: runs ended 0
read 79 16:59:45: runs ended 0
read 80 17:00:45: runs ended 0
read 81 17:01:45: runs ended 0
read 82 17:02:45: runs ended 0
read 83 17:03:45: runs ended 0
read 84 17:04:45: runs ended 0
read 85 17:05:45: runs ended 0
read 86 17:06:45: runs ended 0
read 87 17:07:45: runs ended 0
read 88 17:08:45: runs ended 0
read 89 17:09:45: runs ended 0
read 90 17:10:45: runs ended 0
read 91 17:11:45: runs ended 0
read 92 17:12:45: runs ended 0
read 93 17:13:45: runs ended 0
read 94 17:14:45: runs ended 0
read 95 17:15:45: runs ended 0
read 96 17:16:45: runs ended 0
read 97 17:17:45: runs ended 0
read 98 17:18:45: runs ended 0
read 99 17:19:45: runs ended 0
read 100 17:20:45: runs ended 0
read 101 17:21:45: runs ended 0
read 102 17:22:45: runs ended 0
read 103 17:23:45: runs ended 0
read 104 17:24:45: runs ended 0
read 105 17:25:45: runs ended 0
read 106 17:26:45: runs ended 0
read 107 17:27:45: runs ended 0
read 108 17:28:45: runs ended 0
read 109 17:29:45: runs ended 0
read 110 17:30:45: runs ended 0
read 111 17:31:45: runs ended 0
read 112 17:32:45: runs ended 0
read 113 17:33:45: runs ended 0
read 114 17:34:45: runs ended 0
read 115 17:35:45: runs ended 0
read 116 17:36:45: runs ended 0
read 117 17:37:45: runs ended 0
read 118 17:38:45: runs ended 0
read 119 17:39:45: runs ended 0
```

`state/ssh-boss.json`, whole — `tz70-work--state--ssh-boss.json` (SHA-256 `7a13cf32e75c42c1edfec4e67e77c450e84e599c40779ca60ed010eb41f68546`):

```
{
 "added_at": 1797442129.3273144,
 "bits": 256,
 "fp": "SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE",
 "key": "added",
 "started": 1797441890.2725585,
 "type": "ssh-ed25519",
 "verdict": "NOKEY"
}
```

### 2.7 §3.7 — `ssh after`

`tz70-work--logs--37-ssh-after.log` (SHA-256 `ec7f2225892bb6e4a79f07ae42ae10510ea171c7bb4a67e27c22364712208ebc`), whole:

```
[2026-12-16T17:44:03Z] TZ-70 tz70-capture-host-ssh.py ssh after, python 3.12.3
[2026-12-16T17:44:03Z] SSH after sshd -t exit 0
[2026-12-16T17:44:03Z] SSH after in force for root, from an address outside: port 22
[2026-12-16T17:44:03Z] SSH after in force for root, from an address outside: permitrootlogin yes
[2026-12-16T17:44:03Z] SSH after in force for root, from an address outside: pubkeyauthentication yes
[2026-12-16T17:44:03Z] SSH after in force for root, from an address outside: passwordauthentication yes
[2026-12-16T17:44:03Z] SSH after in force for root, from an address outside: kbdinteractiveauthentication no
[2026-12-16T17:44:03Z] SSH after in force for root, from an address outside: authenticationmethods any
[2026-12-16T17:44:03Z] SSH after in force for root, from an address outside: usepam yes
[2026-12-16T17:44:03Z] SSH after in force for root, from an address outside: permitemptypasswords no
[2026-12-16T17:44:03Z] SSH after in force for root, from an address outside: authorizedkeysfile .ssh/authorized_keys .ssh/authorized_keys2
[2026-12-16T17:44:03Z] SSH after in force for root, from an address outside: maxauthtries 6
[2026-12-16T17:44:03Z] SSH after in force for ai_developer: passwordauthentication yes, kbdinteractiveauthentication no
[2026-12-16T17:44:03Z] SSH after in force for linuxuser: passwordauthentication yes, kbdinteractiveauthentication no
[2026-12-16T17:44:03Z] SSH after sshd_config: present; Include lines [(12, '/etc/ssh/sshd_config.d/*.conf')]; lines setting an authentication keyword [(71, 'kbdinteractiveauthentication', 'no'), (94, 'usepam', 'yes'), (132, 'permitrootlogin', 'yes')]; Match lines in sshd's files 0
[2026-12-16T17:44:03Z] SSH after the drop-ins' directory: ['50-cloud-init.conf']
[2026-12-16T17:44:03Z] SSH after drop-in 50-cloud-init.conf: file mode 0600 uid 0 bytes 27 sha256 6bf43c7543d384fe7c3442bd97b1c91b9da62b51521184b6c1e421a7ef8bac1d, read by sshd True, sets [('passwordauthentication', 'yes')]
[2026-12-16T17:44:03Z] SSH after Include of the drop-ins before every password keyword of sshd_config: True
[2026-12-16T17:44:03Z] SSH after /etc/ssh/sshd_config.d/00-btc-5m-twap.conf: absent; guard tz70-ssh-revert.timer: inactive
[2026-12-16T17:44:03Z] SSH after ssh.service {'ActiveState': 'active', 'UnitFileState': 'enabled', 'MainPID': '1301404'}; ssh.socket {'ActiveState': 'inactive', 'UnitFileState': 'disabled'}
[2026-12-16T17:44:03Z] SSH after methods sshd offers root: ['publickey,password'] (read from loopback)
[2026-12-16T17:44:03Z] SSH after account root uid 0 shell /bin/bash password P
[2026-12-16T17:44:03Z] SSH after account linuxuser uid 1000 shell /bin/bash password L
[2026-12-16T17:44:03Z] SSH after account ai_developer uid 1001 shell /bin/bash password P
[2026-12-16T17:44:03Z] SSH after ai_developer's authorized_keys: 1 key lines
[2026-12-16T17:44:03Z] SSH after ai_developer's authorized_keys #1: ssh-ed25519 256 bits SHA256:nASn+RFUHI9m31HWQdGme4TYwyK2iikzajXVE7V5uQo, options no, comment yes
[2026-12-16T17:44:03Z] SSH after ai_developer's authorized_keys2: absent
[2026-12-16T17:44:03Z] SSH after linuxuser's authorized_keys: 0 key lines
[2026-12-16T17:44:03Z] SSH after linuxuser's authorized_keys2: absent
[2026-12-16T17:44:03Z] SSH after root's authorized_keys: 1 key lines
[2026-12-16T17:44:03Z] SSH after root's authorized_keys #1: ssh-ed25519 256 bits SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE, options no, comment yes
[2026-12-16T17:44:03Z] SSH after root's authorized_keys2: absent
[2026-12-16T17:44:03Z] SSH after /var/log/btmp: 224523 failed login records
[2026-12-16T17:44:03Z] SSH after /var/log/btmp.1: 533117 failed login records
[2026-12-16T17:44:03Z] G-SSH K1 the drop-in at its SHA-256, 0644, root's: FAIL
[2026-12-16T17:44:03Z] G-SSH K2 root, from an address outside: passwordauthentication no, kbdinteractiveauthentication no, permitrootlogin without-password, pubkeyauthentication yes: FAIL
[2026-12-16T17:44:03Z] G-SSH K3 every login account refused a password: FAIL
[2026-12-16T17:44:03Z] G-SSH K4 publickey alone offered: FAIL
[2026-12-16T17:44:03Z] G-SSH K5 the guard inactive and sshd -t passing: PASS
[2026-12-16T17:44:03Z] G-SSH K6 the Boss's key among root's, and his login by it after the reload: FAIL
[2026-12-16T17:44:03Z] G-SSH FAIL: 1 of 6
[2026-12-16T17:44:03Z] PEAK 23883776 bytes; refused by the hook 0; exit 4
ssh after exit=4
```

### 2.8 §3.8 — closing reads and G-PRINT

Free space over the recorder's floor at the close: `8,515,391,488 − 2,000,000,000 = 6,515,391,488` bytes.

`tz70-work--logs--38-host.log` (SHA-256 `186e09e3851eb919c2e3b0e47f071a7d78af2320d4c2461787b21a23268200e4`), whole:

```
Wed Dec 16 05:44:13 PM UTC 2026
1797443053
1
MemTotal:         978640 kB
MemAvailable:     188840 kB
SwapTotal:       3174396 kB
SwapFree:        2334308 kB
2026-08-02 07:24:32
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8515391488
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
10
3.12.3
MainPID=0
Result=success
NRestarts=0
Id=btc-recorder.service
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

MainPID=0
Result=success
NRestarts=0
Id=btc-rewardbook.service
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

Result=success
Id=btc-rewardbook-archive.timer
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=

MainPID=1301335
Result=success
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:24 UTC

MainPID=1301593
Result=success
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:28 UTC

MainPID=1301404
Result=success
NRestarts=0
Id=ssh.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Wed 2026-12-09 06:35:24 UTC

Result=success
Id=ssh.socket
ActiveState=inactive
UnitFileState=disabled
ActiveEnterTimestamp=
disabled
exit=1
2094384334	/var/lib/btc-recorder
898756193	/root/btc-forensics
3648
1
/usr/sbin/sshd
/usr/bin/ssh
/usr/bin/tmux
/usr/bin/journalctl
/usr/bin/systemd-run
/usr/bin/timeout
tmux 3.4
OpenSSH_9.6p1 Ubuntu-3ubuntu13.20, OpenSSL 3.0.13 30 Jan 2024
btc-tz70 socket exit=0
drop-in exit=1
1
/root/btc-5m-twap       0668c5b [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz70-work/wt      806e898 [tz-70-capture-host-ssh]
/tmp/claude-0/-root-btc-5m-twap/ea3abc49-2fe1-585a-b5c2-1a89a33882ae/scratchpad
total 28
drwx------  5 root root  4096 Dec 16 15:37 .
drwx------ 56 root root 12288 Dec 16 15:35 ..
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  3 root root  4096 Dec 16 15:35 437dbb6e-7894-49e4-8dd7-db14cd657ebc
drwx------  5 root root  4096 Dec 16 15:35 ea3abc49-2fe1-585a-b5c2-1a89a33882ae
```

`git ls-remote origin`: `tz70-work--logs--38-refs.log` (SHA-256 `931eebb5626e37490e100b02d5fed7de63989fb7691a7eced91730132d247704`) — 387 lines, the branch among them: `806e89846631482775cb56592e9fffc527b9fe7c refs/heads/tz-70-capture-host-ssh`.

`tz70-work--logs--38-print.log` (SHA-256 `9bb86c6ef9e33b840f8a6369202665b410338f7854b0f1d14720150181cca5cd`), whole:

```
G-PRINT IPv4 grep exit=1
G-PRINT hash grep exit=1
G-PRINT key grep exit=1
```

### 2.9 §9 — B-TMUX and B-RECLAIM-OWN

`tz70-work--logs--91-tmux.log` (SHA-256 `3767d31d266dcdca9bcaaaada21e8038f94e419715408be1edde3d71c54338e0`), whole:

```
2026-12-16T17:44:31.010609935Z
a server stands
kill-server exit=0
socket exit=1
```

`<S>/reclaim.log` (`/tmp/claude-0/-root-btc-5m-twap/ea3abc49-2fe1-585a-b5c2-1a89a33882ae/scratchpad/reclaim.log`, SHA-256 `724e40c059f4fc5874e1a76e881ef56bfa356ec97b3ee4010ca557212957f405`), whole, unfiltered:

```
Wed Dec 16 05:44:38 PM UTC 2026
[2026-12-16T17:44:38Z] TZ-70 tz70-capture-host-ssh.py reclaim /root/tz70-work, python 3.12.3
[2026-12-16T17:44:38Z] reclaim: /root/tz70-work/wt skipped: no file but its HEAD's, and HEAD 806e89846631482775cb56592e9fffc527b9fe7c is its upstream's
[2026-12-16T17:44:38Z] R copied dd09f7ce987fbcc46232edfccb1b23e49fb32f3f5559a88ddf85c3149dd6a50d /root/btc-forensics/tz70-work--logs--01-selftest.log
[2026-12-16T17:44:38Z] R copied 25246aba05fae74c125aea5c374b04764142e997243fecc56f08705d29f6208d /root/btc-forensics/tz70-work--logs--01-stage.log
[2026-12-16T17:44:38Z] R copied 28317df79ef87674f86d9d496964b2d952a666b8cd9f34b39ef01efc6fddff4e /root/btc-forensics/tz70-work--logs--02-fingerprint.log
[2026-12-16T17:44:38Z] R copied ffffc76b6e675913dbf310b5b686e8dd0b230807fc7ad5260f835e8bbfe92ece /root/btc-forensics/tz70-work--logs--03-host-gate.log
[2026-12-16T17:44:38Z] R copied edf072cf54217b0aa7940123350d34962160745a788e75ea8a30563ac1c2e1d5 /root/btc-forensics/tz70-work--logs--05-number.log
[2026-12-16T17:44:38Z] R copied 4a1788c228d0d2dd6ea39e172dd5e3dcb8deccb86f1fa9f0249626aa004f1149 /root/btc-forensics/tz70-work--logs--05-refs.log
[2026-12-16T17:44:38Z] R copied 7b2da452c8e7abfa75276202ece9a269e1cfaeb2f76f36e90baf0c53a97d20d9 /root/btc-forensics/tz70-work--logs--31-branch.log
[2026-12-16T17:44:38Z] R copied 61a13b5979df7aed08406162769a5e85cce90d19b85a0a778d9c630cf1211826 /root/btc-forensics/tz70-work--logs--31-pr.log
[2026-12-16T17:44:38Z] R copied df6a05b451122163f7ee5a9e87a5e072faa08d4fd38300c095ea91942300f120 /root/btc-forensics/tz70-work--logs--32-selftest.log
[2026-12-16T17:44:38Z] R copied fbdf208fcc15724ea138db3b228d595398db11365af763821a6b3c879280cb68 /root/btc-forensics/tz70-work--logs--33-reclaim-scratch.log
[2026-12-16T17:44:38Z] R copied 3c46bf684a461d7669331ac15310b730c23163a43da4bab297a7dca031bb8166 /root/btc-forensics/tz70-work--logs--33-scratch.log
[2026-12-16T17:44:38Z] R copied 61b7a300a1fbc62fc38351988ea56971645b05d912d810996d43f00b0450b375 /root/btc-forensics/tz70-work--logs--34-B-RECORDER.log
[2026-12-16T17:44:38Z] R copied 0c2c30e1cbc3626cf634b700cf84dc4f8e6ed2fd16732f2ae2c72c960e459253 /root/btc-forensics/tz70-work--logs--34-recorder-after.log
[2026-12-16T17:44:38Z] R copied 756258eceed9950ca78caae558bd952b87af9d9c4247fa0389171b8dce33e8d4 /root/btc-forensics/tz70-work--logs--34-recorder-before.log
[2026-12-16T17:44:38Z] R copied a626df66088262c76f9b8ada8ba386d61bcbca4b778378efc40b10cb7d02407e /root/btc-forensics/tz70-work--logs--35-B-SSH.log
[2026-12-16T17:44:38Z] R copied 15dff80b19142cc269601b3507efb79af28ad488ebaaee4cafa75e86a2bdf98b /root/btc-forensics/tz70-work--logs--35-ssh-before.log
[2026-12-16T17:44:38Z] R copied 8ff77758b34799d4627fe3363f61dab52ea4d9bb45ba6a461001f8f97f13e5c8 /root/btc-forensics/tz70-work--logs--36-wait.log
[2026-12-16T17:44:38Z] R copied ec7f2225892bb6e4a79f07ae42ae10510ea171c7bb4a67e27c22364712208ebc /root/btc-forensics/tz70-work--logs--37-ssh-after.log
[2026-12-16T17:44:38Z] R copied 186e09e3851eb919c2e3b0e47f071a7d78af2320d4c2461787b21a23268200e4 /root/btc-forensics/tz70-work--logs--38-host.log
[2026-12-16T17:44:38Z] R copied 9bb86c6ef9e33b840f8a6369202665b410338f7854b0f1d14720150181cca5cd /root/btc-forensics/tz70-work--logs--38-print.log
[2026-12-16T17:44:38Z] R copied 931eebb5626e37490e100b02d5fed7de63989fb7691a7eced91730132d247704 /root/btc-forensics/tz70-work--logs--38-refs.log
[2026-12-16T17:44:38Z] R copied 3767d31d266dcdca9bcaaaada21e8038f94e419715408be1edde3d71c54338e0 /root/btc-forensics/tz70-work--logs--91-tmux.log
[2026-12-16T17:44:38Z] R copied e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07 /root/btc-forensics/tz70-work--stage--research--tz70-capture-host-ssh.py
[2026-12-16T17:44:38Z] R copied 6c505d34a810b0f192b9dc2388f111159e21e77650142628616d25eaf5954cf8 /root/btc-forensics/tz70-work--state--recorder-after.json
[2026-12-16T17:44:38Z] R copied ccb603fbdae53b3c3407d9f1a113915840c0a5a56768ad3ecad2e6f8514ae84d /root/btc-forensics/tz70-work--state--recorder-before.json
[2026-12-16T17:44:38Z] R copied 64cd4f6c3c2f33eebb669687b0b99ee43d14ec0c1a5149d7d6fdec6d451762b1 /root/btc-forensics/tz70-work--state--ssh-after.json
[2026-12-16T17:44:38Z] R copied bbfc85a89b74b59248f73c117537e7ec40a1838f082d84e47b407ddb7052d109 /root/btc-forensics/tz70-work--state--ssh-before.json
[2026-12-16T17:44:38Z] R copied 7a13cf32e75c42c1edfec4e67e77c450e84e599c40779ca60ed010eb41f68546 /root/btc-forensics/tz70-work--state--ssh-boss.json
[2026-12-16T17:44:38Z] RECLAIM PASS: 28 files considered, 28 copied, 0 already held; the forensic store 3648 -> 3676 files
[2026-12-16T17:44:38Z] PEAK 24403968 bytes; refused by the hook 0; exit 0
tz70-work exit=1
/root/btc-5m-twap       0668c5b [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

Forensic store: 3,648 files before, 3,676 after.

## 3. Publication

- Branch `tz-70-capture-host-ssh` at `806e89846631482775cb56592e9fffc527b9fe7c`, one file, `research/tz70-capture-host-ssh.py`, `--numstat` `2256 0`; SHA-256 on the branch and in the stage both `e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07`.
- Pull request: https://github.com/seahomebatumi-ai/btc-5m-twap/pull/71 — open, not merged by the Executor.
- This report: straight to `main`, the one path pushed there. No Release, no asset (TZ-70 §2 item 10).
- Separation self-check (contract §4.2): the instrument is on its branch alone; `main` receives this report alone; no committed file was modified; the logs and state went to the forensic store, not to git.

## 4. Gate

### 4.1 to 4.2

`FINGERPRINT PASS`; H1 to H6, memory and disk gates PASS; `NUMBER PASS - 2 of 2`, the branch absent; `SELFTEST PASS: 144 checks, 144 passed; refused by the hook: 0` from the stage and from the worktree.

### 4.3 The recorder

| gate | PASS | read |
|---|---|---|
| **G-RECORDER** | `5 of 5` | R1 `inactive` PASS; R2 `disabled` PASS; R3 `MainPID 0` PASS; R4 no process PASS; R5 unit file kept PASS — **`G-RECORDER PASS: 5 of 5`**, `recorder after exit=0` |

### 4.4 sshd

| gate | PASS | read |
|---|---|---|
| **G-PRE** | `OPEN` or `KEYONLY` | **`G-PRE OPEN`** |
| **B-SSH** | `B-SSH CONFIRMED exit=0` in some run | **`B-SSH NOKEY exit=4`**, run 1 of 1 — not PASS |
| **G-SSH** | `6 of 6` | **`G-SSH FAIL: 1 of 6`** — K1, K2, K3, K4, K6 FAIL; K5 PASS; `ssh after exit=4` |

Per TZ-70 §4.4 these are measurements of the host and of the Boss's logins, not a BLOCK.

### 4.5 After

**G-PRINT PASS** — `G-PRINT IPv4 grep exit=1`, `G-PRINT hash grep exit=1`, `G-PRINT key grep exit=1`; B-TMUX `socket exit=1`; `RECLAIM PASS`; `tz70-work exit=1`.

### 4.6 §1.6's row taken

**B-WAIT's bound — `120` minutes from a hand-over, no run ended.** Handed at about 15:40:44 UTC; B-WAIT's last read at 17:39:45 UTC printed `runs ended 0`; the Boss's run, started 17:24:50 UTC, was still standing at the bound and ended `B-SSH NOKEY exit=4` at 17:43:52 UTC — his key added at 17:28:49, a login of root by password at 17:32:35 told him to choose the key, no login by the key within 900 s. No guard was armed and no drop-in written. By §3.6 ("His «нет», the third run, `REFUSED` or B-WAIT's bound is §1.6's row") B-SSH was not handed again. §9's B-TMUX found `a server stands` — the window's 120 s «Enter» prompt after NOKEY — and ended it.

**Left on the host:** the recorder's unit disabled and stopped, its store, worktree, unit file and interpreter kept; root's `authorized_keys` holding one line, the Boss's ED25519 key `SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE` (comment `boss-termius-tz70`) — where before it held none; sshd unchanged, root taking `publickey,password`.

## 5. Validation

| V | what | read | asserted |
|---|---|---|---|
| V1 | §0.1's script | one line: 2,256 lines, 117,502 bytes, `e652d409…` as the table | asserted, PASS |
| V2 | `I0 fingerprint` | `FINGERPRINT PASS: …literals 2 of 2 equal` | asserted, PASS |
| V3 | §0.3 | H1–H6, memory 264,658,944 ≥ 119,900,000, disk 8,545,677,312 ≥ 4,461,691,000; over the floor 6,545,677,312 | asserted, PASS |
| V4 | `I0 number`, `I0 refs` | `NUMBER PASS - 2 of 2`; the branch absent | asserted, PASS |
| V5 | §3.1 | one file, `--numstat` `2256 0`; PR #71 opened | asserted, PASS |
| V6 | `I0 selftest`, `I selftest` | 144 of 144, refused 0, both | asserted, PASS |
| V7 | `I scratch`, B-RECLAIM-SCRATCH | 4 earlier directories named and removed, each `exit=1`; 2 live | asserted, PASS |
| V8 | recorder before / B-RECORDER / after | feed printed; `disable exit=0`; `G-RECORDER PASS: 5 of 5`; `recorder after exit=0` | asserted, PASS |
| V9 | `ssh before` | facts printed; `G-PRE OPEN`; `ssh before exit=0` | read |
| V10 | B-WAIT, B-SSH | B-WAIT reads 0 to 119; final line `B-SSH NOKEY exit=4` | read |
| V11 | `ssh after` | `G-SSH FAIL: 1 of 6` | read |
| V12 | G-PRINT | three `exit=1` | asserted, PASS |
| V13 | §3.8 | §0.3's reads again; refs 387 lines, the branch among them | recorded |
| V14 | every mode's `PEAK` | 23,883,776 to 27,680,768 bytes, all under 50,000,000 | recorded |
| V15 | §9 | `socket exit=1`; `RECLAIM PASS`; `tz70-work exit=1`; worktrees: the primary checkout and `/root/btc-recorder-svc` | asserted, PASS |

## 6. What could not be implemented as written

1. **B-WAIT was stopped by the harness one read short of its own bound.** Run as a background command with a requested limit of 7,300,000 ms, the harness's maximum is 7,200,000 ms; it was stopped after `read 119 17:39:45: runs ended 0`, so its own `read 120` and its closing `grep` of final lines never ran, and `logs/36-wait.log` holds no `B-SSH … exit=` line. The bound's instant, 120 minutes from the hand-over, passed with no run ended (`logs/35-B-SSH.log` had no final line until 17:43:52), and the Executor took §1.6's B-WAIT row on that reading. A later TZ's B-WAIT of 121 reads 60 s apart does not fit the harness's 2-hour limit.
2. **Two of §1.6's rows met.** Run 1 ended `NOKEY`, whose row has the Executor ask the Boss once whether to run it again; it ended 3 minutes after B-WAIT's bound, whose row hands nothing more. §3.6 names B-WAIT's bound among the conditions that end the hand-overs, so the Executor did not ask. The Architect decides whether a repeat is a TZ-70a.
3. **The Executor let run 1 end by itself after B-WAIT's bound** (at most 900 s from the key's addition, it ended at 17:43:52) before §3.7, instead of ending the Boss's server at the bound; nothing was armed. §9's B-TMUX ended the server that still stood (its «Enter» prompt).
4. **One message to the Boss beyond the TZ's text:** at 17:41 UTC, while run 1 waited, the Executor told him in Russian to open a new connection choosing the key, not the password — the hand-over's own step 2 restated. No login by the key followed.
5. **The hand-over's wait:** the Boss started B-SSH at 17:24:50 UTC, about 104 minutes after the hand-over; Termius's new connection used the password (17:32:35), as the instrument told him.
6. **Found by `ssh before`, deciding nothing in this run:** an account `ai_developer` (uid 1001) has a usable password and one ED25519 key in its `authorized_keys`, and is offered a password by sshd; the journal's acceptances from 2026-10-06 list one account and method alone, root by password — no login of `ai_developer`, and no login by any key. `linuxuser` (uid 1000) is locked, no key. btmp: 222,869 failed records before, 224,523 after, `btmp.1` 533,117. Root accepted by password 244 logins from 7 addresses, 2026-10-06T19:56:18Z to 2026-12-14T09:00:08Z.
7. `I0 refs` printed 384 lines where map §1 read 385 on 2026-12-14; printed, no threshold.
8. The branch's commit carries the committer identity git derived on the host (`root@vultr.guest`), and the commit message is the TZ's, unchanged.
