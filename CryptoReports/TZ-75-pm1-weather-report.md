# TZ-75 report — PM1's gate: a post-only bid for the favourite one tick above the best bid on Polymarket's weather markets, by days — **UNDECIDABLE**

**Canonical filename:** `TZ-75-pm1-weather-report.md`, from the TZ's `TZ-75-pm1-weather.md`. **Executed** 2026-12-19, 06:07 to about 09:40 UTC, on the capture host, by Claude Opus 5.5 — the model the TZ names. **Reading: UNDECIDABLE** — 46 units, t against 0 `1.217939` and against 1 cent `-1.612724`, beside the critical t `2.9520791273444186200` (45 df, `1/400`). By the TZ's §1 decisions: **no robot on this edge.**

Every figure below is quoted from a log line the instrument or the reference printed. Every log under `/root/tz75-work/logs/` is kept in `/root/btc-forensics/` as `tz75-work--logs--<name>` (§9).

## 0. Fingerprint

**Map revision read:** `2026-12-19-d` (map §0's revision string). **Anchors read from map §0:** `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3` — each equal to the TZ's header. `A2`, `A4`, `A5` and `A6` re-derived by `I0 fingerprint` (`logs/02-fingerprint.log`):

```
[2026-12-19T06:07:30Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-12-19T06:07:30Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-12-19T06:07:30Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-12-19T06:07:30Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-12-19T06:07:30Z] FINGERPRINT PASS: revision 2026-12-19-d; anchors 6 of 6, 4 re-derived; rows 98: frozen 95 of 95 equal, tracked 2, reported 1
```

The map's own line: `SYSTEM-MAP.md` — 1305 lines 477908 bytes sha256 7dbfb2a7a09e54cbd9a1c63031735818263d3f9209a43995b4c392379cc4bf80.

**Every row of map §0's table** (98 rows: 95 `frozen`, every one equal; 2 `tracked`; 1 `reported`), as `I0 fingerprint` printed it from the primary checkout at `main` `d7cc705`:

| path | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,305 | 477,908 | `7dbfb2a7a09e54cbd9a1c63031735818263d3f9209a43995b4c392379cc4bf80` | reported |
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
| `engine/km1-bot.py` | 3,595 | 210,313 | `83ad1562d6d59eaf1085e79d3e428fe7ad9a82d23eb8c8cda99ae5bf389e4499` | frozen equal |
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

**Host gate, §0.3** (`logs/03-host-gate.log`, 06:07:37 UTC): **H1** one `manifest.json` path printed; **H2** `/dev/vda2`, size `31612203008`, `grep -c` `10`; **H3** `3.12.3`; **H4** `gh` logins `1`; **memory** `MemAvailable` `198516` kB = `203,280,384` bytes at the first read, above `157,499,106` (no reread needed); **disk** `avail` `8,461,676,544`, above `6,361,691,000`. Six of six PASS. Printed, no threshold: free over the floor `4,099,985,544` bytes; `telemetry-watch.service` `disabled` (`exit=1`); `du -sb` recorder `2,094,384,334`, reward book `608,961,281`, forensic store `926,601,812` bytes in `3,723` files; worktrees the primary checkout and `/root/btc-recorder-svc`; the five units as §5 G-STILL quotes them.

```
Sat Dec 19 06:07:37 AM UTC 2026
1797660457
1
MemTotal:         978640 kB
MemAvailable:     198516 kB
SwapTotal:       3174396 kB
SwapFree:        2456300 kB
2026-08-02 07:24:32
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8461676544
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
926601812	/root/btc-forensics
3723
1
/root/btc-5m-twap       d7cc705 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/55f47e00-f7e5-527b-8d0b-1a3186e221b1/scratchpad
total 36
drwx------  7 root root  4096 Dec 19 06:06 .
drwx------ 56 root root 12288 Dec 19 06:06 ..
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  5 root root  4096 Dec 19 06:06 55f47e00-f7e5-527b-8d0b-1a3186e221b1
drwx------  3 root root  4096 Dec 18 14:58 92532f93-dcf5-4787-a30a-471e21c38783
drwx------  3 root root  4096 Dec 19 06:06 9ed11169-1116-47c7-8732-b2ced18d1bbe
drwx------  5 root root  4096 Dec 18 14:58 eaf9a17b-e525-54bf-a108-2dda5c6a1ca0
```

**§0.5** — `I0 number` (`logs/05-number.log`):

```
[2026-12-19T06:07:50Z] origin/main d7cc705a02f7ba99881c704dbd6582acb2d8791f: 175 paths under CryptoTZ/ and CryptoReports/; of the number TZ-75-: ['CryptoTZ/TZ-75-pm1-weather.md'] and []
[2026-12-19T06:07:50Z] NUMBER PASS - 2 of 2
```

`git ls-remote origin` (`logs/05-refs.log`), counted by prefix (`logs/05-refs-summary.log`); neither `refs/heads/tz-75-pm1-weather` nor `refs/tags/tz-75-pm1-inputs` existed, and `main` carried revision `2026-12-19-d`. The lines beyond map §1's last read (TZ-74's, 386 lines) are the four named there as added since — `tz-74-pm0-maker`'s head, `refs/pull/72/head` and the tag `tz-74-pm0-inputs`, all at `1c5f1f7` — and `HEAD`/`main` at `d7cc705`, this TZ's upload:

```
--- counts by prefix
      1 HEAD
     13 other tag lines
     59 pairbook-streams-*
      1 refs/heads/main
     48 refs/heads/tz-*
     71 refs/pull/*
    196 rewardbook-streams-*
total lines: 389
--- lines beyond map §1's TZ-74 read (2026-12-18) and its named additions
d7cc705a02f7ba99881c704dbd6582acb2d8791f	HEAD
d7cc705a02f7ba99881c704dbd6582acb2d8791f	refs/heads/main
1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2	refs/heads/tz-74-pm0-maker
1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2	refs/pull/72/head
1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2	refs/tags/tz-74-pm0-inputs
```

## 1. Input

**Nothing was re-collected from an earlier run and nothing earlier was reused:** every venue reply this report rests on was requested by this run on 2026-12-19 and kept before it was used. The TZ file `CryptoTZ/TZ-75-pm1-weather.md` (2,366 lines) at `main` `d7cc705`; the map, §0 above. §0.1's script staged (`logs/01-stage.log`, `exit=0`):

| staged file | lines | bytes | SHA-256 |
|---|---|---|---|
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `research/tz74-pm0-maker.py` | 1,097 | 64,937 | `e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7` |
| `research/tz75-pm1-weather.py` | 1,191 | 70,766 | `a522a0bfcb4abe8858afde7ec6c160e919808d68a041722ba1c91c3a422634f1` |
| `tz75-reference.py` | 297 | 13,488 | `957ae5162f42b4b5fc85b46746dc0ee1f3db53c31712a05ab238c4d0ecfbc3c1` |

Each equal to the TZ's §0.1 table. The worktree's three files at the same hashes (`logs/31-branch.log`):

```
a522a0bfcb4abe8858afde7ec6c160e919808d68a041722ba1c91c3a422634f1  /root/tz75-work/wt/research/tz75-pm1-weather.py
e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7  /root/tz75-work/wt/research/tz74-pm0-maker.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  /root/tz75-work/wt/research/tz56-k0-favourite.py
```

**The kept replies** (each reply one gzip member, url, bytes, SHA-256 and body), sizes and SHA-256 from `pack` (`logs/310-pack-1.log`) and `agree` (`logs/35-agree.log`):

| file | bytes | SHA-256 | replies |
|---|---|---|---|
| `run/raw-frame-polymarket.jsonl.gz` | 1,059,248,409 | `1735287e8a429c19fac816f0ff79b4c1c21be5cb5b8d6adea95b89598b40a630` | 23,193 listing pages |
| `run/raw-census-polymarket.jsonl.gz` | 395,125,505 | `4def48d1875139ccb44f92cde4c40b06f0619ecce307d3761440d08e6d7c9238` | 52,050 fill requests |
| `rehearsal/raw-frame-polymarket.jsonl.gz` | 24,144,972 | `eeb732a199414d6e2b77fd3094e463d1c3b04c5460854e5ce42b2e43299a4666` | 519 listing pages |
| `rehearsal/raw-census-polymarket.jsonl.gz` | 5,419,091 | `f58d5b8812a84dfede0de8da6bdd0f65d060c8025d1eda4b0ed899c99821711d` | 883 fill requests |
| `rehearsal/raw-frame-polymarket.jsonl.gz.idx` | 4,428 | `13085254fb4ef727dd4d29271eadec3b41abe489da995654ce7b8168ab45d7c1` | index |
| `rehearsal/raw-census-polymarket.jsonl.gz.idx` | 6,870 | `2909ae5be8844c589a823b41424576048fd31dc7886f4ed3904b4e7daac3e024` | index |

**Derived files** — `run/frame-polymarket.jsonl` `23,692,385` bytes, SHA-256 `b677aec58de867740925ae4eaf9b912df49741afe7bc651e2e24dea376739e3f`, 52,040 rows; `run/census-polymarket.jsonl` `18,816,088` bytes, SHA-256 `ee93d78040b16c45cbe7d1b422912471dc6cb07b539aab1cf0c7c4e273ad191a`, 52,040 lines — each recorded in `state.json` and rebuilt byte for byte by `recensus` (§5 V8).

**Files this report names by SHA-256** (TZ §8):

| file | bytes | SHA-256 |
|---|---|---|
| `state.json` | 1,755 | `b50b2e66a4870610b93ef3862f7dc999c3a91af66fb8ffd2c6350a0bdc812a38` |
| `read-ledger.jsonl` (10 lines) | — | `b0f689844d718c3567851d4267ab80e28b94de649a3d647e31e49bd433db6106` |
| `release-set.json` | 1,610 | `2b3335e1eb00e19c4aff7fcbd966434cf6ec172297aeb4169dd52e0eb9a7abea` |
| `release-notes.md` | 575 | `c1cf396af7ee0b8d7f1b353a85d8a1178fd80db3bdcf7cd7c436e4c2fa09de69` |
| `verify.json` | 2,996 | `3406d4deec3cd192ac0fbe4f34a6a20f2af4e8016d8f322b5aa6ccb21ddfe967` |
| `run/score.json` | 11,799 | `db0fc8151cd97eb40ffba96ed7874a1b472291814d462db02c780c603f28fe94` |
| `rehearsal/instrument.json` | 876 | `a95a85a8353778cb1146a402edc9ad056a197ff05f8b658cecba48e433c90dc7` |
| `rehearsal/reference.json` | 876 | `a95a85a8353778cb1146a402edc9ad056a197ff05f8b658cecba48e433c90dc7` |

The two figure files hold the same bytes, as TZ §3.10 says they do where they agree.

## 2. Measurements

### 2.1 G-REHEARSAL — 2026-11-28: the instrument's eleven figures and the reference's

`I rehearse` (`logs/35-rehearse.log`):

```
[2026-12-19T06:09:37Z] polymarket 2026-11-28T00:00:00Z: 519 pages, 51809 markets listed
[2026-12-19T06:09:37Z] rehearsal frame: 883 rows in 80 series-days; others {'domain': 46046, 'late': 262, 'outside': 4494, 'result': 75, 'weather': 49}; 519 pages, 0 replayed, 519 new, 56 s
[2026-12-19T06:10:17Z] census: 300 rows of 883 in 40 s; 117 s projected for all
[2026-12-19T06:11:39Z] wrote /root/tz75-work/rehearsal/census-polymarket.jsonl 292531 bytes sha256 64cf23abdf704c1791099c2322f882a742403df70062961ee25b41602a4baba4
[2026-12-19T06:11:39Z] rehearsal census: 883 rows, 188 members; {'None': 188, 'no_trade': 695}; 883 requests, 0 replayed, 883 new, 121 s
[2026-12-19T06:11:39Z] rehearsal retries {}, requests {'gamma-api.polymarket.com': 519, 'data-api.polymarket.com': 883}
[2026-12-19T06:11:39Z] rehearsal rows            883
[2026-12-19T06:11:39Z] rehearsal keys            80
[2026-12-19T06:11:39Z] rehearsal reasons         {'domain': 46046, 'late': 262, 'outside': 4494, 'result': 75, 'weather': 49}
[2026-12-19T06:11:39Z] rehearsal pages           519
[2026-12-19T06:11:39Z] rehearsal requests        883
[2026-12-19T06:11:39Z] rehearsal census_reasons  {'None': 188, 'no_trade': 695}
[2026-12-19T06:11:39Z] rehearsal members         188
[2026-12-19T06:11:39Z] rehearsal sub_cent        187
[2026-12-19T06:11:39Z] rehearsal digest          225ea667c930ad1830670fbf4e5699fd7d99dfeebda7244887c517a9867af96a
[2026-12-19T06:11:39Z] rehearsal weight          188/11
[2026-12-19T06:11:39Z] rehearsal day_mean        -38322424677/1880000000000
[2026-12-19T06:11:39Z] rehearsal: the day's mean money a share -0.020384268445 over 188 members in 59 series-days (recorded)
[2026-12-19T06:11:39Z] wrote /root/tz75-work/rehearsal/instrument.json 876 bytes sha256 a95a85a8353778cb1146a402edc9ad056a197ff05f8b658cecba48e433c90dc7
[2026-12-19T06:11:39Z] rehearsal: 11 figures and 4 kept-reply files written for agree
```

`R /root/tz75-work/rehearsal` (`logs/35-reference.log`):

```
reference: wrote /root/tz75-work/rehearsal/reference.json sha256 a95a85a8353778cb1146a402edc9ad056a197ff05f8b658cecba48e433c90dc7
reference census_reasons  {'None': 188, 'no_trade': 695}
reference day_mean        -38322424677/1880000000000
reference digest          225ea667c930ad1830670fbf4e5699fd7d99dfeebda7244887c517a9867af96a
reference keys            80
reference members         188
reference pages           519
reference reasons         {'domain': 46046, 'late': 262, 'outside': 4494, 'result': 75, 'weather': 49}
reference requests        883
reference rows            883
reference sub_cent        187
reference weight          188/11
exit=0
```

### 2.2 The frame — G-FRAME

`I frame` (`logs/36-frame.log`), 06:11:58 to 06:53:21 UTC, one run, no replay:

```
[2026-12-19T06:11:58Z] now 2026-12-19T06:11:58Z, after 2026-10-28T12:00:00Z
[2026-12-19T06:11:58Z] MemAvailable 203137024 bytes, floor 157499106; free 8401518592 bytes, gate 6361691000
[2026-12-19T06:53:21Z] polymarket frame: 52040 rows in 4678 series-days; others {'created': 2402, 'domain': 1841630, 'late': 9282, 'outside': 4722, 'pilot': 5126, 'result': 20188, 'weather': 108187}; 23193 pages, 0 replayed, 23193 new, 2483 s; retries {}
[2026-12-19T06:53:21Z] G-FRAME PASS: 52040 rows, at most 82500; 49 of the 55 days with at least 10 rows
```

Each day's listing, pages and markets listed:

```
[2026-12-19T06:12:30Z] polymarket 2026-09-02T00:00:00Z: 300 pages, 29904 markets listed
[2026-12-19T06:12:57Z] polymarket 2026-09-03T00:00:00Z: 253 pages, 25214 markets listed
[2026-12-19T06:13:30Z] polymarket 2026-09-04T00:00:00Z: 306 pages, 30547 markets listed
[2026-12-19T06:14:40Z] polymarket 2026-09-05T00:00:00Z: 646 pages, 64538 markets listed
[2026-12-19T06:15:35Z] polymarket 2026-09-06T00:00:00Z: 501 pages, 50084 markets listed
[2026-12-19T06:15:59Z] polymarket 2026-09-07T00:00:00Z: 229 pages, 22863 markets listed
[2026-12-19T06:16:30Z] polymarket 2026-09-08T00:00:00Z: 280 pages, 27967 markets listed
[2026-12-19T06:17:07Z] polymarket 2026-09-09T00:00:00Z: 350 pages, 34909 markets listed
[2026-12-19T06:17:37Z] polymarket 2026-09-10T00:00:00Z: 279 pages, 27832 markets listed
[2026-12-19T06:18:08Z] polymarket 2026-09-11T00:00:00Z: 295 pages, 29420 markets listed
[2026-12-19T06:19:14Z] polymarket 2026-09-12T00:00:00Z: 611 pages, 61012 markets listed
[2026-12-19T06:20:17Z] polymarket 2026-09-13T00:00:00Z: 590 pages, 58957 markets listed
[2026-12-19T06:20:49Z] polymarket 2026-09-14T00:00:00Z: 300 pages, 29966 markets listed
[2026-12-19T06:21:23Z] polymarket 2026-09-15T00:00:00Z: 319 pages, 31892 markets listed
[2026-12-19T06:21:56Z] polymarket 2026-09-16T00:00:00Z: 309 pages, 30810 markets listed
[2026-12-19T06:22:24Z] polymarket 2026-09-17T00:00:00Z: 255 pages, 25429 markets listed
[2026-12-19T06:22:56Z] polymarket 2026-09-18T00:00:00Z: 307 pages, 30662 markets listed
[2026-12-19T06:24:16Z] polymarket 2026-09-19T00:00:00Z: 766 pages, 76531 markets listed
[2026-12-19T06:25:36Z] polymarket 2026-09-20T00:00:00Z: 714 pages, 71370 markets listed
[2026-12-19T06:26:00Z] polymarket 2026-09-21T00:00:00Z: 226 pages, 22554 markets listed
[2026-12-19T06:26:26Z] polymarket 2026-09-22T00:00:00Z: 254 pages, 25349 markets listed
[2026-12-19T06:26:54Z] polymarket 2026-09-23T00:00:00Z: 258 pages, 25770 markets listed
[2026-12-19T06:27:20Z] polymarket 2026-09-24T00:00:00Z: 251 pages, 25029 markets listed
[2026-12-19T06:27:51Z] polymarket 2026-09-25T00:00:00Z: 296 pages, 29587 markets listed
[2026-12-19T06:28:55Z] polymarket 2026-09-26T00:00:00Z: 611 pages, 61044 markets listed
[2026-12-19T06:29:58Z] polymarket 2026-09-27T00:00:00Z: 599 pages, 59859 markets listed
[2026-12-19T06:30:32Z] polymarket 2026-09-28T00:00:00Z: 281 pages, 28000 markets listed
[2026-12-19T06:31:03Z] polymarket 2026-09-29T00:00:00Z: 291 pages, 29015 markets listed
[2026-12-19T06:31:27Z] polymarket 2026-09-30T00:00:00Z: 231 pages, 23048 markets listed
[2026-12-19T06:31:56Z] polymarket 2026-10-01T00:00:00Z: 263 pages, 26277 markets listed
[2026-12-19T06:32:27Z] polymarket 2026-10-02T00:00:00Z: 273 pages, 27270 markets listed
[2026-12-19T06:33:27Z] polymarket 2026-10-03T00:00:00Z: 568 pages, 56709 markets listed
[2026-12-19T06:34:17Z] polymarket 2026-10-04T00:00:00Z: 468 pages, 46747 markets listed
[2026-12-19T06:34:49Z] polymarket 2026-10-05T00:00:00Z: 305 pages, 30476 markets listed
[2026-12-19T06:35:20Z] polymarket 2026-10-06T00:00:00Z: 284 pages, 28365 markets listed
[2026-12-19T06:35:47Z] polymarket 2026-10-07T00:00:00Z: 258 pages, 25702 markets listed
[2026-12-19T06:36:13Z] polymarket 2026-10-08T00:00:00Z: 236 pages, 23566 markets listed
[2026-12-19T06:36:52Z] polymarket 2026-10-09T00:00:00Z: 366 pages, 36596 markets listed
[2026-12-19T06:38:32Z] polymarket 2026-10-10T00:00:00Z: 953 pages, 95292 markets listed
[2026-12-19T06:40:01Z] polymarket 2026-10-11T00:00:00Z: 844 pages, 84310 markets listed
[2026-12-19T06:40:38Z] polymarket 2026-10-12T00:00:00Z: 340 pages, 33964 markets listed
[2026-12-19T06:41:11Z] polymarket 2026-10-13T00:00:00Z: 309 pages, 30894 markets listed
[2026-12-19T06:41:47Z] polymarket 2026-10-14T00:00:00Z: 333 pages, 33288 markets listed
[2026-12-19T06:42:38Z] polymarket 2026-10-15T00:00:00Z: 476 pages, 47594 markets listed
[2026-12-19T06:43:11Z] polymarket 2026-10-16T00:00:00Z: 310 pages, 30902 markets listed
[2026-12-19T06:44:52Z] polymarket 2026-10-17T00:00:00Z: 961 pages, 96040 markets listed
[2026-12-19T06:46:19Z] polymarket 2026-10-18T00:00:00Z: 803 pages, 80225 markets listed
[2026-12-19T06:46:48Z] polymarket 2026-10-19T00:00:00Z: 277 pages, 27637 markets listed
[2026-12-19T06:47:24Z] polymarket 2026-10-20T00:00:00Z: 330 pages, 32961 markets listed
[2026-12-19T06:47:55Z] polymarket 2026-10-21T00:00:00Z: 298 pages, 29726 markets listed
[2026-12-19T06:48:35Z] polymarket 2026-10-22T00:00:00Z: 378 pages, 37719 markets listed
[2026-12-19T06:49:13Z] polymarket 2026-10-23T00:00:00Z: 356 pages, 35514 markets listed
[2026-12-19T06:51:06Z] polymarket 2026-10-24T00:00:00Z: 1070 pages, 106968 markets listed
[2026-12-19T06:52:38Z] polymarket 2026-10-25T00:00:00Z: 871 pages, 87056 markets listed
[2026-12-19T06:53:16Z] polymarket 2026-10-26T00:00:00Z: 355 pages, 35462 markets listed
```

Rows by day, as printed:

```
[2026-12-19T06:53:21Z] polymarket rows by day: {'2026-09-02T00:00:00Z': 0, '2026-09-03T00:00:00Z': 69, '2026-09-04T00:00:00Z': 1162, '2026-09-05T00:00:00Z': 1162, '2026-09-06T00:00:00Z': 1162, '2026-09-07T00:00:00Z': 1162, '2026-09-08T00:00:00Z': 1162, '2026-09-09T00:00:00Z': 1162, '2026-09-10T00:00:00Z': 1208, '2026-09-11T00:00:00Z': 1163, '2026-09-12T00:00:00Z': 1162, '2026-09-13T00:00:00Z': 1163, '2026-09-14T00:00:00Z': 1178, '2026-09-15T00:00:00Z': 1163, '2026-09-16T00:00:00Z': 1163, '2026-09-17T00:00:00Z': 1208, '2026-09-18T00:00:00Z': 1162, '2026-09-19T00:00:00Z': 1162, '2026-09-20T00:00:00Z': 1162, '2026-09-21T00:00:00Z': 1180, '2026-09-22T00:00:00Z': 1163, '2026-09-23T00:00:00Z': 1162, '2026-09-24T00:00:00Z': 1208, '2026-09-25T00:00:00Z': 1118, '2026-09-26T00:00:00Z': 1125, '2026-09-27T00:00:00Z': 1124, '2026-09-28T00:00:00Z': 1140, '2026-09-29T00:00:00Z': 1138, '2026-09-30T00:00:00Z': 1103, '2026-10-01T00:00:00Z': 1153, '2026-10-02T00:00:00Z': 1079, '2026-10-03T00:00:00Z': 1079, '2026-10-04T00:00:00Z': 1080, '2026-10-05T00:00:00Z': 1099, '2026-10-06T00:00:00Z': 1080, '2026-10-07T00:00:00Z': 1080, '2026-10-08T00:00:00Z': 1173, '2026-10-09T00:00:00Z': 1079, '2026-10-10T00:00:00Z': 1079, '2026-10-11T00:00:00Z': 1080, '2026-10-12T00:00:00Z': 1096, '2026-10-13T00:00:00Z': 1079, '2026-10-14T00:00:00Z': 1079, '2026-10-15T00:00:00Z': 1173, '2026-10-16T00:00:00Z': 1103, '2026-10-17T00:00:00Z': 1079, '2026-10-18T00:00:00Z': 1068, '2026-10-19T00:00:00Z': 843, '2026-10-20T00:00:00Z': 47, '2026-10-21T00:00:00Z': 10, '2026-10-22T00:00:00Z': 5, '2026-10-23T00:00:00Z': 0, '2026-10-24T00:00:00Z': 0, '2026-10-25T00:00:00Z': 0, '2026-10-26T00:00:00Z': 1}
```

Summed: **52,040 rows in 4,678 series-days** from **23,193 pages** in `2,483` s, retries `{}`; markets counted out by reason `created` 2,402, `domain` 1,841,630, `late` 9,282, `outside` 4,722, `pilot` 5,126, `result` 20,188, `weather` 108,187; no `version`, `named`, `shape`, `close`, `event` or `tick`. Days with at least 10 rows: 49 of 55. The six without are 2026-09-02 (0), 2026-10-22 (5), 2026-10-23, 2026-10-24 and 2026-10-25 (0 each) and 2026-10-26 (1). 2026-09-03 holds 69, 2026-10-19 843, 2026-10-20 47 and 2026-10-21 10.

### 2.3 The census — G-CENSUS

`I census` (`logs/37-census.log`). The first run, from 06:53:28 UTC, was stopped by the session's two-hour background limit at about 08:53:38 UTC (§6 item 1); `I census` was run again at 08:53:39, appending, and replayed the kept replies before going on:

```
[2026-12-19T06:53:28Z] now 2026-12-19T06:53:28Z, after 2026-10-28T12:00:00Z
[2026-12-19T06:53:28Z] MemAvailable 232706048 bytes, floor 157499106; free 7310327808 bytes, gate 6361691000
[2026-12-19T06:54:17Z] census: 300 rows of 52040 in 48 s; 8375 s projected for all
--- the run above was stopped by the session's background time limit at about 08:53:39 UTC; I census run again, appending (TZ-75 §3.7)
[2026-12-19T08:53:39Z] now 2026-12-19T08:53:39Z, after 2026-10-28T12:00:00Z
[2026-12-19T08:53:39Z] MemAvailable 207560704 bytes, floor 157499106; free 6954143744 bytes, gate 6361691000
[2026-12-19T08:53:40Z] census: 300 rows of 52040 in 0 s; 56 s projected for all
[2026-12-19T09:17:08Z] wrote /root/tz75-work/run/census-polymarket.jsonl 18816088 bytes sha256 ee93d78040b16c45cbe7d1b422912471dc6cb07b539aab1cf0c7c4e273ad191a
[2026-12-19T09:17:08Z] polymarket census: 52040 rows, 10020 members, 9932 of them below a cent; {'None': 10020, 'no_trade': 42020}; 52050 requests, 43640 replayed, 8410 new, 1409 s; retries {}
[2026-12-19T09:17:08Z] G-CENSUS PASS: 52040 rows read; 46 of the 55 days with at least 10 members
```

Members by day:

```
[2026-12-19T09:17:08Z] polymarket members by day: {'2026-09-02T00:00:00Z': 0, '2026-09-03T00:00:00Z': 2, '2026-09-04T00:00:00Z': 241, '2026-09-05T00:00:00Z': 229, '2026-09-06T00:00:00Z': 231, '2026-09-07T00:00:00Z': 234, '2026-09-08T00:00:00Z': 253, '2026-09-09T00:00:00Z': 245, '2026-09-10T00:00:00Z': 255, '2026-09-11T00:00:00Z': 241, '2026-09-12T00:00:00Z': 220, '2026-09-13T00:00:00Z': 239, '2026-09-14T00:00:00Z': 213, '2026-09-15T00:00:00Z': 233, '2026-09-16T00:00:00Z': 215, '2026-09-17T00:00:00Z': 227, '2026-09-18T00:00:00Z': 211, '2026-09-19T00:00:00Z': 216, '2026-09-20T00:00:00Z': 223, '2026-09-21T00:00:00Z': 247, '2026-09-22T00:00:00Z': 229, '2026-09-23T00:00:00Z': 215, '2026-09-24T00:00:00Z': 218, '2026-09-25T00:00:00Z': 222, '2026-09-26T00:00:00Z': 229, '2026-09-27T00:00:00Z': 192, '2026-09-28T00:00:00Z': 212, '2026-09-29T00:00:00Z': 222, '2026-09-30T00:00:00Z': 215, '2026-10-01T00:00:00Z': 239, '2026-10-02T00:00:00Z': 206, '2026-10-03T00:00:00Z': 211, '2026-10-04T00:00:00Z': 195, '2026-10-05T00:00:00Z': 192, '2026-10-06T00:00:00Z': 187, '2026-10-07T00:00:00Z': 200, '2026-10-08T00:00:00Z': 197, '2026-10-09T00:00:00Z': 212, '2026-10-10T00:00:00Z': 185, '2026-10-11T00:00:00Z': 193, '2026-10-12T00:00:00Z': 226, '2026-10-13T00:00:00Z': 231, '2026-10-14T00:00:00Z': 228, '2026-10-15T00:00:00Z': 218, '2026-10-16T00:00:00Z': 226, '2026-10-17T00:00:00Z': 199, '2026-10-18T00:00:00Z': 189, '2026-10-19T00:00:00Z': 154, '2026-10-20T00:00:00Z': 3, '2026-10-21T00:00:00Z': 0, '2026-10-22T00:00:00Z': 0, '2026-10-23T00:00:00Z': 0, '2026-10-24T00:00:00Z': 0, '2026-10-25T00:00:00Z': 0, '2026-10-26T00:00:00Z': 0}
```

**Rows 52,040; members 10,020, 9,932 of them whose window traded below a cent; reasons `member` 10,020 and `no_trade` 42,020, no `fee`; requests 52,050 — 43,640 replayed by the second run and 8,410 new; retries `{}`.** **The fail-fast's line** is the first run's — `census: 300 rows of 52040 in 48 s; 8375 s projected for all`, under `18,000` — and the resumed run's own, from replayed replies, `56 s projected`, as TZ §6 says a resumed run projects. **Time:** the first run from 06:53:28 to about 08:53:38 UTC, about `7,210` s; the second `1,409` s; in all 06:53:28 to 09:17:08 UTC, `8,620` s of wall clock.

### 2.4 DETERMINISM — `recensus`

```
[2026-12-19T09:24:50Z] wrote /root/tz75-work/recensus/census-polymarket.jsonl 18816088 bytes sha256 ee93d78040b16c45cbe7d1b422912471dc6cb07b539aab1cf0c7c4e273ad191a
[2026-12-19T09:24:51Z] frame-polymarket.jsonl b677aec58de867740925ae4eaf9b912df49741afe7bc651e2e24dea376739e3f and b677aec58de867740925ae4eaf9b912df49741afe7bc651e2e24dea376739e3f: equal
[2026-12-19T09:24:51Z] census-polymarket.jsonl ee93d78040b16c45cbe7d1b422912471dc6cb07b539aab1cf0c7c4e273ad191a and ee93d78040b16c45cbe7d1b422912471dc6cb07b539aab1cf0c7c4e273ad191a: equal
[2026-12-19T09:24:51Z] DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte
```

### 2.5 The score — every line

`I score`, first run (`logs/39-score-1.log`). The instant §3.1's push reached `origin`: the branch's ref read at `7de35b7` by `ls-remote` at **06:08:11 UTC** (`logs/31-branch.log`, commit time 06:08:09); `score`'s first run began at **09:24:57 UTC**.

```
[2026-12-19T09:24:57Z] read ledger: {"at": "2026-12-19T09:24:57Z", "at_ns": 1797672297472660221, "file_sha256": "a522a0bfcb4abe8858afde7ec6c160e919808d68a041722ba1c91c3a422634f1", "head": "7de35b7e9185addb07b1c6bc3c62d390beddc72f", "mode": "score"}
[2026-12-19T09:24:58Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 7de35b7e9185addb07b1c6bc3c62d390beddc72f on origin; this file a522a0bfcb4abe8858afde7ec6c160e919808d68a041722ba1c91c3a422634f1, committed
[2026-12-19T09:25:00Z] day 2026-09-02T00:00:00Z: 0 members in 0 series-days, weight 0.000000, mean money a share None - not a unit
[2026-12-19T09:25:00Z] day 2026-09-03T00:00:00Z: 2 members in 1 series-days, weight 0.181818, mean money a share 0.154714160800 - not a unit
[2026-12-19T09:25:00Z] day 2026-09-04T00:00:00Z: 241 members in 70 series-days, weight 21.860606, mean money a share 0.031108708229
[2026-12-19T09:25:00Z] day 2026-09-05T00:00:00Z: 229 members in 65 series-days, weight 20.721212, mean money a share 0.014578202377
[2026-12-19T09:25:00Z] day 2026-09-06T00:00:00Z: 231 members in 71 series-days, weight 20.803636, mean money a share -0.000744287813
[2026-12-19T09:25:00Z] day 2026-09-07T00:00:00Z: 234 members in 66 series-days, weight 20.770909, mean money a share 0.021696298506
[2026-12-19T09:25:00Z] day 2026-09-08T00:00:00Z: 253 members in 75 series-days, weight 22.801212, mean money a share 0.011480829046
[2026-12-19T09:25:00Z] day 2026-09-09T00:00:00Z: 245 members in 73 series-days, weight 22.149091, mean money a share 0.038404534469
[2026-12-19T09:25:00Z] day 2026-09-10T00:00:00Z: 255 members in 62 series-days, weight 23.157576, mean money a share 0.003002765906
[2026-12-19T09:25:00Z] day 2026-09-11T00:00:00Z: 241 members in 71 series-days, weight 21.812121, mean money a share 0.013538636236
[2026-12-19T09:25:00Z] day 2026-09-12T00:00:00Z: 220 members in 68 series-days, weight 19.951515, mean money a share -0.036408993701
[2026-12-19T09:25:00Z] day 2026-09-13T00:00:00Z: 239 members in 67 series-days, weight 21.654545, mean money a share 0.014860114224
[2026-12-19T09:25:00Z] day 2026-09-14T00:00:00Z: 213 members in 70 series-days, weight 19.315152, mean money a share 0.009030191830
[2026-12-19T09:25:00Z] day 2026-09-15T00:00:00Z: 233 members in 67 series-days, weight 21.133333, mean money a share 0.004254688514
[2026-12-19T09:25:00Z] day 2026-09-16T00:00:00Z: 215 members in 69 series-days, weight 19.496970, mean money a share 0.002016639791
[2026-12-19T09:25:00Z] day 2026-09-17T00:00:00Z: 227 members in 69 series-days, weight 20.542951, mean money a share 0.005488721975
[2026-12-19T09:25:00Z] day 2026-09-18T00:00:00Z: 211 members in 66 series-days, weight 19.084848, mean money a share -0.010009411148
[2026-12-19T09:25:00Z] day 2026-09-19T00:00:00Z: 216 members in 66 series-days, weight 19.587879, mean money a share -0.012312416048
[2026-12-19T09:25:00Z] day 2026-09-20T00:00:00Z: 223 members in 64 series-days, weight 20.272727, mean money a share 0.019105794327
[2026-12-19T09:25:00Z] day 2026-09-21T00:00:00Z: 247 members in 71 series-days, weight 23.479654, mean money a share 0.024160946087
[2026-12-19T09:25:00Z] day 2026-09-22T00:00:00Z: 229 members in 68 series-days, weight 20.672727, mean money a share -0.004485140082
[2026-12-19T09:25:00Z] day 2026-09-23T00:00:00Z: 215 members in 62 series-days, weight 19.496970, mean money a share -0.036399000009
[2026-12-19T09:25:00Z] day 2026-09-24T00:00:00Z: 218 members in 67 series-days, weight 19.721212, mean money a share 0.011904124036
[2026-12-19T09:25:00Z] day 2026-09-25T00:00:00Z: 222 members in 63 series-days, weight 20.133333, mean money a share 0.019181828363
[2026-12-19T09:25:00Z] day 2026-09-26T00:00:00Z: 229 members in 62 series-days, weight 20.869697, mean money a share -0.020365556660
[2026-12-19T09:25:00Z] day 2026-09-27T00:00:00Z: 192 members in 63 series-days, weight 17.430303, mean money a share 0.036938515854
[2026-12-19T09:25:00Z] day 2026-09-28T00:00:00Z: 212 members in 64 series-days, weight 19.227273, mean money a share 0.020938345187
[2026-12-19T09:25:00Z] day 2026-09-29T00:00:00Z: 222 members in 67 series-days, weight 20.242424, mean money a share 0.015395448025
[2026-12-19T09:25:00Z] day 2026-09-30T00:00:00Z: 215 members in 66 series-days, weight 19.648485, mean money a share 0.002618016100
[2026-12-19T09:25:00Z] day 2026-10-01T00:00:00Z: 239 members in 73 series-days, weight 21.708406, mean money a share 0.012325763264
[2026-12-19T09:25:00Z] day 2026-10-02T00:00:00Z: 206 members in 63 series-days, weight 18.783550, mean money a share 0.004088599010
[2026-12-19T09:25:00Z] day 2026-10-03T00:00:00Z: 211 members in 64 series-days, weight 19.311688, mean money a share 0.013385918097
[2026-12-19T09:25:00Z] day 2026-10-04T00:00:00Z: 195 members in 62 series-days, weight 17.839827, mean money a share -0.048908335706
[2026-12-19T09:25:00Z] day 2026-10-05T00:00:00Z: 192 members in 61 series-days, weight 17.854257, mean money a share -0.052939754576
[2026-12-19T09:25:00Z] day 2026-10-06T00:00:00Z: 187 members in 61 series-days, weight 17.036797, mean money a share -0.002159774568
[2026-12-19T09:25:00Z] day 2026-10-07T00:00:00Z: 200 members in 63 series-days, weight 18.091948, mean money a share -0.034281561503
[2026-12-19T09:25:00Z] day 2026-10-08T00:00:00Z: 197 members in 62 series-days, weight 17.819535, mean money a share -0.040307342697
[2026-12-19T09:25:00Z] day 2026-10-09T00:00:00Z: 212 members in 69 series-days, weight 19.182857, mean money a share 0.028903762890
[2026-12-19T09:25:00Z] day 2026-10-10T00:00:00Z: 185 members in 61 series-days, weight 16.728312, mean money a share -0.020994345501
[2026-12-19T09:25:00Z] day 2026-10-11T00:00:00Z: 193 members in 64 series-days, weight 17.436104, mean money a share 0.042096138516
[2026-12-19T09:25:00Z] day 2026-10-12T00:00:00Z: 226 members in 65 series-days, weight 20.586580, mean money a share -0.018832640464
[2026-12-19T09:25:00Z] day 2026-10-13T00:00:00Z: 231 members in 71 series-days, weight 21.036797, mean money a share -0.011017625496
[2026-12-19T09:25:00Z] day 2026-10-14T00:00:00Z: 228 members in 67 series-days, weight 20.707792, mean money a share 0.040876656663
[2026-12-19T09:25:00Z] day 2026-10-15T00:00:00Z: 218 members in 63 series-days, weight 19.930736, mean money a share 0.040839340020
[2026-12-19T09:25:00Z] day 2026-10-16T00:00:00Z: 226 members in 63 series-days, weight 20.607100, mean money a share 0.003314306528
[2026-12-19T09:25:00Z] day 2026-10-17T00:00:00Z: 199 members in 61 series-days, weight 18.012987, mean money a share 0.009247481048
[2026-12-19T09:25:00Z] day 2026-10-18T00:00:00Z: 189 members in 58 series-days, weight 17.123377, mean money a share 0.007250690273
[2026-12-19T09:25:00Z] day 2026-10-19T00:00:00Z: 154 members in 55 series-days, weight 14.522367, mean money a share 0.026056691473
[2026-12-19T09:25:00Z] day 2026-10-20T00:00:00Z: 3 members in 1 series-days, weight 0.272727, mean money a share -0.211000000000 - not a unit
[2026-12-19T09:25:00Z] day 2026-10-21T00:00:00Z: 0 members in 0 series-days, weight 0.000000, mean money a share None - not a unit
[2026-12-19T09:25:00Z] day 2026-10-22T00:00:00Z: 0 members in 0 series-days, weight 0.000000, mean money a share None - not a unit
[2026-12-19T09:25:00Z] day 2026-10-23T00:00:00Z: 0 members in 0 series-days, weight 0.000000, mean money a share None - not a unit
[2026-12-19T09:25:00Z] day 2026-10-24T00:00:00Z: 0 members in 0 series-days, weight 0.000000, mean money a share None - not a unit
[2026-12-19T09:25:00Z] day 2026-10-25T00:00:00Z: 0 members in 0 series-days, weight 0.000000, mean money a share None - not a unit
[2026-12-19T09:25:00Z] day 2026-10-26T00:00:00Z: 0 members in 0 series-days, weight 0.000000, mean money a share None - not a unit
[2026-12-19T09:25:00Z] over 46 units of 55 days: mean of the unit means 0.004302663280 a share, variance 0.000574091947; t against 0 1.217939, against 0.01 -1.612724; critical t 2.9520791273444186200 at 1/400, 45 degrees of freedom; units above 0: 31
[2026-12-19T09:25:00Z] wrote /root/tz75-work/run/score.json 11799 bytes sha256 db0fc8151cd97eb40ffba96ed7874a1b472291814d462db02c780c603f28fe94
[2026-12-19T09:25:00Z] PM1, one look, a bid one tick above the best bid for the favourite on Polymarket's weather markets by days: UNDECIDABLE
[2026-12-19T09:25:00Z] malloc tuned: True
[2026-12-19T09:25:00Z] peak memory of this run: 79831040 bytes
[2026-12-19T09:25:00Z] opens, requests and processes refused: 0
exit=0
```

#### The barred line

```
[2026-12-19T09:25:00Z] barred: {"members": 10020, "members_below_a_cent": 9932, "members_mean_12": "0.004594633837", "variants": {"no_tick": {"mean_12": "0.005415842565", "t": "1.532951", "units": 46, "units_positive": 32}, "q20": {"mean_12": "-0.001052743093", "t": "-0.267763", "units": 46, "units_positive": 24}, "q5": {"mean_12": "0.003356815693", "t": "0.924741", "units": 46, "units_positive": 30}, "q50": {"mean_12": "-0.000185530710", "t": "-0.043326", "units": 46, "units_positive": 25}}}
```

Read: with no tick the units' mean is `0.005416` a share, t `1.532951`, 32 units above 0; behind `5`, `20` and `50` shares `0.003357`, `-0.001053` and `-0.000186`, t `0.924741`, `-0.267763` and `-0.043326`; the members' unweighted mean `0.004595`; 9,932 of 10,020 members below a cent. Recorded; it decides nothing.

The second run (`logs/39-score-2.log`), the same lines and:

```
[2026-12-19T09:25:02Z] unchanged /root/tz75-work/run/score.json 11799 bytes sha256 db0fc8151cd97eb40ffba96ed7874a1b472291814d462db02c780c603f28fe94
[2026-12-19T09:25:02Z] PM1, one look, a bid one tick above the best bid for the favourite on Polymarket's weather markets by days: UNDECIDABLE
```

### 2.6 The Release's assets

```
[2026-12-19T09:25:10Z] asset tz75-frame-polymarket.jsonl.gz                     7263381 bytes sha256 a3561967cd0c2f90095f355ce69ecd187a182f03dfd66c4ffac218251676dba2
[2026-12-19T09:25:11Z] asset tz75-census-polymarket.jsonl.gz                    4108168 bytes sha256 d9f3d28ad3f0a2fe0373641806695feae06f95a6376402147449bf504e593956
[2026-12-19T09:25:13Z] asset tz75-raw-frame-polymarket.jsonl.gz              1059248409 bytes sha256 1735287e8a429c19fac816f0ff79b4c1c21be5cb5b8d6adea95b89598b40a630
[2026-12-19T09:25:14Z] asset tz75-raw-census-polymarket.jsonl.gz              395125505 bytes sha256 4def48d1875139ccb44f92cde4c40b06f0619ecce307d3761440d08e6d7c9238
[2026-12-19T09:25:14Z] asset tz75-rehearsal-raw-frame-polymarket.jsonl.gz      24144972 bytes sha256 eeb732a199414d6e2b77fd3094e463d1c3b04c5460854e5ce42b2e43299a4666
[2026-12-19T09:25:14Z] asset tz75-rehearsal-raw-census-polymarket.jsonl.gz      5419091 bytes sha256 f58d5b8812a84dfede0de8da6bdd0f65d060c8025d1eda4b0ed899c99821711d
[2026-12-19T09:25:14Z] asset tz75-rehearsal-instrument.json                         876 bytes sha256 a95a85a8353778cb1146a402edc9ad056a197ff05f8b658cecba48e433c90dc7
[2026-12-19T09:25:14Z] asset tz75-rehearsal-reference.json                          876 bytes sha256 a95a85a8353778cb1146a402edc9ad056a197ff05f8b658cecba48e433c90dc7
[2026-12-19T09:25:14Z] asset tz75-score.json                                      11799 bytes sha256 db0fc8151cd97eb40ffba96ed7874a1b472291814d462db02c780c603f28fe94
[2026-12-19T09:25:14Z] PACK: 9 assets, 1495323077 bytes, at commit 7de35b7e9185addb07b1c6bc3c62d390beddc72f; set sha256 2b3335e1eb00e19c4aff7fcbd966434cf6ec172297aeb4169dd52e0eb9a7abea
```

### 2.7 Peaks, by mode

| mode | log | peak memory, bytes |
|---|---|---|
| `fingerprint` | `logs/02-fingerprint.log` | 36,179,968 |
| `number` | `logs/05-number.log` | 34,086,912 |
| `selftest` | `logs/32-selftest.log` | 43,913,216 |
| `still` | `logs/33-still.log` | 34,217,984 |
| `scratch` | `logs/33-scratch.log` | 34,217,984 |
| `reclaim (B-RECLAIM-SCRATCH)` | `logs/33-reclaim-scratch.log` | 34,217,984 |
| `probe` | `logs/34-probe.log` | 35,790,848 |
| `rehearse` | `logs/35-rehearse.log` | 43,798,528 |
| `agree` | `logs/35-agree.log` | 34,217,984 |
| `frame` | `logs/36-frame.log` | 40,792,064 |
| `census` | `logs/37-census.log` | 46,600,192 |
| `recensus` | `logs/38-recensus.log` | 44,384,256 |
| `score-1` | `logs/39-score-1.log` | 79,831,040 |
| `score-2` | `logs/39-score-2.log` | 80,093,184 |
| `pack-1` | `logs/310-pack-1.log` | 35,135,488 |
| `pack-2` | `logs/310-pack-2.log` | 35,201,024 |
| `verify` | `logs/312-verify.log` | 36,446,208 |
| `still` | `logs/313-still.log` | 34,086,912 |

`score` peaked at `79,831,040` and `80,093,184` bytes, above TZ-56a's `PEAK_BOUND` `65,679,360` (§6 item 2). The census's first run, stopped, printed no peak. The reference prints none (§6 item 3).

## 3. Publication

- **Branch** `tz-75-pm1-weather`, one commit `7de35b7e9185addb07b1c6bc3c62d390beddc72f` above `main` `d7cc705`, adding `research/tz75-pm1-weather.py` (SHA-256 `a522a0bf…634f1`), pushed at 06:08:11 UTC (`logs/31-branch.log`). **Pull request #73**, `gh pr create --base main --head tz-75-pm1-weather --fill`, `exit=0` (`logs/31-pr.log`): https://github.com/seahomebatumi-ai/btc-5m-twap/pull/73 — open, not merged.
- **Release** `tz-75-pm1-inputs`, B-UPLOAD run by the session, not refused: `exit=0`, `Sat Dec 19 09:26:31 AM UTC 2026` (`logs/311-upload.log`). Lightweight tag at `7de35b7`, the pack's commit; 9 assets, `1,495,323,077` bytes; notes `release-notes.md`; created with `--latest=false`.

```
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-75-pm1-inputs
exit=0
Sat Dec 19 09:26:31 AM UTC 2026
```

- **Local and downloaded SHA-256, equal for all nine** — `pack`'s local hashes (§2.6) against `verify`'s anonymous downloads (`logs/312-verify.log`, 09:28:39 to 09:30:08 UTC, more than 120 s after the upload):

```
[2026-12-19T09:28:39Z] V tz75-frame-polymarket.jsonl.gz               api True digest sha256:a3561967cd0c2f90095f355ce69ecd187a182f03dfd66c4ffac218251676dba2 download True 7263381 bytes
[2026-12-19T09:28:40Z] V tz75-census-polymarket.jsonl.gz              api True digest sha256:d9f3d28ad3f0a2fe0373641806695feae06f95a6376402147449bf504e593956 download True 4108168 bytes
[2026-12-19T09:29:48Z] V tz75-raw-frame-polymarket.jsonl.gz           api True digest sha256:1735287e8a429c19fac816f0ff79b4c1c21be5cb5b8d6adea95b89598b40a630 download True 1059248409 bytes
[2026-12-19T09:30:03Z] V tz75-raw-census-polymarket.jsonl.gz          api True digest sha256:4def48d1875139ccb44f92cde4c40b06f0619ecce307d3761440d08e6d7c9238 download True 395125505 bytes
[2026-12-19T09:30:05Z] V tz75-rehearsal-raw-frame-polymarket.jsonl.gz api True digest sha256:eeb732a199414d6e2b77fd3094e463d1c3b04c5460854e5ce42b2e43299a4666 download True 24144972 bytes
[2026-12-19T09:30:06Z] V tz75-rehearsal-raw-census-polymarket.jsonl.gz api True digest sha256:f58d5b8812a84dfede0de8da6bdd0f65d060c8025d1eda4b0ed899c99821711d download True 5419091 bytes
[2026-12-19T09:30:06Z] V tz75-rehearsal-instrument.json               api True digest sha256:a95a85a8353778cb1146a402edc9ad056a197ff05f8b658cecba48e433c90dc7 download True 876 bytes
[2026-12-19T09:30:07Z] V tz75-rehearsal-reference.json                api True digest sha256:a95a85a8353778cb1146a402edc9ad056a197ff05f8b658cecba48e433c90dc7 download True 876 bytes
[2026-12-19T09:30:07Z] V tz75-score.json                              api True digest sha256:db0fc8151cd97eb40ffba96ed7874a1b472291814d462db02c780c603f28fe94 download True 11799 bytes
[2026-12-19T09:30:08Z] tag tz-75-pm1-inputs on origin: [['7de35b7e9185addb07b1c6bc3c62d390beddc72f', 'refs/tags/tz-75-pm1-inputs']]; the pack's commit 7de35b7e9185addb07b1c6bc3c62d390beddc72f; the Release's target 7de35b7e9185addb07b1c6bc3c62d390beddc72f; assets beyond the set []
[2026-12-19T09:30:08Z] G-UPLOAD PASS: 9 of 9 assets by name, size, state and digest; G-DOWNLOAD PASS: 9 of 9 downloads, 1495323077 bytes; G-TAG PASS: tz-75-pm1-inputs at 7de35b7e9185addb07b1c6bc3c62d390beddc72f
```

- **Separation self-check** (contract §4.2), after `git fetch origin` (`logs/42-separation.log`):

```
$ git rev-list origin/main | grep -c 7de35b7e9185addb07b1c6bc3c62d390beddc72f
0
$ git diff --name-only origin/main origin/tz-75-pm1-weather
research/tz75-pm1-weather.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(grep exit=1)
origin/main d7cc705a02f7ba99881c704dbd6582acb2d8791f
```

The first line prints `0`; the branch differs from `main` by the implementation file alone; `main` holds no `.parquet` or `.zip`. The report is the one path pushed to `main`.

## 4. Gate

**Quoted from TZ §4.6:** *EARN — the t of the units' means against 0 at or above the critical t of the units' count; NO EARN — not EARN, and the t of the units' means against `1` cent a share at or below the critical t's negative; UNDECIDABLE — neither; BLOCKED — fewer than `30` units.* Critical t at `1/400`, one-sided, `N − 1` degrees of freedom, from §4.6's table.

| quantity | value |
|---|---|
| units (days with at least 10 members) | **46** of 55 |
| mean of the units' means, a share | **0.0043** (`0.004302663280`) |
| variance of the units' means | `0.000574091947` |
| t against 0 | **1.217939** |
| t against `δ = 0.01` | **-1.612724** |
| critical t, 45 df, `1/400` | `2.9520791273444186200` (§4.6: 46 units) |
| units above 0 | 31 of 46 |
| EARN? `1.218 ≥ 2.952` | no |
| NO EARN? `-1.613 ≤ -2.952` | no |
| **reading** | **UNDECIDABLE** |

The deciding numbers to three decimals: t against 0 **1.218** against **2.952** — not EARN; t against 1 cent **-1.613** against **-2.952** — not NO EARN. **UNDECIDABLE.** Nothing was tuned and the gate was read once (`read-ledger.jsonl` holds two `score` lines, the run and its determinism check, both after the label gate).

**The decision it takes, TZ §1:** *NO EARN or UNDECIDABLE — no robot on this edge; a better rule is gated on days no one has read, from the markets ending 2026-12-17 (map §5). KM1 runs on whatever this reads.* The robot's TZ that an EARN would have opened is not opened.

## 5. Validation

Every row is an assert of the mode named, which exits non-zero on failure, except V13 and V15's peaks — recorded, not asserted, as the TZ marks them. Counts are the run's.

### V1 — `I0 fingerprint` — asserted, PASS

```
[2026-12-19T06:07:30Z] FINGERPRINT PASS: revision 2026-12-19-d; anchors 6 of 6, 4 re-derived; rows 98: frozen 95 of 95 equal, tracked 2, reported 1
[2026-12-19T06:07:30Z] opens, requests and processes refused: 0
```

### V2 — `I0 number` — asserted, PASS

```
[2026-12-19T06:07:50Z] NUMBER PASS - 2 of 2
[2026-12-19T06:07:50Z] opens, requests and processes refused: 0
```

### V3 — `I selftest` — asserted, PASS (67 of 67, 46 of 46, 52 of 52)

```
[2026-12-19T06:08:20Z] SELFTEST PASS: 67 of 67 checks
[2026-12-19T06:08:20Z] SELFTEST PASS: 46 of 46 checks
[2026-12-19T06:08:20Z] SELFTEST PASS: 52 of 52 checks
[2026-12-19T06:08:20Z] opens, requests and processes refused: 0
```

### V4 — `I probe` — asserted, PASS (2 of 2)

```
[2026-12-19T06:08:38Z] headers of every venue request: {"Accept": "application/json", "Accept-Encoding": "gzip", "User-Agent": "btc-5m-twap-tz75"}
[2026-12-19T06:08:38Z] gamma keyset   GET https://gamma-api.polymarket.com/markets/keyset?limit=100&closed=true&end_date_min=2026-11-27T23%3A00%3A00Z&end_date_max=2026-11-29T01%3A00%3A00Z -> 200, 633948 bytes, sha256 b265e21ffd4b8419ca99f9d8bc186d6382d2a2d9bc5d5e5f1e616c5b1d54937f, keys ['markets', 'next_cursor']
[2026-12-19T06:08:38Z] data trades    GET https://data-api.polymarket.com/v2/trades?condition=0xbdc863ac40456c9cddb58e02610d985bfd08401b0d9a622ede786ed7a085e5bf&taker_only=true&limit=5 -> 200, 4124 bytes, sha256 da2eb14deb7d6afd8fb9f38f75c07b96aa1042baf03bc14da0fd1050e594a818, keys ['data', 'pagination']
[2026-12-19T06:08:38Z] retries {}
[2026-12-19T06:08:38Z] G-PROBE PASS: 2 of 2 endpoints served and parsed
[2026-12-19T06:08:38Z] opens, requests and processes refused: 0
```

### V5 — `I rehearse`, `R`, `I agree` — asserted, PASS (11 of 11; 4 kept files)

```
[2026-12-19T06:11:54Z] kept raw-census-polymarket.jsonl.gz sha256 f58d5b8812a84dfede0de8da6bdd0f65d060c8025d1eda4b0ed899c99821711d
[2026-12-19T06:11:54Z] kept raw-census-polymarket.jsonl.gz.idx sha256 2909ae5be8844c589a823b41424576048fd31dc7886f4ed3904b4e7daac3e024
[2026-12-19T06:11:54Z] kept raw-frame-polymarket.jsonl.gz sha256 eeb732a199414d6e2b77fd3094e463d1c3b04c5460854e5ce42b2e43299a4666
[2026-12-19T06:11:54Z] kept raw-frame-polymarket.jsonl.gz.idx sha256 13085254fb4ef727dd4d29271eadec3b41abe489da995654ce7b8168ab45d7c1
[2026-12-19T06:11:54Z] G-REHEARSAL rows            883, the reference's 883: equal
[2026-12-19T06:11:54Z] G-REHEARSAL keys            80, the reference's 80: equal
[2026-12-19T06:11:54Z] G-REHEARSAL reasons         {'domain': 46046, 'late': 262, 'outside': 4494, 'result': 75, 'weather': 49}, the reference's {'domain': 46046, 'late': 262, 'outside': 4494, 'result': 75, 'weather': 49}: equal
[2026-12-19T06:11:54Z] G-REHEARSAL pages           519, the reference's 519: equal
[2026-12-19T06:11:54Z] G-REHEARSAL requests        883, the reference's 883: equal
[2026-12-19T06:11:54Z] G-REHEARSAL census_reasons  {'None': 188, 'no_trade': 695}, the reference's {'None': 188, 'no_trade': 695}: equal
[2026-12-19T06:11:54Z] G-REHEARSAL members         188, the reference's 188: equal
[2026-12-19T06:11:54Z] G-REHEARSAL sub_cent        187, the reference's 187: equal
[2026-12-19T06:11:54Z] G-REHEARSAL digest          225ea667c930ad1830670fbf4e5699fd7d99dfeebda7244887c517a9867af96a, the reference's 225ea667c930ad1830670fbf4e5699fd7d99dfeebda7244887c517a9867af96a: equal
[2026-12-19T06:11:54Z] G-REHEARSAL weight          188/11, the reference's 188/11: equal
[2026-12-19T06:11:54Z] G-REHEARSAL day_mean        -38322424677/1880000000000, the reference's -38322424677/1880000000000: equal
[2026-12-19T06:11:54Z] G-REHEARSAL PASS: 11 of 11 figures equal to the reference's on the same kept replies
[2026-12-19T06:11:54Z] opens, requests and processes refused: 0
```

### V6 — `I frame` — asserted, PASS (52,040 rows ≤ 82,500; 49 of 55 days ≥ 10 rows)

```
[2026-12-19T06:11:58Z] now 2026-12-19T06:11:58Z, after 2026-10-28T12:00:00Z
[2026-12-19T06:53:21Z] G-FRAME PASS: 52040 rows, at most 82500; 49 of the 55 days with at least 10 rows
[2026-12-19T06:53:21Z] opens, requests and processes refused: 0
```

### V7 — `I census` — asserted, PASS (46 of 55 days ≥ 10 members; fail-fast not tripped)

```
[2026-12-19T06:54:17Z] census: 300 rows of 52040 in 48 s; 8375 s projected for all
[2026-12-19T08:53:40Z] census: 300 rows of 52040 in 0 s; 56 s projected for all
[2026-12-19T09:17:08Z] G-CENSUS PASS: 52040 rows read; 46 of the 55 days with at least 10 members
[2026-12-19T09:17:08Z] opens, requests and processes refused: 0
```

### V8 — `I recensus` — asserted, PASS (2 of 2)

```
[2026-12-19T09:24:51Z] frame-polymarket.jsonl b677aec58de867740925ae4eaf9b912df49741afe7bc651e2e24dea376739e3f and b677aec58de867740925ae4eaf9b912df49741afe7bc651e2e24dea376739e3f: equal
[2026-12-19T09:24:51Z] census-polymarket.jsonl ee93d78040b16c45cbe7d1b422912471dc6cb07b539aab1cf0c7c4e273ad191a and ee93d78040b16c45cbe7d1b422912471dc6cb07b539aab1cf0c7c4e273ad191a: equal
[2026-12-19T09:24:51Z] DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte
[2026-12-19T09:24:51Z] opens, requests and processes refused: 0
```

### V9 — `I score` twice — asserted, PASS (55 day lines; `score.json` unchanged)

```
[2026-12-19T09:24:58Z] label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 7de35b7e9185addb07b1c6bc3c62d390beddc72f on origin; this file a522a0bfcb4abe8858afde7ec6c160e919808d68a041722ba1c91c3a422634f1, committed
[2026-12-19T09:25:00Z] over 46 units of 55 days: mean of the unit means 0.004302663280 a share, variance 0.000574091947; t against 0 1.217939, against 0.01 -1.612724; critical t 2.9520791273444186200 at 1/400, 45 degrees of freedom; units above 0: 31
[2026-12-19T09:25:00Z] PM1, one look, a bid one tick above the best bid for the favourite on Polymarket's weather markets by days: UNDECIDABLE
[2026-12-19T09:25:02Z] unchanged /root/tz75-work/run/score.json 11799 bytes sha256 db0fc8151cd97eb40ffba96ed7874a1b472291814d462db02c780c603f28fe94
[2026-12-19T09:25:02Z] opens, requests and processes refused: 0
```

### V10 — `I pack` twice — asserted, PASS (9 assets; second run unchanged)

```
[2026-12-19T09:25:16Z] unchanged /root/tz75-work/release/tz75-frame-polymarket.jsonl.gz 7263381 bytes sha256 a3561967cd0c2f90095f355ce69ecd187a182f03dfd66c4ffac218251676dba2
[2026-12-19T09:25:16Z] unchanged /root/tz75-work/release/tz75-census-polymarket.jsonl.gz 4108168 bytes sha256 d9f3d28ad3f0a2fe0373641806695feae06f95a6376402147449bf504e593956
[2026-12-19T09:25:20Z] unchanged /root/tz75-work/release-set.json 1610 bytes sha256 2b3335e1eb00e19c4aff7fcbd966434cf6ec172297aeb4169dd52e0eb9a7abea
[2026-12-19T09:25:20Z] unchanged /root/tz75-work/release-notes.md 575 bytes sha256 c1cf396af7ee0b8d7f1b353a85d8a1178fd80db3bdcf7cd7c436e4c2fa09de69
[2026-12-19T09:25:20Z] PACK: 9 assets, 1495323077 bytes, at commit 7de35b7e9185addb07b1c6bc3c62d390beddc72f; set sha256 2b3335e1eb00e19c4aff7fcbd966434cf6ec172297aeb4169dd52e0eb9a7abea
[2026-12-19T09:25:20Z] opens, requests and processes refused: 0
```

### V11 — B-UPLOAD — `exit=0` and its date

```
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-75-pm1-inputs
exit=0
Sat Dec 19 09:26:31 AM UTC 2026
```

### V12 — `I verify` — asserted, PASS (9 of 9 by the API, 9 of 9 by download, the tag)

```
[2026-12-19T09:30:08Z] G-UPLOAD PASS: 9 of 9 assets by name, size, state and digest; G-DOWNLOAD PASS: 9 of 9 downloads, 1495323077 bytes; G-TAG PASS: tz-75-pm1-inputs at 7de35b7e9185addb07b1c6bc3c62d390beddc72f
[2026-12-19T09:30:08Z] opens, requests and processes refused: 0
```

### V13 — `I still` — G-STILL PASS, recorded, not asserted

```
[2026-12-19T09:30:20Z] btc-recorder.service {'MainPID': '0', 'NRestarts': '0', 'ActiveState': 'inactive'} disabled
[2026-12-19T09:30:20Z] btc-rewardbook.service {'MainPID': '0', 'NRestarts': '0', 'ActiveState': 'inactive'} disabled
[2026-12-19T09:30:20Z] btc-rewardbook-archive.timer {'MainPID': None, 'NRestarts': None, 'ActiveState': 'inactive'} disabled
[2026-12-19T09:30:20Z] adv3-bot.service {'MainPID': '2495523', 'NRestarts': '0', 'ActiveState': 'active'} enabled
[2026-12-19T09:30:20Z] liq-guard.service {'MainPID': '2495552', 'NRestarts': '0', 'ActiveState': 'active'} enabled
[2026-12-19T09:30:20Z] G-STILL PASS: unchanged since 2026-12-19T06:08:23Z
```

### V14 — `I reclaim`, B-RECLAIM-OWN — asserted, PASS; quoted whole in §7

```
[2026-12-19T09:33:22Z] RECLAIM PASS: 67 files considered, 32 named by a report, 31 kept by name, 47 copied, 0 already held, 16 left to the Release tz-75-pm1-inputs that holds them; forensic store 3723 -> 3770 files
tz75-work exit=1
```

### V15 — every mode's last lines — `malloc tuned: True` and `0` refusals in every mode; peaks recorded, not asserted (§2.7)

Counted over the logs by the script that wrote this report: `malloc tuned: True` in 19 log files; `opens, requests and processes refused: 0` printed 19 times; a non-zero refusal count printed 0 times.

## 6. What could not be implemented as written

1. **The census ran in two processes.** The session's background commands are stopped after 7,200 s; the census's first run, projected at `8,375` s, was stopped at about 08:53:38 UTC with 43,629 of 52,040 rows written to its temporary file and no closing line. As TZ §3.7 provides for an early end, `I census` was run again, appending to the same log: it replayed 43,640 kept replies, each asserted to answer its request, and requested 8,410 new. The census file it wrote was rebuilt byte for byte by `recensus`. The first run printed the fail-fast's line; the second printed its own from replayed replies (`56 s projected`), which TZ §6 anticipates. The first run printed no peak or refusal line. A line marking the stop was appended to `logs/37-census.log` by the Executor between the runs.
2. **`score` peaked above TZ-56a's `PEAK_BOUND`:** `79,831,040` and `80,093,184` bytes, against `65,679,360`; TZ §0.4 records the Architect's `score` at `37,326,848` at two days' size. Peaks are recorded, not asserted (V15). `MemAvailable` never fell below the floor at any mode's start, and both runs wrote the same bytes.
3. **The reference's peak was not measured.** TZ §0.4 says `R`'s peak is "read by its parent as its child's peak"; `R` was run from the shell exactly as §3 writes it, and it prints no peak of its own.
4. **The frame was larger than §0.4 and §6 modelled:** 23,193 listing pages (modelled about 15,700) and kept listings of `1,059,248,409` bytes (modelled about `730,000,000`); the Release `1,495,323,077` bytes (§6: about `1,300,000,000`). No floor was approached. The lowest free space a mode printed at its start was `6,954,143,744` bytes, the resumed census's, above `DISK_GATE` `6,361,691,000`. §3.13's `df` read `6,840,471,552` after `pack`, above `DISK_FLOOR` `4,361,691,000`. `disk_check` never stopped a mode.
5. **The map's line 3 reads `Revision 2026-12-19-c`**, while its §0 revision string — the one the contract's gate and `fingerprint` compare — reads `2026-12-19-d`. The gate passed on §0. Reported, not acted on.
6. **Thin days at both ends of the set.** 2026-09-02 holds 0 rows and 2026-09-03 69. From 2026-10-20 the rows fall away: 47, 10, 5, 0, 0, 0 and 1 on 2026-10-20 to 2026-10-26, against 843 on 2026-10-19 and about 1,160 a day before it. So 49 days hold at least 10 rows, and 46 are units (2026-09-02, 2026-09-03 and 2026-10-20 to 2026-10-26 hold 0, 2 and at most 3 members). The frame's reasons are not printed by day, so no log line attributes them; this report does not attribute them.
7. **Blocks run by the session, none refused:** B-RECLAIM-SCRATCH, B-UPLOAD and B-RECLAIM-OWN, as §3 allows ("the Executor's attempt first"). Contract §5.1 expects the Boss to upload a Release; TZ §3.11 has the Executor try first, and the TZ wins for this task.
8. **The commit's author** is git's default on the host, `root <root@vultr.guest>`. No identity was configured, because the TZ names none.
9. **B-RECLAIM-OWN's output reached the scratchpad by hand.** It went to the session's command output instead of being redirected into the scratchpad as TZ §9 step 3 writes. The Executor then wrote those lines verbatim to the scratchpad and quotes them whole in §7.
10. **Section 7**, the reclaim, follows the contract's seven required sections. It is a section of its own because TZ §9 asks for `reclaim`'s and B-RECLAIM-OWN's outputs quoted whole.

## 7. Reclaim (TZ §9)

**Step 1** — the report's draft, in the primary checkout, uncommitted, before `reclaim`. **Step 2** — `I reclaim /root/tz75-work` (`logs/9-reclaim.log`), quoted whole and unfiltered. The forensic store's copy of this log, `tz75-work--logs--9-reclaim.log`, was taken by `reclaim` while it was still writing the log, so the copy ends before the lines below its own copy line; the whole log is quoted here from the work tree before step 3 removed it:

```
[2026-12-19T09:33:14Z] reclaim: 5451 report tokens; forensic store holds 3723 files; the Release tz-75-pm1-inputs proved 8 assets
[2026-12-19T09:33:14Z] reclaim: /root/tz75-work/wt skipped: no file but its HEAD's, and HEAD 7de35b7e9185addb07b1c6bc3c62d390beddc72f is its upstream's
[2026-12-19T09:33:14Z] R copied b0f689844d718c3567851d4267ab80e28b94de649a3d647e31e49bd433db6106 /root/btc-forensics/tz75-work--read-ledger.jsonl
[2026-12-19T09:33:14Z] R copied c1cf396af7ee0b8d7f1b353a85d8a1178fd80db3bdcf7cd7c436e4c2fa09de69 /root/btc-forensics/tz75-work--release-notes.md
[2026-12-19T09:33:14Z] R copied 2b3335e1eb00e19c4aff7fcbd966434cf6ec172297aeb4169dd52e0eb9a7abea /root/btc-forensics/tz75-work--release-set.json
[2026-12-19T09:33:14Z] R copied b50b2e66a4870610b93ef3862f7dc999c3a91af66fb8ffd2c6350a0bdc812a38 /root/btc-forensics/tz75-work--state.json
[2026-12-19T09:33:14Z] R copied 3406d4deec3cd192ac0fbe4f34a6a20f2af4e8016d8f322b5aa6ccb21ddfe967 /root/btc-forensics/tz75-work--verify.json
[2026-12-19T09:33:14Z] R copied 6aae49cea38febd8e57027e3a75b95ea669fe61a84a656883aaaef7605a38b72 /root/btc-forensics/tz75-work--logs--00-worktree.log
[2026-12-19T09:33:14Z] R copied d1d661764d61da732f697f14e1043acd67df87fa8766a88f0c5ee13b659a7659 /root/btc-forensics/tz75-work--logs--01-stage.log
[2026-12-19T09:33:14Z] R copied 8404f4252de96344f6cad24e59947ca16dc08eaf6868f1bc20409e14c35aaa85 /root/btc-forensics/tz75-work--logs--02-fingerprint.log
[2026-12-19T09:33:14Z] R copied 49ac81b56f371c6484aebe3a35712b066072d3d0655b073e6b19f273bacb80d8 /root/btc-forensics/tz75-work--logs--03-host-gate.log
[2026-12-19T09:33:14Z] R copied 05a8a31fa11f3df430783ec9710a4a691b6707add89cd71a0d847428d292d7cd /root/btc-forensics/tz75-work--logs--05-number.log
[2026-12-19T09:33:14Z] R copied 301e5baee34e7b95b533876b81367c749ece17c0013ab691cc7edf6f8a393533 /root/btc-forensics/tz75-work--logs--05-refs-summary.log
[2026-12-19T09:33:14Z] R copied 34259e553a127f41b71b953f5789b882f305c84d531aca237998d4fdc9b7c757 /root/btc-forensics/tz75-work--logs--05-refs.log
[2026-12-19T09:33:14Z] R copied fbb2a6f5f9d3b53add58a4d83d56b56a6d39aa0d35d876d9388c7e64dc8261a8 /root/btc-forensics/tz75-work--logs--31-branch.log
[2026-12-19T09:33:14Z] R copied bdece0315b94bad50cf0645b67498be750347b90612c6b600862a3097168ee1a /root/btc-forensics/tz75-work--logs--31-pr.log
[2026-12-19T09:33:14Z] R copied a6f2d19b3c90b035709d02455edb75262bc521b972fb1d82164017ea7250165e /root/btc-forensics/tz75-work--logs--310-pack-1.log
[2026-12-19T09:33:14Z] R copied 2c3214646b8d019af84f308e6384e9ef1da3565e972b7c58b5f8730e73e53286 /root/btc-forensics/tz75-work--logs--310-pack-2.log
[2026-12-19T09:33:14Z] R copied 8641c3b4d024e70c8187ab590113aa435cf2ad241fdf6014aaa2c416d5743c93 /root/btc-forensics/tz75-work--logs--311-upload.log
[2026-12-19T09:33:14Z] R copied 7acf723b12a8cc54ad6673cc9077e743a11053ee727bfde1e382605c24346d9d /root/btc-forensics/tz75-work--logs--312-verify.log
[2026-12-19T09:33:14Z] R copied e45e28785811619b63939181ce929d7497af56c6b0c21cb07e6dda7ea6db7e0b /root/btc-forensics/tz75-work--logs--313-host.log
[2026-12-19T09:33:14Z] R copied 58e940ad44b95e1a4ab7d2fa0d7fe41caca0bec0c6eb62c12b718fa916d0cd82 /root/btc-forensics/tz75-work--logs--313-refs.log
[2026-12-19T09:33:14Z] R copied c678c51c38972336b3bf78ec554586e71ec843a5c3abf60b2ad675a6a01a2a9d /root/btc-forensics/tz75-work--logs--313-still.log
[2026-12-19T09:33:14Z] R copied 88f3bdb2daff97149ee476dd8532b226459f07346b3982120648296a6a4bb9e7 /root/btc-forensics/tz75-work--logs--32-selftest.log
[2026-12-19T09:33:14Z] R copied dfe3295acfe992563a14ca0e3484b3d932784ed88a0317572ced18fdbfe3823f /root/btc-forensics/tz75-work--logs--33-reclaim-scratch.log
[2026-12-19T09:33:14Z] R copied eeae820cd742a9c785a6738876a562bb34024ce9cd279cd288980e83287df606 /root/btc-forensics/tz75-work--logs--33-scratch.log
[2026-12-19T09:33:14Z] R copied b0425855a253c67362df5052ecb3da8877c742b0c4a28367da624cb3ba124148 /root/btc-forensics/tz75-work--logs--33-still.log
[2026-12-19T09:33:14Z] R copied d69bc7e12991ac5c83279fb0068399fd9b02eee0146f820a4ddaf4dfa61283f2 /root/btc-forensics/tz75-work--logs--34-probe.log
[2026-12-19T09:33:14Z] R copied bb6c57500c3b3d69deaa6197d5c8730980e04b9150a77a2509366211efa1cdae /root/btc-forensics/tz75-work--logs--35-agree.log
[2026-12-19T09:33:14Z] R copied 858d589c34e1a762c02d1f39cdab2c07be6b44a3c690f3373040f4cd3d4b0c02 /root/btc-forensics/tz75-work--logs--35-reference.log
[2026-12-19T09:33:14Z] R copied f5015f3a44024236e8625c861d38efdc1466d99f0d69a3ea80c41bb9a5e964a2 /root/btc-forensics/tz75-work--logs--35-rehearse.log
[2026-12-19T09:33:14Z] R copied 560e76450a582fadb69d1362226b53f416aca03fe2678b9c6ba7a7b6e7041f72 /root/btc-forensics/tz75-work--logs--36-frame.log
[2026-12-19T09:33:14Z] R copied c9c90be5d832c9d692e424e06be302963b51c64285aec23f65b59c786b5ae4e4 /root/btc-forensics/tz75-work--logs--37-census.log
[2026-12-19T09:33:14Z] R copied 84a21be9734b5977950b7abfb41b45701ea7229192929a8433318a5ef264c510 /root/btc-forensics/tz75-work--logs--38-recensus.log
[2026-12-19T09:33:14Z] R copied 993a61502d6219962d2ede8690ef565afc046695d75dd16e9b3363110d26f3bc /root/btc-forensics/tz75-work--logs--39-score-1.log
[2026-12-19T09:33:14Z] R copied 170f5c167b8ed74392447cd6e7ae27e3452bd16bfb6ffddc47e4bfe4819a91af /root/btc-forensics/tz75-work--logs--39-score-2.log
[2026-12-19T09:33:14Z] R copied 54abb9e7bf329565cb6aa9784b1efd36b336f0c9b16eabe29c37f3381aa4a167 /root/btc-forensics/tz75-work--logs--42-separation.log
[2026-12-19T09:33:14Z] R copied 320aa1a4e101f0412af998fad587761fd7c6533ec95c9517f791aaa5cd8b1e66 /root/btc-forensics/tz75-work--logs--9-reclaim.log
[2026-12-19T09:33:14Z] R copied ee93d78040b16c45cbe7d1b422912471dc6cb07b539aab1cf0c7c4e273ad191a /root/btc-forensics/tz75-work--recensus--census-polymarket.jsonl
[2026-12-19T09:33:14Z] R copied b677aec58de867740925ae4eaf9b912df49741afe7bc651e2e24dea376739e3f /root/btc-forensics/tz75-work--recensus--frame-polymarket.jsonl
[2026-12-19T09:33:14Z] R copied 64cf23abdf704c1791099c2322f882a742403df70062961ee25b41602a4baba4 /root/btc-forensics/tz75-work--rehearsal--census-polymarket.jsonl
[2026-12-19T09:33:14Z] R release a95a85a8353778cb1146a402edc9ad056a197ff05f8b658cecba48e433c90dc7 /root/tz75-work/rehearsal/instrument.json is tz75-rehearsal-reference.json of tz-75-pm1-inputs
[2026-12-19T09:33:14Z] R release f58d5b8812a84dfede0de8da6bdd0f65d060c8025d1eda4b0ed899c99821711d /root/tz75-work/rehearsal/raw-census-polymarket.jsonl.gz is tz75-rehearsal-raw-census-polymarket.jsonl.gz of tz-75-pm1-inputs
[2026-12-19T09:33:14Z] R copied 2909ae5be8844c589a823b41424576048fd31dc7886f4ed3904b4e7daac3e024 /root/btc-forensics/tz75-work--rehearsal--raw-census-polymarket.jsonl.gz.idx
[2026-12-19T09:33:14Z] R release eeb732a199414d6e2b77fd3094e463d1c3b04c5460854e5ce42b2e43299a4666 /root/tz75-work/rehearsal/raw-frame-polymarket.jsonl.gz is tz75-rehearsal-raw-frame-polymarket.jsonl.gz of tz-75-pm1-inputs
[2026-12-19T09:33:14Z] R copied 13085254fb4ef727dd4d29271eadec3b41abe489da995654ce7b8168ab45d7c1 /root/btc-forensics/tz75-work--rehearsal--raw-frame-polymarket.jsonl.gz.idx
[2026-12-19T09:33:14Z] R release a95a85a8353778cb1146a402edc9ad056a197ff05f8b658cecba48e433c90dc7 /root/tz75-work/rehearsal/reference.json is tz75-rehearsal-reference.json of tz-75-pm1-inputs
[2026-12-19T09:33:14Z] R release d9f3d28ad3f0a2fe0373641806695feae06f95a6376402147449bf504e593956 /root/tz75-work/release/tz75-census-polymarket.jsonl.gz is tz75-census-polymarket.jsonl.gz of tz-75-pm1-inputs
[2026-12-19T09:33:14Z] R release a3561967cd0c2f90095f355ce69ecd187a182f03dfd66c4ffac218251676dba2 /root/tz75-work/release/tz75-frame-polymarket.jsonl.gz is tz75-frame-polymarket.jsonl.gz of tz-75-pm1-inputs
[2026-12-19T09:33:15Z] R release 4def48d1875139ccb44f92cde4c40b06f0619ecce307d3761440d08e6d7c9238 /root/tz75-work/release/tz75-raw-census-polymarket.jsonl.gz is tz75-raw-census-polymarket.jsonl.gz of tz-75-pm1-inputs
[2026-12-19T09:33:18Z] R release 1735287e8a429c19fac816f0ff79b4c1c21be5cb5b8d6adea95b89598b40a630 /root/tz75-work/release/tz75-raw-frame-polymarket.jsonl.gz is tz75-raw-frame-polymarket.jsonl.gz of tz-75-pm1-inputs
[2026-12-19T09:33:18Z] R release a95a85a8353778cb1146a402edc9ad056a197ff05f8b658cecba48e433c90dc7 /root/tz75-work/release/tz75-rehearsal-instrument.json is tz75-rehearsal-reference.json of tz-75-pm1-inputs
[2026-12-19T09:33:18Z] R release f58d5b8812a84dfede0de8da6bdd0f65d060c8025d1eda4b0ed899c99821711d /root/tz75-work/release/tz75-rehearsal-raw-census-polymarket.jsonl.gz is tz75-rehearsal-raw-census-polymarket.jsonl.gz of tz-75-pm1-inputs
[2026-12-19T09:33:18Z] R release eeb732a199414d6e2b77fd3094e463d1c3b04c5460854e5ce42b2e43299a4666 /root/tz75-work/release/tz75-rehearsal-raw-frame-polymarket.jsonl.gz is tz75-rehearsal-raw-frame-polymarket.jsonl.gz of tz-75-pm1-inputs
[2026-12-19T09:33:18Z] R release a95a85a8353778cb1146a402edc9ad056a197ff05f8b658cecba48e433c90dc7 /root/tz75-work/release/tz75-rehearsal-reference.json is tz75-rehearsal-reference.json of tz-75-pm1-inputs
[2026-12-19T09:33:18Z] R release db0fc8151cd97eb40ffba96ed7874a1b472291814d462db02c780c603f28fe94 /root/tz75-work/release/tz75-score.json is tz75-score.json of tz-75-pm1-inputs
[2026-12-19T09:33:18Z] R copied ee93d78040b16c45cbe7d1b422912471dc6cb07b539aab1cf0c7c4e273ad191a /root/btc-forensics/tz75-work--run--census-polymarket.jsonl
[2026-12-19T09:33:18Z] R copied b677aec58de867740925ae4eaf9b912df49741afe7bc651e2e24dea376739e3f /root/btc-forensics/tz75-work--run--frame-polymarket.jsonl
[2026-12-19T09:33:19Z] R release 4def48d1875139ccb44f92cde4c40b06f0619ecce307d3761440d08e6d7c9238 /root/tz75-work/run/raw-census-polymarket.jsonl.gz is tz75-raw-census-polymarket.jsonl.gz of tz-75-pm1-inputs
[2026-12-19T09:33:22Z] R release 1735287e8a429c19fac816f0ff79b4c1c21be5cb5b8d6adea95b89598b40a630 /root/tz75-work/run/raw-frame-polymarket.jsonl.gz is tz75-raw-frame-polymarket.jsonl.gz of tz-75-pm1-inputs
[2026-12-19T09:33:22Z] R release db0fc8151cd97eb40ffba96ed7874a1b472291814d462db02c780c603f28fe94 /root/tz75-work/run/score.json is tz75-score.json of tz-75-pm1-inputs
[2026-12-19T09:33:22Z] R copied 957ae5162f42b4b5fc85b46746dc0ee1f3db53c31712a05ab238c4d0ecfbc3c1 /root/btc-forensics/tz75-work--stage--tz75-reference.py
[2026-12-19T09:33:22Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz75-work--stage--research--tz56-k0-favourite.py
[2026-12-19T09:33:22Z] R copied e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7 /root/btc-forensics/tz75-work--stage--research--tz74-pm0-maker.py
[2026-12-19T09:33:22Z] R copied a522a0bfcb4abe8858afde7ec6c160e919808d68a041722ba1c91c3a422634f1 /root/btc-forensics/tz75-work--stage--research--tz75-pm1-weather.py
[2026-12-19T09:33:22Z] RECLAIM PASS: 67 files considered, 32 named by a report, 31 kept by name, 47 copied, 0 already held, 16 left to the Release tz-75-pm1-inputs that holds them; forensic store 3723 -> 3770 files
[2026-12-19T09:33:22Z] malloc tuned: True
[2026-12-19T09:33:22Z] peak memory of this run: 35504128 bytes
[2026-12-19T09:33:22Z] opens, requests and processes refused: 0
exit=0
```

The 16 files left to the Release are the hard-linked and identical copies of its nine assets (eight distinct digests: the rehearsal's two figure files hold the same bytes). The worktree `wt` held no file but its `HEAD`'s, at its upstream `7de35b7`. The forensic store went from 3,723 to 3,770 files.

**Step 3** — B-RECLAIM-OWN, run by the session, not refused; its output written to the session's scratchpad, the one exception of TZ §0.0, and quoted whole:

```
$ cd /root && git -C /root/btc-5m-twap worktree remove /root/tz75-work/wt && rm -rf /root/tz75-work && test -e /root/tz75-work; echo "tz75-work exit=$?"; git -C /root/btc-5m-twap worktree list
tz75-work exit=1
/root/btc-5m-twap       d7cc705 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

`exit=1`: `/root/tz75-work` is gone. The worktree list holds the two worktrees map §3 registers, the primary checkout and `/root/btc-recorder-svc`. The block was run as the TZ prints it, and its output came back as the session's command output. The Executor then wrote those three lines verbatim to the scratchpad as `9-reclaim-own.log`, instead of redirecting the block into it. **Step 4**: this report, finished from the draft and the output above, committed and pushed to `main`.

