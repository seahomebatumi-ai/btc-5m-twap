# TZ-64 report — KM1's unit: resting bids for the favourite on Kalshi, the maker's side, from subaccount 1 on the Kalshi host beside K2

**Status: G-DEPLOY PASS — KM1 quotes the favourite from subaccount `1`:** its unit installed byte for byte on the Kalshi
host, enabled and running since 10:12:32 UTC on 2026-12-06, MainPID `74995`, `NRestarts` `0`, 4 passes of the scan and
39 bids resting at G-LIVE; G-PROVE PASS — three bids placed post-only and read resting, a cross refused by the venue, one
cancelled by its id, the Boss's «Стоп» `15.6` s after the bot's ask, no bid filled in the prove; G-READY 6 of 6, `50`
USD on subaccount `1`; KH, G-LOGINS 5 of 5, G-SSH, G-STUDIO (the studio not installed, at §0.6 and at B-DEPLOY), MEMLOW,
G-HOLD, G-UNIT, G-LIVE and G-K2 PASS. **K2:** stopped `UNRECONCILED` at 04:11:49 UTC on 2026-12-04, its reading
`UNDECIDABLE` at 400 units; G-K2REC PASS, 16 files, every count `0`; the Release `tz-64-k2-records`, 17 assets, each
anonymously equal. **Kalshi refused KM1's restricted key `GET /api_keys`, `403`:** Sports, Elections and
Entertainment are left out of KM1's population. PR #65 open.

Executor: the model the TZ's header names. Run from 09:49:32 UTC to 10:37 UTC on 2026-12-06 (a Sunday),
outside both windows of the header; nothing refused by the session's classifier.

---

## 0. Fingerprint

**Map revision read:** `2026-12-06-b`, as the TZ's header requires. **Anchors**, compared by `mode_fingerprint` at
§0.2 (staged instrument, 09:50:44 UTC) and §3.1 (committed instrument, 09:51:52 UTC), `A2`, `A4`, `A5` and `A6`
re-derived from their files:

| anchor | required | read |
|---|---|---|
| `A1` — observation set | `229a944f2d51` | `229a944f2d51` |
| `A2` — collector | `6c5089330629` | `6c5089330629`, re-derived |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` | equal |
| `A4` — executor contract | `6ac6e10aeabc` | `6ac6e10aeabc`, re-derived |
| `A5` — recorder | `0f6c90451cbd` | `0f6c90451cbd`, re-derived |
| `A6` — pricer | `729f0bcdbee3` | `729f0bcdbee3`, re-derived |

`FINGERPRINT PASS: revision 2026-12-06-b; anchors 6 of 6, 4 re-derived; rows 85: frozen 82 of 82 equal, tracked 2,
reported 1` — both runs. The table below is the §3.1 run's, every row of map §0's table in its order, in the primary
checkout `/root/btc-5m-twap` at `574a37e`:

| path | lines | bytes | state | SHA-256 |
|---|---|---|---|---|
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
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | frozen equal | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` |
| `advisor/adv3.py` | 895 | 51,834 | frozen equal | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | frozen equal | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` |
| `advisor/selftest-adv3.py` | 256 | 19,111 | frozen equal | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` |
| `.gitignore` | 5 | 252 | tracked | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` |
| `SYSTEM-MAP.md` | 1,235 | 344,560 | reported | `35f721686b297cb0b852f7361a9987b805ef05aac476d5ad96fcfc14003923b1` |

---

## 1. Input

- **The specification** `CryptoTZ/TZ-64-km1-unit.md` and **the map** `SYSTEM-MAP.md` (1,235 lines, 344,560 bytes,
  `35f72168…`), from `main` at `574a37e` after contract §1's pull (`888adcb..574a37e`, the upload of both and of TZ-69's
  merge). Read in full: the TZ, and of the map §0, §1, §3, §4, §5's rows K2 and KM1, §6's named rows, §7's named items and
  §9's rows O2, O3, O5, O7, O9, O14 and O15.
- **The stage**, §0.1's script run unchanged (`logs/01-stage.log`): nine files, `658,219` bytes, each at §0.1's SHA-256 —
  the four appendices extracted from the TZ and the four frozen files copied from the checkout:

```
2026-12-06T09:50:39.298637473Z
/root/tz64-work/stage/b-deploy.sh 177 10485 a355b4638855c099677c50f48ee6da4031a246e3e4f5e7f69ffd41ba9662f78a created
/root/tz64-work/stage/deploy/systemd/km1-bot.service 32 1329 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 created
/root/tz64-work/stage/engine/k2-bot.py 3012 160168 bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 created
/root/tz64-work/stage/engine/km1-bot.py 2735 151800 800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1 created
/root/tz64-work/stage/engine/km1-bot.service 32 1329 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 created
/root/tz64-work/stage/engine/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db created
/root/tz64-work/stage/engine/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 created
/root/tz64-work/stage/research/tz63a-k2-balance.py 793 40440 6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3 created
/root/tz64-work/stage/research/tz64-km1-unit.py 1027 57219 eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0 created
exit=0
```

- **The Kalshi host's own records, read and nothing else:** KM1's key `/etc/kalshi-bot/km1/` by KM1's signing modes;
  K2's record `/var/lib/k2-bot/` by `k2-records` (TZ-63a's `records_flow`) and B-DEPLOY's G-K2 reads; the journal and
  wtmp by K2's `logins`.
- **Nothing was re-collected.** No dataset is read or produced by this TZ; the venue's answers are KM1's own requests.

---

## 2. Measurements

### 2.1 The Kalshi host — its identity, its logins, its sshd and the studio, before anything of KM1's existed

`logs/06-access.log` (the capture host), whole:

```
2026-12-06T09:51:04.755717866Z
exit=0
256 SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II btc-5m-twap executor, capture host to kalshi host (ED25519)
user root
identitiesonly yes
serveraliveinterval 15
hostkeyalias kalshi-host
identityfile /root/.ssh/kalshi-host
# Host kalshi-host found: line 10 
kalshi-host ED25519 SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI
# Host kalshi-host found: line 11 
kalshi-host RSA SHA256:WYqdFYGglAlX5Nqh2MiEQ+Q8Lc7q/JmgQpH6OZ2D5ek
# Host kalshi-host found: line 12 
kalshi-host ECDSA SHA256:SRLxTT3E4WSu/hoIbcjLo50SKEvxdcTMWyo4vGMxMr8
vultr
root
work tree exit=1
km1 key-id exit=0
km1 ed25519.key exit=0
km1 ed25519.pub exit=0
km1 telegram-token exit=1
km1 chat-id exit=1
km1 code exit=1
km1 record exit=1
not-found
0 0 failed 
K2 stop record exit=0
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  /root/k2-bot-svc/k2-bot.py
      Avail
16607825920
```

K2's unit `failed`, MainPID `0`, `NRestarts` `0` (printed in `systemctl show`'s own order), and its stop record standing.

`logs/07-copy.log`, whole — the eight files at §0.1's SHA-256 on the Kalshi host:

```
2026-12-06T09:51:13.984130882Z
exit=0
scp exit=0
scp exit=0
scp exit=0
800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1  engine/km1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  engine/k2-bot.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  engine/tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  engine/tz58-kalshi-host.py
4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6  engine/km1-bot.service
a355b4638855c099677c50f48ee6da4031a246e3e4f5e7f69ffd41ba9662f78a  b-deploy.sh
eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0  research/tz64-km1-unit.py
6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3  research/tz63a-k2-balance.py
  2735 151800 engine/km1-bot.py
    32   1329 engine/km1-bot.service
   177  10485 b-deploy.sh
  1027  57219 research/tz64-km1-unit.py
  3971 220833 total
```

`40-host.log` (the Kalshi host, copied), whole:

```
2026-12-06T09:51:23.637155735Z
[2026-12-06T09:51:23Z] KM1 km1-bot.py host, python 3.12.3
[2026-12-06T09:51:23Z] KH1 Ubuntu 24.04 PASS
[2026-12-06T09:51:23Z] KH2 Python 3.12 PASS
[2026-12-06T09:51:23Z] KH3 not the capture host PASS
[2026-12-06T09:51:23Z] KH4 not the live host in Sofia PASS
[2026-12-06T09:51:23Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-06T09:51:23Z] KH PASS: 5 of 5
[2026-12-06T09:51:23Z] END host; peak 49897472 bytes; refused 0; lookups 0, requests 0
exit=0
```

`41-logins.log` (the Kalshi host, copied), whole:

```
2026-12-06T09:51:28.016190474Z
[2026-12-06T09:51:28Z] K2 k2-bot.py logins, python 3.12.3
[2026-12-06T09:51:29Z] LOGINS booted 2026-11-28T13:23:40Z; the journal's first entry 2026-11-28T13:23:46Z; 73443 lines
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T15:07:03Z password for root from the Boss's own login's address
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:41:01Z password for root from the capture host
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:41:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:41:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:41:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:41:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:41:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:41:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:42:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:42:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:42:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:42:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:43:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:43:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:43:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:43:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-28T23:43:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T00:02:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T00:02:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T00:02:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T00:02:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T00:03:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T00:03:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T00:03:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T00:03:11Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T00:03:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T10:10:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T10:10:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T10:10:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T10:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T10:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T10:10:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T10:10:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T10:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T10:11:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T10:11:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T10:11:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:10:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:10:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:10:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:10:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:11:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:11:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:11:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:42:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:42:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:42:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:42:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:42:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:42:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:42:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:42:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:42:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:43:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:46:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:47:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:48:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:48:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:49:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:49:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:49:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:49:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:50:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:50:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:50:50Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:50:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:51:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:51:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:51:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:53:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:54:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:55:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:56:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:57:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:58:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T11:59:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:00:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:01:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:02:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:03:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:03:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:04:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:05:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:06:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:07:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:08:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:08:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:08:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:08:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:08:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:08:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-29T12:09:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:14:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:14:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:14:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:14:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:14:30Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:14:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:14:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:14:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:15:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:16:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:20:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:20:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:31:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:31:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:32:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:33:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:34:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:35:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:36:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:37:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:38:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:38:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:39:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:39:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:40:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:40:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:41:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:41:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:44:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:44:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:44:53Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:44:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:45:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T10:45:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T11:57:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T11:57:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T11:58:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T11:58:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T11:58:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T11:58:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T11:58:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T11:58:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T11:59:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T11:59:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:03:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:04:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:04:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:04:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:05:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:05:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:06:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:07:40Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:08:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:09:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:10:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:11:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:12:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:13:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:14:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:16:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:17:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:18:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:19:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:20:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:21:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:21:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:21:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:21:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:21:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:21:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:22:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:22:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:22:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:22:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:22:24Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:22:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-11-30T12:24:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-12-04T16:56:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-12-06T09:51:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-12-06T09:51:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-12-06T09:51:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-12-06T09:51:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-12-06T09:51:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-12-06T09:51:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-12-06T09:51:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-12-06T09:51:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] ACCEPTED 2026-12-06T09:51:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T09:51:29Z] BOSS LOGIN at 2026-11-28T15:07:03Z: one, from an address not the capture host's
[2026-12-06T09:51:29Z] SESSION root on pts/0 at 2026-12-04T16:56:10Z: the capture host
[2026-12-06T09:51:29Z] SESSION root on pts/0 at 2026-11-29T11:49:15Z: the capture host
[2026-12-06T09:51:29Z] SESSION root on pts/0 at 2026-11-28T15:07:04Z: the Boss's own login
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:47Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:36Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:35Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:30Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:29Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:23Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:14Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:13Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:51Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:49Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:48Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:17Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-06T09:51:29Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:10Z: before this boot
[2026-12-06T09:51:29Z] ACCOUNT linuxuser can log in; authorized keys none
[2026-12-06T09:51:29Z] ACCOUNT root can log in; authorized keys ['SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II']
[2026-12-06T09:51:29Z] L1 the journal holds this boot from its first minute PASS
[2026-12-06T09:51:29Z] L2 every acceptance root's from the capture host, by the Executor's key or B-ACCESS's password, or the Boss's own at 15:07:03 PASS
[2026-12-06T09:51:29Z] L3 wtmp read, every network session of this boot from the capture host or the Boss's own login PASS
[2026-12-06T09:51:29Z] L4 root's one authorized key the Executor's PASS
[2026-12-06T09:51:29Z] L5 no other account holds a key PASS
[2026-12-06T09:51:29Z] G-LOGINS PASS: 5 of 5; acceptances 188, foreign 0; sessions 162
[2026-12-06T09:51:29Z] END logins; peak 46297088 bytes; refused 0; lookups 0, requests 0
exit=0
```

`logs/08-methods.log`, whole:

```
2026-12-06T09:51:32.919345090Z
[2026-12-06T09:51:32Z] TZ-64 tz64-km1-unit.py methods after, python 3.12.3
[2026-12-06T09:51:33Z] METHODS after: the methods the Kalshi host's sshd offers root, from outside: ['publickey']; ssh exit 255
[2026-12-06T09:51:33Z] G-SSH publickey alone, from outside: PASS
[2026-12-06T09:51:33Z] PEAK 20316160 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

`42-studio.log` (the Kalshi host, copied), whole — G-STUDIO at §0.6, before the Boss's first step:

```
2026-12-06T09:51:36.262749792Z
[2026-12-06T09:51:36Z] TZ-64 tz64-km1-unit.py studio , python 3.12.3
[2026-12-06T09:51:36Z] STUDIO installed False: studio-* users 0; units []; trees []; Docker False
[2026-12-06T09:51:36Z] G-STUDIO PASS: the studio is not installed - no studio-* user, unit or tree, and no Docker
[2026-12-06T09:51:36Z] PEAK 20840448 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

### 2.2 KM1 — B-DEPLOY, `60-deploy.log` whole (the Kalshi host, copied)

Started by the Executor's line at 10:07:16 UTC (`logs/36-deploy-start.log`: `Running as unit: tz64-deploy.service`,
`exit=0`). The Boss's `/start` reached KM1's bot before 10:09:24 UTC, when `find-chat` pinned the chat. **The ask was
printed to the log at 10:11:26 UTC and sent; the Boss pressed «Стоп» in KM1's chat, and KM1's stop record `drill` reads
10:11:42 UTC — `15.6` s after the ask.** The Executor's relay of the ask to the Boss in the session went at 10:11:53
UTC, after his press (§6 item 7).

```
2026-12-06T10:07:17.302Z B-DEPLOY BEGIN pid 74352
[2026-12-06T10:07:17Z] KM1 km1-bot.py host, python 3.12.3
[2026-12-06T10:07:17Z] KH1 Ubuntu 24.04 PASS
[2026-12-06T10:07:17Z] KH2 Python 3.12 PASS
[2026-12-06T10:07:17Z] KH3 not the capture host PASS
[2026-12-06T10:07:17Z] KH4 not the live host in Sofia PASS
[2026-12-06T10:07:17Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-06T10:07:17Z] KH PASS: 5 of 5
[2026-12-06T10:07:17Z] END host; peak 49922048 bytes; refused 0; lookups 0, requests 0
[2026-12-06T10:07:17Z] TZ-64 tz64-km1-unit.py studio , python 3.12.3
[2026-12-06T10:07:17Z] STUDIO installed False: studio-* users 0; units []; trees []; Docker False
[2026-12-06T10:07:17Z] G-STUDIO PASS: the studio is not installed - no studio-* user, unit or tree, and no Docker
[2026-12-06T10:07:17Z] PEAK 21102592 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
/root/k2-bot-svc/k2-bot.py: OK
2026-12-06T10:07:17.751Z B-DEPLOY G-K2 before: MainPID=0 NRestarts=0 ExecMainStatus=3 ActiveState=failed SubState=failed UnitFileState=enabled its stop record: UNRECONCILED at 2026-12-04T04:11:49Z: the balance 2,1194 from the unit's money for 3 reads
2026-12-06T10:07:17.919Z B-DEPLOY G-K2 before, its own status: [2026-12-06T10:07:17Z] STATUS started 2026-11-29T11:50:50Z; b0 51; keys 1999; orders {'filled': 1999, 'none': 35}; refused 0; skipped 0; scans 1307; reading {'at': 1796281254.928267, 'earn': '-3.43329687958489201561779832384691534000628191392041880509107', 'n': 400, 'no_earn': '2.60493488802519500117056297923488292212287788117101803701625', 'verdict': 'UNDECIDABLE'}; stop UNRECONCILED
2026-12-06T10:07:17.958Z B-DEPLOY G-K2 before, its journal's last events: 12-04T04:06:04Z result; 12-04T04:06:05Z scan; 12-04T04:06:48Z fill; 12-04T04:06:48Z settle; 12-04T04:09:48Z recon; 12-04T04:10:29Z result; 12-04T04:10:48Z fill; 12-04T04:10:48Z recon; 12-04T04:11:04Z scan; 12-04T04:11:04Z attest; 12-04T04:11:48Z recon; 12-04T04:11:49Z stop
[2026-12-06T10:07:18Z] KM1 km1-bot.py find-chat, python 3.12.3
[2026-12-06T10:07:22Z] BOT is_bot True
[2026-12-06T10:09:24Z] CHAT pinned: one private chat sent /start; file mode 0600 uid 0 bytes 10
[2026-12-06T10:09:24Z] END find-chat; peak 49942528 bytes; refused 0; lookups 1, requests 7
km1-bot.py: OK
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
km1-bot.service: OK
km1-bot.py: OK
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
km1-bot.service: OK
-rw-r--r-- 1 root root 1329 Dec  6 10:09 /etc/systemd/system/km1-bot.service

/root/km1-bot-svc:
total 560
drwx------ 2 root root   4096 Dec  6 10:09 .
drwx------ 7 root root   4096 Dec  6 10:09 ..
-rw------- 1 root root 160168 Dec  6 10:09 k2-bot.py
-rw------- 1 root root 151800 Dec  6 10:09 km1-bot.py
-rw------- 1 root root   1329 Dec  6 10:09 km1-bot.service
-rw------- 1 root root 116543 Dec  6 10:09 tz56-k0-favourite.py
-rw------- 1 root root 118906 Dec  6 10:09 tz58-kalshi-host.py
2026-12-06T10:09:24.751Z B-DEPLOY installed: MainPID=0 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=inactive SubState=dead UnitFileState=disabled 
2026-12-06T10:09:24.835Z B-DEPLOY MEMLOW K2's unit, system.slice, its cgroup and KM1's unit: 104857600 209715200 209715200 104857600
[2026-12-06T10:09:24Z] KM1 km1-bot.py ready, python 3.12.3
[2026-12-06T10:09:25Z] MemAvailable read 1: 638136320 bytes, floor 230208000
[2026-12-06T10:09:25Z] available on /: 16606445568 bytes, floor 2247483648
[2026-12-06T10:09:26Z] API KEYS read by this key: status 403, {"code": "this_API_key_is_restricted_to_a_single_sub-account_and_cannot_access_this_endpoint", "message": "this API key is restricted to a single sub-account and cannot access this endpoint"}; the attestation unread: Sports, Elections and Entertainment left out
[2026-12-06T10:09:26Z] ACCOUNT {'trading': True, 'api_keys': 403, 'key': None, 'attest_exp': None, 'api_keys_said': '{"code": "this_API_key_is_restricted_to_a_single_sub-account_and_cannot_access_this_endpoint", "message": "this API key is restricted to a single sub-account and cannot access this endpoint"}', 'subaccounts': [1], 'cash': '50', 'resting': 0, 'positions': 0, 'bot': True}
[2026-12-06T10:09:26Z] R1 the exchange trading PASS
[2026-12-06T10:09:26Z] R2 this key restricted to subaccount 1: Kalshi's listing of subaccount balances holds its rows alone PASS
[2026-12-06T10:09:26Z] R3 subaccount 1's cash on shard 0 at least 50 USD PASS
[2026-12-06T10:09:26Z] R4 no resting order of subaccount 1 PASS
[2026-12-06T10:09:26Z] R5 no open position of subaccount 1 PASS
[2026-12-06T10:09:26Z] R6 the bot answers, its chat pinned PASS
[2026-12-06T10:09:26Z] G-READY PASS: 6 of 6
[2026-12-06T10:09:26Z] END ready; peak 49860608 bytes; refused 0; lookups 2, requests 6
2026-12-06T10:09:26.289Z B-DEPLOY G-PROVE: KM1's bids placed and read resting, a cross refused, one cancelled; the bot asks the Boss in KM1's chat to press «Стоп»
[2026-12-06T10:09:26Z] KM1 km1-bot.py prove, python 3.12.3
[2026-12-06T10:09:26Z] MemAvailable read 1: 638455808 bytes, floor 230208000
[2026-12-06T10:09:26Z] available on /: 16606441472 bytes, floor 2247483648
[2026-12-06T10:09:27Z] R1 the exchange trading PASS
[2026-12-06T10:09:27Z] R2 this key restricted to subaccount 1: Kalshi's listing of subaccount balances holds its rows alone PASS
[2026-12-06T10:09:27Z] R3 subaccount 1's cash on shard 0 at least 50 USD PASS
[2026-12-06T10:09:27Z] R4 no resting order of subaccount 1 PASS
[2026-12-06T10:09:27Z] R5 no open position of subaccount 1 PASS
[2026-12-06T10:09:27Z] R6 the bot answers, its chat pinned PASS
[2026-12-06T10:09:27Z] G-READY PASS: 6 of 6
[2026-12-06T10:11:23Z] PROVE bid on KXRAIN-26DEC06-EWR yes at 23/25: live
[2026-12-06T10:11:23Z] PROVE bid on KXHIGHTSEA-26DEC06-B46.5 no at 22/25: live
[2026-12-06T10:11:23Z] PROVE bid on KXTEMPCHIHS-26DEC0606-T47.99 yes at 87/100: live
[2026-12-06T10:11:26Z] ASK the Boss in Telegram: KM1 · проверка кнопки «Стоп»: нажмите «Стоп» в течение 30 минут. Бот снимет свои заявки, остановится и запишет остановку; затем его запустят снова на хосте.
[2026-12-06T10:11:43Z] G-POST PASS
[2026-12-06T10:11:43Z] G-REST PASS
[2026-12-06T10:11:43Z] G-CROSS PASS
[2026-12-06T10:11:43Z] G-CANCEL PASS
[2026-12-06T10:11:43Z] G-STOP PASS
[2026-12-06T10:11:43Z] G-LEDGER PASS
[2026-12-06T10:11:43Z] G-FILL none - no bid filled in the prove
[2026-12-06T10:11:43Z] G-FEE none - no bid filled in the prove
[2026-12-06T10:11:43Z] PROVE record prove-1.json: bids [{'ticker': 'KXRAIN-26DEC06-EWR', 'side': 'yes', 'price': '23/25', 'count': '1/10', 'status': 'live', 'series': 'KXRAIN', 'category': 'Climate and Weather'}, {'ticker': 'KXHIGHTSEA-26DEC06-B46.5', 'side': 'no', 'price': '22/25', 'count': '1/10', 'status': 'live', 'series': 'KXHIGHTSEA', 'category': 'Climate and Weather'}, {'ticker': 'KXTEMPCHIHS-26DEC0606-T47.99', 'side': 'yes', 'price': '87/100', 'count': '1/10', 'status': 'live', 'series': 'KXTEMPCHIHS', 'category': 'Climate and Weather'}]; cross ['crossed']; cancel {'reduced': '1/10', 'gone_reads': 2, 'final_reads': 1}; fills []; final reads 1, the cash less the unit's money 0; drill 15.6 s
[2026-12-06T10:11:43Z] G-PROVE PASS
[2026-12-06T10:11:43Z] END prove; peak 180383744 bytes; refused 0; lookups 2, requests 449
2026-12-06T10:11:43.392Z B-DEPLOY started with the stop record standing, exit=0; read in 45 s
2026-12-06T10:12:28.412Z B-DEPLOY G-HOLD read: MainPID=0 Result=exit-code NRestarts=0 ExecMainStatus=3 ActiveState=failed SubState=failed UnitFileState=disabled 
[2026-12-06T10:12:28Z] KM1 km1-bot.py unit hold, python 3.12.3
[2026-12-06T10:12:28Z] UNIT hold MainPID=0 Result=exit-code NRestarts=0 ExecMainStatus=3 MemoryPeak=[not set] LoadState=loaded ActiveState=failed SubState=failed UnitFileState=disabled ActiveEnterTimestamp=Sun 2026-12-06 10:11:43 UTC
[2026-12-06T10:12:28Z] UNIT FILE /etc/systemd/system/km1-bot.service byte for byte the service's copy: True
[2026-12-06T10:12:28Z] END unit; peak 49942528 bytes; refused 0; lookups 0, requests 0
[2026-12-06T10:11:43Z] KM1 km1-bot.py serve, python 3.12.3
[2026-12-06T10:11:43Z] SERVE the stop record stands: drill at 2026-12-06T10:11:42Z; peak 49807360 bytes; refused 0; lookups 0, requests 0
[2026-12-06T10:11:43Z] END serve; peak 49807360 bytes; refused 0; lookups 0, requests 0
2026-12-06T10:12:28.744Z B-DEPLOY G-HOLD PASS
[2026-12-06T10:12:28Z] KM1 km1-bot.py clear-stop, python 3.12.3
[2026-12-06T10:12:31Z] CLEARED the stop record drill into /var/lib/km1-bot/stops/1-drill.json; the chat read past 1 update(s)
[2026-12-06T10:12:31Z] END clear-stop; peak 49827840 bytes; refused 0; lookups 1, requests 2
Created symlink /etc/systemd/system/multi-user.target.wants/km1-bot.service → /etc/systemd/system/km1-bot.service.
2026-12-06T10:12:32.124Z B-DEPLOY enabled and started; read in 60 s
2026-12-06T10:13:32.144Z B-DEPLOY G-UNIT read: MainPID=74995 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-12-06T10:13:32Z] KM1 km1-bot.py unit start, python 3.12.3
[2026-12-06T10:13:32Z] UNIT start MainPID=74995 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=104091648 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Sun 2026-12-06 10:12:32 UTC
[2026-12-06T10:13:32Z] UNIT FILE /etc/systemd/system/km1-bot.service byte for byte the service's copy: True
[2026-12-06T10:13:32Z] END unit; peak 49946624 bytes; refused 0; lookups 0, requests 0
[2026-12-06T10:13:32Z] KM1 km1-bot.py status, python 3.12.3
[2026-12-06T10:13:33Z] STATUS started 2026-12-06T10:09:27Z; b0 50; ceiling 50; orders {'closed': 3, 'crossed': 1}; keys {'free': 3}; scans 1; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; attestation read 403; stop None
[2026-12-06T10:13:33Z] END status; peak 49971200 bytes; refused 0; lookups 0, requests 0
2026-12-06T10:13:33.464Z B-DEPLOY G-UNIT PASS
2026-12-06T10:13:33.510Z B-DEPLOY G-LIVE read in 839 s
2026-12-06T10:27:32.535Z B-DEPLOY G-LIVE read: MainPID=74995 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-12-06T10:27:32Z] KM1 km1-bot.py unit live, python 3.12.3
[2026-12-06T10:27:32Z] UNIT live MainPID=74995 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=176193536 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Sun 2026-12-06 10:12:32 UTC
[2026-12-06T10:27:32Z] UNIT FILE /etc/systemd/system/km1-bot.service byte for byte the service's copy: True
[2026-12-06T10:27:32Z] END unit; peak 49950720 bytes; refused 0; lookups 0, requests 0
[2026-12-06T10:27:32Z] KM1 km1-bot.py status, python 3.12.3
[2026-12-06T10:27:33Z] STATUS started 2026-12-06T10:09:27Z; b0 50; ceiling 50; orders {'closed': 22, 'crossed': 1, 'live': 39}; keys {'occupied': 39, 'free': 2}; scans 4; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; attestation read 403; stop None
[2026-12-06T10:27:33Z] END status; peak 49963008 bytes; refused 0; lookups 0, requests 0
2026-12-06T10:27:33.200Z B-DEPLOY G-LIVE the unit's passes of the scan: 4
2026-12-06T10:27:33.215Z B-DEPLOY G-LIVE memory: MemAvailable 478093312; KM1 159715328 now, 176193536 at its peak; system.slice 610205696; the studio none
2026-12-06T10:27:33.243Z B-DEPLOY G-LIVE PASS
/root/k2-bot-svc/k2-bot.py: OK
2026-12-06T10:27:33.290Z B-DEPLOY G-K2 after: MainPID=0 NRestarts=0 ExecMainStatus=3 ActiveState=failed SubState=failed UnitFileState=enabled its stop record: UNRECONCILED
2026-12-06T10:27:33.292Z B-DEPLOY G-K2 PASS: K2 was not running before this run
2026-12-06T10:27:33.294Z B-DEPLOY END exit=0
```

The prove's three bids, each `0.10` contract, every one in the category `Climate and Weather` (no attested category, the
attestation unread):

| market | side | price | status at G-POST | then |
|---|---|---|---|---|
| `KXRAIN-26DEC06-EWR` | `yes` | `0.92` (`23/25`) | `live` | G-CROSS on its market: a post-only bid at the favourite's ask, `crossed` at the first try; then cancelled by its id — `reduced_by` `0.10`, gone from the resting orders at read 2, its record final at read 1 |
| `KXHIGHTSEA-26DEC06-B46.5` | `no` | `0.88` (`22/25`) | `live` | cancelled by «Стоп» |
| `KXTEMPCHIHS-26DEC0606-T47.99` | `yes` | `0.87` (`87/100`) | `live` | cancelled by «Стоп» |

No bid filled: G-FILL and G-FEE read `none - no bid filled in the prove`. G-LEDGER at read 1, the cash less the unit's
money `0`. The prove's peak `180,383,744` bytes, `449` requests, `2` lookups.

`70-status.log` and `71-unit.log` (the Kalshi host, copied), whole — the closing reads, §3.6:

```
2026-12-06T10:28:07.596595369Z
[2026-12-06T10:28:07Z] KM1 km1-bot.py status, python 3.12.3
[2026-12-06T10:28:07Z] STATUS started 2026-12-06T10:09:27Z; b0 50; ceiling 50; orders {'closed': 22, 'crossed': 1, 'live': 39}; keys {'occupied': 39, 'free': 2}; scans 4; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; attestation read 403; stop None
[2026-12-06T10:28:07Z] END status; peak 49905664 bytes; refused 0; lookups 0, requests 0
exit=0
```

```
2026-12-06T10:28:08.634257173Z
[2026-12-06T10:28:08Z] KM1 km1-bot.py unit closing, python 3.12.3
[2026-12-06T10:28:08Z] UNIT closing MainPID=74995 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=176193536 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Sun 2026-12-06 10:12:32 UTC
[2026-12-06T10:28:08Z] UNIT FILE /etc/systemd/system/km1-bot.service byte for byte the service's copy: True
[2026-12-06T10:28:08Z] END unit; peak 49889280 bytes; refused 0; lookups 0, requests 0
exit=0
```

`72-host-after.log` (the Kalshi host, copied), whole:

```
2026-12-06T10:28:09.693542728Z
[2026-12-06T10:28:09Z] KM1 km1-bot.py host, python 3.12.3
[2026-12-06T10:28:10Z] KH1 Ubuntu 24.04 PASS
[2026-12-06T10:28:10Z] KH2 Python 3.12 PASS
[2026-12-06T10:28:10Z] KH3 not the capture host PASS
[2026-12-06T10:28:10Z] KH4 not the live host in Sofia PASS
[2026-12-06T10:28:10Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-06T10:28:10Z] KH PASS: 5 of 5
[2026-12-06T10:28:10Z] END host; peak 49917952 bytes; refused 0; lookups 0, requests 0
exit=0
```

**KM1's memory, printed and judged by no gate:** its unit's `MemoryPeak` `104,091,648` bytes at G-UNIT and
`176,193,536` at G-LIVE and at the closing read — page cache included (map §6, memory) — under its `MemoryMax` `192M`,
`201,326,592`; `memory.current` `159,715,328` at G-LIVE; the host's `MemAvailable` `478,093,312`; `system.slice`
`610,205,696`; the studio's slice `none` (not installed). See §6 item 9.

### 2.3 K2 — its stop, its reading and its records

**G-K2 before** (B-DEPLOY step 1, 10:07:17 UTC; `60-deploy.log` above): K2's installed code `bbc0b7ef…` `OK`; its unit
`failed`, `ExecMainStatus` `3`, MainPID `0`, `NRestarts` `0`, `enabled`; **its stop record `UNRECONCILED` at
2026-12-04T04:11:49Z: "the balance 2,1194 from the unit's money for 3 reads"**; its own `status` — started
2026-11-29T11:50:50Z, `b0` `51`, `keys` `1999`, orders `filled` `1999` and `none` `35`, `scans` `1307`, its reading
`UNDECIDABLE` at `n` `400`, the EARN capital's figure `−3.433…` and NO EARN's `2.604…`, read at 2026-12-03T07:00:54Z;
its journal's last twelve events from `12-04T04:06:04Z result` to `12-04T04:11:49Z stop`, the last three before the stop
`recon` at 04:09:48, 04:10:48 and 04:11:48 UTC. **G-K2 after** (10:27:33 UTC): the code `OK`, the unit as before, its
stop record `UNRECONCILED` — `G-K2 PASS: K2 was not running before this run`. Nothing of K2's was started, stopped or
cleared; its unit was given `MemoryLow` `100M` (MEMLOW).

`61-k2records.log` (the Kalshi host, copied), whole:

```
2026-12-06T10:28:15.728956672Z
[2026-12-06T10:28:15Z] TZ-64 tz64-km1-unit.py k2-records , python 3.12.3
[2026-12-06T10:28:16Z] RECORD k2--journal--2026-11-29.jsonl from journal/2026-11-29.jsonl: 1941 lines 295357 bytes; the copy 1941 lines 295357 bytes sha256 6c7ed1c7762564301eaa3cf5b984330ce52d04df5ba771d46be64a9f05098aa2
[2026-12-06T10:28:16Z] RECORD k2--journal--2026-11-30.jsonl from journal/2026-11-30.jsonl: 5543 lines 767455 bytes; the copy 5543 lines 767455 bytes sha256 8c7ed4ae55c33accaf0a89445b7249af4ae389dd646da02a2665ad8612d9eaaa
[2026-12-06T10:28:16Z] RECORD k2--journal--2026-12-01.jsonl from journal/2026-12-01.jsonl: 1194 lines 166230 bytes; the copy 1194 lines 166230 bytes sha256 af7b99f62906423c6894547555dde9734244a729ab77c6c0e9c86c6ed079d61e
[2026-12-06T10:28:16Z] RECORD k2--journal--2026-12-02.jsonl from journal/2026-12-02.jsonl: 6120 lines 824929 bytes; the copy 6120 lines 824929 bytes sha256 b481d905ff4f9d499e55685fe7e8d21cfafad16e56b67321857574aa3211aa8f
[2026-12-06T10:28:16Z] RECORD k2--journal--2026-12-03.jsonl from journal/2026-12-03.jsonl: 1371 lines 200075 bytes; the copy 1371 lines 200075 bytes sha256 ed8e84898c23d5edac71428583c949b30596207db795a8c84af389b8b7af4e22
[2026-12-06T10:28:16Z] RECORD k2--journal--2026-12-04.jsonl from journal/2026-12-04.jsonl: 274 lines 40174 bytes; the copy 274 lines 40174 bytes sha256 a6da3ecd20315a1bd74bc8241fa3e9d379cad16578ea56145a005f798b74d59a
[2026-12-06T10:28:16Z] RECORD k2--orders.jsonl from orders.jsonl: 6067 lines 1028176 bytes; the copy 6067 lines 977326 bytes sha256 d55ebefc05ead2afeabf827e80a830fa2af6d97d50050b5b78ecf7083aa45253
[2026-12-06T10:28:16Z] RECORD k2--prove-1.json from prove-1.json: 57 lines 1098 bytes; the copy 57 lines 1098 bytes sha256 7d11ef03ba021bf2fddd87f87a7d50722975e90582df1bca116a1f157943194a
[2026-12-06T10:28:16Z] RECORD k2--prove-2.json from prove-2.json: 60 lines 1257 bytes; the copy 60 lines 1257 bytes sha256 a884dd406fd1187e05b7b41f9ba3aad1b3387fe150a7248b25f009abba8141f0
[2026-12-06T10:28:16Z] RECORD k2--series.json from series.json: 0 lines 125052 bytes; the copy 0 lines 125052 bytes sha256 351f63c38f5bdd8ec24fb3818af0e20e01af1f9091aa1e223aec9ffb068c7ea0
[2026-12-06T10:28:16Z] RECORD k2--service.log from service.log: 30 lines 2424 bytes; the copy 30 lines 2424 bytes sha256 74f15cb8af270e1a2e7c2d2bfcc8a8b912f97fc1486c22ec7dc91dec87454258
[2026-12-06T10:28:16Z] RECORD k2--state.json from state.json: 23 lines 597 bytes; the copy 23 lines 597 bytes sha256 bd9af43c78b71a2b73c7bd7617e2757b07c7e5bb254a7965906f0e47ea1bd518
[2026-12-06T10:28:16Z] RECORD k2--stop.json from stop.json: 8 lines 247 bytes; the copy 8 lines 247 bytes sha256 ef1baa77c42eb81f6d496388a3915ca9dc2ca8895dd567fc394ab32a92b1c2dc
[2026-12-06T10:28:16Z] RECORD k2--stops--1-drill.json from stops/1-drill.json: 8 lines 273 bytes; the copy 8 lines 273 bytes sha256 1cee74db0c3c6a2eaeebfdb555fc99c6f56c626b1b84f31c46640aba1d082d0e
[2026-12-06T10:28:16Z] RECORD k2--stops--2-UNRECONCILED.json from stops/2-UNRECONCILED.json: 8 lines 248 bytes; the copy 8 lines 248 bytes sha256 deafc5f7491d49fb9c93737883b071deb3222f2e945396b217e3413befa0a8ef
[2026-12-06T10:28:16Z] RECORD k2--stops--3-drill.json from stops/3-drill.json: 8 lines 272 bytes; the copy 8 lines 272 bytes sha256 7198fa92c4cf55366a093a8a052c0323ceaf374dfc3216b572147b3ac2ed8d1c
[2026-12-06T10:28:16Z] COUNT a bot token's form in the copies: 0
[2026-12-06T10:28:16Z] COUNT a private key's form in the copies: 0
[2026-12-06T10:28:16Z] COUNT a whole UUID in the copies: 0
[2026-12-06T10:28:16Z] COUNT an IPv4 address in the copies: 0
[2026-12-06T10:28:16Z] COUNT chat-id in the copies: 0
[2026-12-06T10:28:16Z] COUNT key-id in the copies: 0
[2026-12-06T10:28:16Z] COUNT km1/key-id in the copies: 0
[2026-12-06T10:28:16Z] COUNT telegram-token in the copies: 0
[2026-12-06T10:28:16Z] K2 STOP {"cancel_all": 204, "code_sha256": "bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906", "detail": "the balance 2,1194 from the unit's money for 3 reads", "reason": "UNRECONCILED", "resting_gone": 1, "t": 1796357509.0192542}; READING {"at": 1796281254.928267, "earn": "-3.43329687958489201561779832384691534000628191392041880509107", "n": 400, "no_earn": "2.60493488802519500117056297923488292212287788117101803701625", "verdict": "UNDECIDABLE"}
[2026-12-06T10:28:16Z] G-K2REC PASS: 16 files, every count 0, /root/tz64-work/k2-records kept
[2026-12-06T10:28:16Z] PEAK 29663232 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

`logs/81-k2rec-copy.log`, whole:

```
2026-12-06T10:28:21.690860609Z
tar exit=0
exit=0
records equal: 18 files
```

**The Release `tz-64-k2-records`**, its tag at the branch's commit `b4617d7`, 17 assets — the 16 records and their
manifest `k2-records-manifest.txt` (1,427 bytes, `86f1b2c3dde605840297cee99fe33b0fe77a5c5409b5b67df4abcecb72d7692c`) —
`3,404,441` bytes in all; its notes `k2-records/notes.md` (`e7649121…`). The records' SHA-256, as the manifest holds them:

```
6c7ed1c7762564301eaa3cf5b984330ce52d04df5ba771d46be64a9f05098aa2  k2--journal--2026-11-29.jsonl
8c7ed4ae55c33accaf0a89445b7249af4ae389dd646da02a2665ad8612d9eaaa  k2--journal--2026-11-30.jsonl
af7b99f62906423c6894547555dde9734244a729ab77c6c0e9c86c6ed079d61e  k2--journal--2026-12-01.jsonl
b481d905ff4f9d499e55685fe7e8d21cfafad16e56b67321857574aa3211aa8f  k2--journal--2026-12-02.jsonl
ed8e84898c23d5edac71428583c949b30596207db795a8c84af389b8b7af4e22  k2--journal--2026-12-03.jsonl
a6da3ecd20315a1bd74bc8241fa3e9d379cad16578ea56145a005f798b74d59a  k2--journal--2026-12-04.jsonl
d55ebefc05ead2afeabf827e80a830fa2af6d97d50050b5b78ecf7083aa45253  k2--orders.jsonl
7d11ef03ba021bf2fddd87f87a7d50722975e90582df1bca116a1f157943194a  k2--prove-1.json
a884dd406fd1187e05b7b41f9ba3aad1b3387fe150a7248b25f009abba8141f0  k2--prove-2.json
351f63c38f5bdd8ec24fb3818af0e20e01af1f9091aa1e223aec9ffb068c7ea0  k2--series.json
74f15cb8af270e1a2e7c2d2bfcc8a8b912f97fc1486c22ec7dc91dec87454258  k2--service.log
bd9af43c78b71a2b73c7bd7617e2757b07c7e5bb254a7965906f0e47ea1bd518  k2--state.json
ef1baa77c42eb81f6d496388a3915ca9dc2ca8895dd567fc394ab32a92b1c2dc  k2--stop.json
1cee74db0c3c6a2eaeebfdb555fc99c6f56c626b1b84f31c46640aba1d082d0e  k2--stops--1-drill.json
deafc5f7491d49fb9c93737883b071deb3222f2e945396b217e3413befa0a8ef  k2--stops--2-UNRECONCILED.json
7198fa92c4cf55366a093a8a052c0323ceaf374dfc3216b572147b3ac2ed8d1c  k2--stops--3-drill.json
```

### 2.4 The capture host — §0.3's and §3.6's reads, the room and its margin

`logs/03-host-gate.log`, whole (09:50:51 UTC):

```
Sun Dec  6 09:50:51 AM UTC 2026
1796550651
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     255736 kB
SwapTotal:       3174396 kB
SwapFree:        2428232 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8630087680
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
8
3.12.3
/usr/bin/ssh
/usr/bin/scp
/usr/bin/git
/usr/bin/gh
MainPID=441254
NRestarts=0
Id=btc-recorder.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 06:37:10 UTC

MainPID=441351
NRestarts=0
Id=btc-rewardbook.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 06:37:13 UTC

MainPID=0
NRestarts=0
Id=btc-rewardbook-archive.service
ActiveState=inactive
UnitFileState=static
ActiveEnterTimestamp=

Id=btc-rewardbook-archive.timer
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Tue 2026-11-17 16:05:49 UTC

MainPID=441261
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 06:37:10 UTC

MainPID=724256
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Sat 2026-12-05 18:39:20 UTC
disabled
exit=1
791133096	/var/lib/btc-rewardbook
831605412	/root/btc-forensics
204667028
3329
/root/.ssh/kalshi-host exit=0
1
/root/tz69-work exit=1
/root/btc-5m-twap       574a37e [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/e13af01d-1710-5b66-8fc0-a87a6577c2dd/scratchpad
total 40
drwx------  8 root root  4096 Dec  6 09:49 .
drwx------ 55 root root 12288 Dec  6 09:49 ..
drwx------  3 root root  4096 Dec  5 16:59 1025d5b9-77f5-5daa-a28e-3c219fd1f5d6
drwx------  5 root root  4096 Dec  5 18:33 20b9ac29-bc36-53d9-8588-b435ee0ad4c3
drwx------  3 root root  4096 Dec  5 18:33 33a9b221-8ea1-464e-970d-48b7c4ff08f2
drwx------  3 root root  4096 Dec  5 16:59 c561adbf-57c7-4438-8705-1efbc4db15e8
drwx------  3 root root  4096 Dec  6 09:49 df50eea8-d65b-49be-8d7d-37b464a41c49
drwx------  5 root root  4096 Dec  6 09:49 e13af01d-1710-5b66-8fc0-a87a6577c2dd
```

H1 one path; H2 `/dev/vda2`, `31612203008`, the recorder's commit `8` times in `runtime.jsonl`; H3 `3.12.3`; H4 four
paths; H5 `exit=0` and `1`; memory `261,873,664` bytes (`255736 kB`) against `134,288,000`; disk `8,630,087,680`
against `7,845,535,636` — eight checks, **8 of 8**. The six units as map §3 has them, each `NRestarts` `0` — the
recorder, the reward book and the advisor since 06:37 UTC on 2026-12-04, the guard since 18:39:20 UTC on 2026-12-05;
`telemetry-watch.service` `disabled`. **TZ-69's work tree `/root/tz69-work`: `exit=1`, absent.** The worktrees the two
map §3 registers.

**The margin at §0.3:** `avail` 8,630,087,680 less the reward book's stream files 204,667,028, less 7,300,000,000 and
445,535,636, comes to **679,885,016** bytes — below map §7 item 175's `1,000,000,000` (§6 item 10).

`logs/90-closing.log`, whole (10:28:57 UTC), with the Kalshi host's listing and the separation self-check:

```
Sun Dec  6 10:28:57 AM UTC 2026
1796552937
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     256968 kB
SwapTotal:       3174396 kB
SwapFree:        2264920 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8548249600
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
8
3.12.3
/usr/bin/ssh
/usr/bin/scp
/usr/bin/git
/usr/bin/gh
MainPID=441254
NRestarts=0
Id=btc-recorder.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 06:37:10 UTC

MainPID=441351
NRestarts=0
Id=btc-rewardbook.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 06:37:13 UTC

MainPID=0
NRestarts=0
Id=btc-rewardbook-archive.service
ActiveState=inactive
UnitFileState=static
ActiveEnterTimestamp=

Id=btc-rewardbook-archive.timer
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Tue 2026-11-17 16:05:49 UTC

MainPID=441261
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 06:37:10 UTC

MainPID=724256
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Sat 2026-12-05 18:39:20 UTC
disabled
exit=1
841445226	/var/lib/btc-rewardbook
831605412	/root/btc-forensics
254712466
3329
/root/.ssh/kalshi-host exit=0
1
/root/tz69-work exit=1
/root/btc-5m-twap       574a37e [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz64-work/wt      b4617d7 [tz-64-km1-unit]
/tmp/claude-0/-root-btc-5m-twap/e13af01d-1710-5b66-8fc0-a87a6577c2dd/scratchpad
total 32
drwx------  6 root root  4096 Dec  6 09:52 .
drwx------ 55 root root 12288 Dec  6 09:49 ..
drwx------  3 root root  4096 Dec  5 16:59 1025d5b9-77f5-5daa-a28e-3c219fd1f5d6
drwx------  3 root root  4096 Dec  5 16:59 c561adbf-57c7-4438-8705-1efbc4db15e8
drwx------  3 root root  4096 Dec  6 09:49 df50eea8-d65b-49be-8d7d-37b464a41c49
drwx------  6 root root  4096 Dec  6 10:02 e13af01d-1710-5b66-8fc0-a87a6577c2dd
--- the Kalshi host
/etc/kalshi-bot:
total 32
drwx------   3 root root 4096 Nov 30 10:40 .
drwxr-xr-x 115 root root 4096 Dec  4 06:41 ..
-rw-------   1 root root   10 Nov 29 11:50 chat-id
-rw-------   1 root root  119 Nov 28 23:43 ed25519.key
-rw-------   1 root root  113 Nov 28 23:43 ed25519.pub
-rw-------   1 root root   37 Nov 29 00:02 key-id
drwx------   2 root root 4096 Dec  6 10:09 km1
-rw-------   1 root root   47 Nov 29 11:49 telegram-token

/etc/kalshi-bot/km1:
total 28
drwx------ 2 root root 4096 Dec  6 10:09 .
drwx------ 3 root root 4096 Nov 30 10:40 ..
-rw------- 1 root root   10 Dec  6 10:09 chat-id
-rw------- 1 root root  119 Nov 30 10:20 ed25519.key
-rw------- 1 root root  113 Nov 30 10:20 ed25519.pub
-rw------- 1 root root   37 Nov 30 10:31 key-id
-rw------- 1 root root   47 Dec  6 10:06 telegram-token
MainPID=0
NRestarts=0
Id=k2-bot.service
ActiveState=failed
UnitFileState=enabled

MainPID=74995
NRestarts=0
Id=km1-bot.service
ActiveState=active
UnitFileState=enabled
--- contract 4.2 separation self-check
From https://github.com/seahomebatumi-ai/btc-5m-twap
 * [new tag]         tz-64-k2-records -> tz-64-k2-records
0
deploy/systemd/km1-bot.service
engine/km1-bot.py
research/tz64-km1-unit.py
ls-tree grep exit=1
```

**The margin at §3.6:** 8,548,249,600 − 254,712,466 − 7,300,000,000 − 445,535,636 = **548,001,498** bytes. `avail` fell
`81,838,080` bytes in the run, the reward book's stream files grew `50,045,438`, its store `50,312,130`
(`791,133,096` → `841,445,226`), this run's tree about `32.7` MB. The forensic store `3,329` files at both reads.

### 2.5 Every free-space and `MemAvailable` read, with its instant and its bound

| instant (UTC) | host | read | value | bound |
|---|---|---|---|---|
| 09:50:21 | capture | §0.0, `/var/lib` free | `8,631,468,032` | `7,845,535,636` |
| 09:50:21 | capture | §0.0, `MemAvailable` | `212,361,216` | `134,288,000` |
| 09:50:29 | capture | §0.0 again, `/var/lib` free | `8,631,304,192` | `7,845,535,636` |
| 09:50:29 | capture | §0.0 again, `MemAvailable` | `219,406,336` | `134,288,000` |
| 09:50:51 | capture | §0.3, `avail` | `8,630,087,680` | `7,845,535,636` |
| 09:50:51 | capture | §0.3, `MemAvailable` | `261,873,664` | `134,288,000` |
| 09:51:04 | Kalshi | §0.6, `/` available | `16,607,825,920` | `2,247,483,648` |
| 10:09:25 | Kalshi | `ready`, `MemAvailable` | `638,136,320` | `230,208,000` |
| 10:09:25 | Kalshi | `ready`, `/` available | `16,606,445,568` | `2,247,483,648` |
| 10:09:26 | Kalshi | `prove`, `MemAvailable` | `638,455,808` | `230,208,000` |
| 10:09:26 | Kalshi | `prove`, `/` available | `16,606,441,472` | `2,247,483,648` |
| 10:27:33 | Kalshi | G-LIVE, `MemAvailable` | `478,093,312` | printed, no bound |
| 10:28:57 | capture | §3.6, `avail` | `8,548,249,600` | printed |
| 10:28:57 | capture | §3.6, `MemAvailable` | `263,135,232` | printed |

Every read at or above its bound at its first read; none read again.

### 2.6 The self-tests and the reads of the Boss's steps

`logs/20-selftest.log`'s last lines: `SELFTEST PASS: 34 checks, 34 passed; refused by the hook: 0`. KM1's self-test,
`logs/21-unit-selftest.log` (capture host, Python 3.12.3, 09:52:13 to 09:56:49 UTC) and `51-unit-selftest.log` (Kalshi
host, Python 3.12.3, 09:52:14 to 09:56:52 UTC), their last lines:

```
[2026-12-06T09:56:49Z] SELFTEST PASS: 92 checks; peak 50802688 bytes; refused 0; lookups 0, requests 0
[2026-12-06T09:56:49Z] END selftest; peak 50802688 bytes; refused 0; lookups 0, requests 0
exit=0
```

```
[2026-12-06T09:56:52Z] SELFTEST PASS: 92 checks; peak 50724864 bytes; refused 0; lookups 0, requests 0
[2026-12-06T09:56:52Z] END selftest; peak 50724864 bytes; refused 0; lookups 0, requests 0
exit=0
```

`55-token.log` (the Kalshi host, copied), whole — B-TOKEN, run by the Boss:

```
2026-12-06T10:06:46.924939541Z
TOKEN written
```

`logs/35-token-reads.log`: 20 reads 30 s apart, 09:57:15 to 10:07:04 UTC, its last `TOKEN written`, `600 root 47`.
`logs/37-deploy-reads.log`: 21 reads of `60-deploy.log`'s last 40 lines, 10:07:25 to 10:27:51 UTC, the last ending
`B-DEPLOY END exit=0`.

---

## 3. Publication

- **Branch** `tz-64-km1-unit`, from `origin/main` at `574a37e`; **commit `b4617d7c735a0e9e13967be3fad06b145c530f44`** —
  the three files, `3 files changed, 3794 insertions(+)`, each at §0.1's SHA-256 (`logs/11-worktree.log`); pushed and read
  on `origin` (`logs/13-push.log`). **Pull request #65**, `TZ-64: KM1's unit`, open — not to be merged before the
  Architect's verdict (`logs/14-pr.log`).
- **The Release `tz-64-k2-records`**, `--target b4617d7…`, `--latest=false`: B-UPLOAD by the Executor, `exit=0` at
  10:28:35 UTC; read back `assets 17; tag tz-64-k2-records; draft false`; every asset downloaded anonymously and equal to
  its local copy (`logs/83-k2rec-download.log`, §5 V11). The Release holds K2's records; the forensic store does not (§9).
- **KM1's files on the Kalshi host**, kept: `/root/km1-bot-svc/` `0700`, its five files `0600`;
  `/etc/systemd/system/km1-bot.service` `0644`; `/etc/kalshi-bot/km1/telegram-token` and `chat-id` `0600`;
  `/var/lib/km1-bot/` `0700`; two `MemoryLow` drop-ins under `/etc/systemd/system.control/`.

`logs/11-worktree.log` and `logs/13-push.log`, whole:

```
2026-12-06T09:51:49.043951705Z
Preparing worktree (new branch 'tz-64-km1-unit')
branch 'tz-64-km1-unit' set up to track 'origin/main'.
HEAD is now at 574a37e Add files via upload
800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1  /root/tz64-work/wt/engine/km1-bot.py
eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0  /root/tz64-work/wt/research/tz64-km1-unit.py
4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6  /root/tz64-work/wt/deploy/systemd/km1-bot.service
 deploy/systemd/km1-bot.service |   32 +
 engine/km1-bot.py              | 2735 ++++++++++++++++++++++++++++++++++++++++
 research/tz64-km1-unit.py      | 1027 +++++++++++++++
 3 files changed, 3794 insertions(+)
```

```
2026-12-06T09:51:55.854854846Z
[tz-64-km1-unit b4617d7] TZ-64: KM1's unit - resting bids for the favourite on Kalshi from subaccount 1; engine/km1-bot.py, research/tz64-km1-unit.py, deploy/systemd/km1-bot.service
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 3 files changed, 3794 insertions(+)
 create mode 100644 deploy/systemd/km1-bot.service
 create mode 100644 engine/km1-bot.py
 create mode 100644 research/tz64-km1-unit.py
commit exit=0
remote: 
remote: Create a pull request for 'tz-64-km1-unit' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-64-km1-unit        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-64-km1-unit -> tz-64-km1-unit
branch 'tz-64-km1-unit' set up to track 'origin/tz-64-km1-unit'.
push exit=0
b4617d7c735a0e9e13967be3fad06b145c530f44	refs/heads/tz-64-km1-unit
b4617d7c735a0e9e13967be3fad06b145c530f44
```

`logs/82-k2rec-upload.log` and `logs/83-k2rec-download.log`, whole:

```
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-64-k2-records
exit=0
Sun Dec  6 10:28:35 AM UTC 2026
```

```
G-DOWNLOAD k2--journal--2026-11-29.jsonl equal
G-DOWNLOAD k2--journal--2026-11-30.jsonl equal
G-DOWNLOAD k2--journal--2026-12-01.jsonl equal
G-DOWNLOAD k2--journal--2026-12-02.jsonl equal
G-DOWNLOAD k2--journal--2026-12-03.jsonl equal
G-DOWNLOAD k2--journal--2026-12-04.jsonl equal
G-DOWNLOAD k2--orders.jsonl equal
G-DOWNLOAD k2--prove-1.json equal
G-DOWNLOAD k2--prove-2.json equal
G-DOWNLOAD k2-records-manifest.txt equal
G-DOWNLOAD k2--series.json equal
G-DOWNLOAD k2--service.log equal
G-DOWNLOAD k2--state.json equal
G-DOWNLOAD k2--stop.json equal
G-DOWNLOAD k2--stops--1-drill.json equal
G-DOWNLOAD k2--stops--2-UNRECONCILED.json equal
G-DOWNLOAD k2--stops--3-drill.json equal
assets 17; tag tz-64-k2-records; draft false
exit=0
```

**Contract §4.2's separation self-check** (`logs/90-closing.log`, after a fetch), verbatim:

```
$ git rev-list origin/main | grep -c b4617d7c735a0e9e13967be3fad06b145c530f44
0
$ git diff --name-only origin/main origin/tz-64-km1-unit
deploy/systemd/km1-bot.service
engine/km1-bot.py
research/tz64-km1-unit.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(nothing; grep exit=1)
```

---

## 4. Gate

**G-DEPLOY PASS** — every gate from FINGERPRINT to G-K2 after read PASS (§5): KM1 quotes the favourite from subaccount
`1`; its reading at every 100th unit is the next step.

**G-PROVE's bids:** `KXRAIN-26DEC06-EWR` `yes` at `0.92`, `KXHIGHTSEA-26DEC06-B46.5` `no` at `0.88` and
`KXTEMPCHIHS-26DEC0606-T47.99` `yes` at `0.87`, each `0.10` contract, each `live` and read resting; the cross on
`KXRAIN-26DEC06-EWR` refused, `crossed`, at its first try; the first bid cancelled by its id, `reduced_by` `0.10`, gone at
read 2 and final at read 1; **no fill** — G-FILL and G-FEE `none - no bid filled in the prove`; «Стоп» `15.6` s after the
ask, G-LEDGER at read 1 with the cash less the unit's money `0`.

**Kalshi's answer to KM1's `GET /api_keys`:** `403`, `{"code": "this_API_key_is_restricted_to_a_single_sub-account_and_cannot_access_this_endpoint", "message": "this API key is restricted to a single sub-account and cannot access this endpoint"}`
— the attestation unread, Sports, Elections and Entertainment left out (§1.2's rule).

**K2's stop, as its record holds it:** `UNRECONCILED` at 2026-12-04T04:11:49Z, "the balance 2,1194 from the unit's money
for 3 reads", `cancel_all` `204`, `resting_gone` `1`; **its reading** `UNDECIDABLE` at `400` units, the EARN figure
`−3.43329687958489…` and NO EARN's `2.60493488802519…`, read at 2026-12-03T07:00:54Z.

| gate | deciding read | result |
|---|---|---|
| FINGERPRINT | `82 of 82` frozen rows equal, twice | PASS |
| NUMBER, refs | `2 of 2`; `refs/heads/tz-64-km1-unit absent`, twice | PASS |
| H1 to H5, memory, disk | `8 of 8` | PASS |
| access, the copy | §0.6's reads; eight SHA-256 equal | PASS |
| KH | `5 of 5`, at §0.6, B-DEPLOY and §3.6 | PASS |
| G-LOGINS | `5 of 5`; acceptances 188, foreign 0; sessions 162 | PASS |
| G-SSH | `['publickey']` | PASS |
| G-STUDIO | the studio not installed, at §0.6 and B-DEPLOY step 0 | PASS |
| the branch | three files, push, PR #65 | PASS |
| SELFTEST | `34 of 34`; `92` on each host | PASS |
| B-TOKEN | `TOKEN written`, `600 root` | PASS |
| G-K2 before | code `OK`; state, stop, status and journal printed | PASS |
| find-chat | `CHAT pinned` | PASS |
| the install | ten `OK` lines; `loaded`, `disabled` | PASS |
| MEMLOW | `104857600 209715200 209715200 104857600` | PASS |
| G-READY | `6 of 6` | PASS |
| G-PROVE | G-POST, G-REST, G-CROSS, G-CANCEL, G-STOP, G-LEDGER PASS; G-FILL, G-FEE none | PASS |
| G-HOLD | `ExecMainStatus=3`, `NRestarts=0`, `failed`, its line, `lookups 0, requests 0` | PASS |
| G-UNIT | active, `NRestarts` `0`, enabled, `SERVE start: `, `memory.low` `104857600` | PASS |
| G-LIVE | active, MainPID `74995` unchanged, `NRestarts` `0`, no stop record, scans `4` | PASS |
| G-K2 after | code `OK`; K2 not running before this run | PASS |
| G-K2REC | `16 files, every count 0` | PASS |
| G-UPLOAD | `exit=0`; `assets 17; tag tz-64-k2-records; draft false` | PASS |
| G-DOWNLOAD | `17` of `17` `equal` | PASS |
| G-PRINT | `0` of each form in every log | PASS |

---

## 5. Validation

Each line below is asserted by the code that prints it, or is the shell's own exit.

### V1 — §0.0 and §0.1

`ready=1` at 09:50:21 and 09:50:29 UTC, `mkdir` `exit=0` (`logs/00-ready.log`); nine `created` lines at their SHA-256,
`exit=0` (§1). Asserted by §0.1's script.

```
first read, in the session before the work tree existed:
ready=1: second 35421 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 8631468032 bytes free on /var/lib, 7845535636 needed; MemAvailable 212361216, 134288000 needed; at 1796550621 2026-12-06T09:50:21Z
mkdir exit=0
2026-12-06T09:50:29.456219554Z
ready=1: second 35429 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 8631304192 bytes free on /var/lib, 7845535636 needed; MemAvailable 219406336, 134288000 needed; at 1796550629 2026-12-06T09:50:29Z
exit=0
```

### V2 — FINGERPRINT

`FINGERPRINT PASS: revision 2026-12-06-b; anchors 6 of 6, 4 re-derived; rows 85: frozen 82 of 82 equal, tracked 2,
reported 1` at §0.2 (`logs/02-fingerprint.log`) and §3.1 (`logs/12-fingerprint.log`), `exit=0`; asserted by
`mode_fingerprint`.

### V3 — §0.3

Eight checks, 8 of 8 (§2.4); TZ-69's tree printed, `exit=1`. The shell's reads, judged against §0.3's lines.

### V4 — NUMBER and refs

`NUMBER PASS - 2 of 2` and `refs/heads/tz-64-km1-unit absent`, at §0.5 and §3.1; asserted by `mode_number` and
`mode_refs`. `logs/05-refs.log`, whole:

```
2026-12-06T09:50:58.607717024Z
[2026-12-06T09:50:58Z] TZ-64 tz64-km1-unit.py refs , python 3.12.3
[2026-12-06T09:50:59Z] REF 574a37ed004a492ef29843371ea1453f67ac7f69	HEAD
[2026-12-06T09:50:59Z] REF 574a37ed004a492ef29843371ea1453f67ac7f69	refs/heads/main
[2026-12-06T09:50:59Z] REFS HEAD                                     1
[2026-12-06T09:50:59Z] REFS refs/heads/main                          1
[2026-12-06T09:50:59Z] REFS refs/heads/tz-*                          40
[2026-12-06T09:50:59Z] REFS refs/pull/*/head                         63
[2026-12-06T09:50:59Z] REFS refs/tags/pairbook-streams-*             59
[2026-12-06T09:50:59Z] REFS refs/tags/rewardbook-streams-*           182
[2026-12-06T09:50:59Z] REFS refs/tags/tz-01a-dataset                 1
[2026-12-06T09:50:59Z] REFS refs/tags/tz-01a-dataset^{}              1
[2026-12-06T09:50:59Z] REFS refs/tags/tz-27-pairbook-streams         1
[2026-12-06T09:50:59Z] REFS refs/tags/tz-27-pairbook-streams^{}      1
[2026-12-06T09:50:59Z] REFS refs/tags/tz-44-l0-inputs                1
[2026-12-06T09:50:59Z] REFS refs/tags/tz-45-l0-rule-w-inputs         1
[2026-12-06T09:50:59Z] REFS refs/tags/tz-56a-k0-inputs               1
[2026-12-06T09:50:59Z] REFS refs/tags/tz-57-k0-poly-inputs           1
[2026-12-06T09:50:59Z] REFS refs/tags/tz-62-km0-inputs               1
[2026-12-06T09:50:59Z] REFS refs/tags/tz-63a-k2-records              1
[2026-12-06T09:50:59Z] REFS 356 lines; refs/heads/tz-64-km1-unit absent
[2026-12-06T09:50:59Z] PEAK 20447232 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

The kinds against map §1's read of 2026-11-30, named and not blocking: heads `tz-*` `40` (`38` then, with `tz-63a`'s and
later branches since), pull heads `63` (`61`), `rewardbook-streams-*` `182` (`135`); 356 lines.

### V5 — §0.6, access and the copy

`exit=0`; the Executor's key `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`; the pinned `ED25519` key
`SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, RSA and ECDSA beside it; `root`, `work tree exit=1`, KM1's three
key files `exit=0`, its token, chat, code and record `exit=1`, the unit `not-found`, K2's code `bbc0b7ef…`, `/`
`16,607,825,920` available; the copy's `exit=0`, three `scp exit=0` and eight SHA-256 equal (§2.1). The shell's.

### V6 — KH, G-LOGINS, G-SSH, G-STUDIO

`KH PASS: 5 of 5`, `G-LOGINS PASS: 5 of 5; acceptances 188, foreign 0; sessions 162`, `G-SSH publickey alone, from
outside: PASS`, `G-STUDIO PASS: the studio is not installed - no studio-* user, unit or tree, and no Docker` — each
`exit=0` (§2.1); asserted by `mode_host`, K2's `mode_logins`, `mode_methods` and `mode_studio`.

### V7 — the branch

The three files at §0.1's SHA-256, `diff --stat` naming them alone; `b4617d7…` on `origin`; PR #65 (§3).

### V8 — the self-tests

`SELFTEST PASS: 34 checks, 34 passed` (09:52:08 UTC); `SELFTEST PASS: 92 checks` on the capture host (09:56:49 UTC,
peak `50,802,688`) and on the Kalshi host (09:56:52 UTC, peak `50,724,864`), each `refused 0`, no traceback, `exit=0`
(§2.6). Each test's count asserted by its own code.

### V9 — B-TOKEN

`TOKEN written` at 10:06:46 UTC; `600 root` (§2.6). The Boss's paste, read by the Executor's reads.

### V10 — B-DEPLOY

`G-STUDIO PASS` again; G-K2 before with K2's state, stop, `status` and journal; `CHAT pinned`; ten `OK` lines, five
staged and five installed, and the unit file `cmp` equal; `MEMLOW … 104857600 209715200 209715200 104857600`; `G-READY
PASS: 6 of 6` with its `API KEYS` and `ACCOUNT` lines; the three `PROVE` lines, the ask's line at 10:11:26 UTC, every
G-PROVE gate line, the drill's `15.6` s, `G-PROVE PASS`; `G-HOLD PASS`; `CLEARED the stop record drill`; `G-UNIT PASS`;
`G-LIVE PASS` with `4` passes and its memory line; `G-K2 PASS`; `B-DEPLOY END exit=0` (§2.2). Asserted by `b-deploy.sh`'s
`fail` path and by KM1's modes.

### V11 — K2's records, the logs, G-PRINT, the separation

`G-K2REC PASS: 16 files, every count 0` with its `K2 STOP` and `READING` lines; `records equal: 18 files`; B-UPLOAD
`exit=0`; `assets 17; tag tz-64-k2-records; draft false`; 17 `G-DOWNLOAD … equal`; the Kalshi host's logs copied, `cmp`
equal, `kh logs equal: 10 files`; G-PRINT `0` of each form; the separation self-check (§3).

`logs/80-kh-copy.log`, whole:

```
2026-12-06T10:28:44.250280235Z
tar exit=0
exit=0
kh logs equal: 10 files
```

`logs/99-selfcheck.log`, whole — G-PRINT:

```
logs/00-ready.log ipv4 0 token 0 private-key 0 uuid 0
logs/01-stage.log ipv4 0 token 0 private-key 0 uuid 0
logs/02-fingerprint.log ipv4 0 token 0 private-key 0 uuid 0
logs/03-host-gate.log ipv4 0 token 0 private-key 0 uuid -
logs/05-number.log ipv4 0 token 0 private-key 0 uuid 0
logs/05-refs.log ipv4 0 token 0 private-key 0 uuid 0
logs/06-access.log ipv4 0 token 0 private-key 0 uuid 0
logs/07-copy.log ipv4 0 token 0 private-key 0 uuid 0
logs/08-methods.log ipv4 0 token 0 private-key 0 uuid 0
logs/10-number.log ipv4 0 token 0 private-key 0 uuid 0
logs/10-refs.log ipv4 0 token 0 private-key 0 uuid 0
logs/11-worktree.log ipv4 0 token 0 private-key 0 uuid 0
logs/12-fingerprint.log ipv4 0 token 0 private-key 0 uuid 0
logs/13-push.log ipv4 0 token 0 private-key 0 uuid 0
logs/14-pr.log ipv4 0 token 0 private-key 0 uuid 0
logs/20-selftest.log ipv4 0 token 0 private-key 0 uuid 0
logs/21-unit-selftest.log ipv4 0 token 0 private-key 0 uuid 0
logs/30-scratch.log ipv4 0 token 0 private-key 0 uuid -
logs/32-reclaim-scratch.log ipv4 0 token 0 private-key 0 uuid -
logs/35-token-handover.log ipv4 0 token 0 private-key 0 uuid 0
logs/35-token-reads.log ipv4 0 token 0 private-key 0 uuid 0
logs/36-deploy-start.log ipv4 0 token 0 private-key 0 uuid 0
logs/37-deploy-reads.log ipv4 0 token 0 private-key 0 uuid 0
logs/80-kh-copy.log ipv4 0 token 0 private-key 0 uuid 0
logs/81-k2rec-copy.log ipv4 0 token 0 private-key 0 uuid 0
logs/82-k2rec-upload.log ipv4 0 token 0 private-key 0 uuid 0
logs/83-k2rec-download.log ipv4 0 token 0 private-key 0 uuid 0
logs/90-closing.log ipv4 0 token 0 private-key 0 uuid -
logs/99-selfcheck.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/40-host.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/41-logins.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/42-studio.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/51-unit-selftest.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/55-token.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/60-deploy.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/61-k2records.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/70-status.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/71-unit.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/72-host-after.log ipv4 0 token 0 private-key 0 uuid 0
```

### V12 — §9

**The Kalshi host** (`logs/95-kh-reclaim.log`, copied by `reclaim` below), whole — `tz64-deploy` read `inactive`, then the work tree removed:

```
2026-12-06T10:31:02.352673730Z
inactive
exit=1
```

Nothing of K2's or KM1's removed there.

**B-RECLAIM-SCRATCH** (§3.3, `logs/30-scratch.log` and `logs/32-reclaim-scratch.log`, §2 and below): two `earlier` session directories, `20b9ac29…` of 6 files and `33a9b221…` of 0, each `RECLAIM PASS` with nothing kept — `0 copied` — and removed, `exit=1`; three `live`, left.

**B-RECLAIM-OWN** — `S/reclaim.log`, whole: every file of the work tree but the worktree's copied into `/root/btc-forensics/` by exclusive create, each by its SHA-256 (the `R copied` lines name them); K2's records' copies, `k2-records/` and `dl/`, left to the Release `tz-64-k2-records`, every download equal; `RECLAIM PASS: 58 files considered, 58 copied`, the forensic store `3,329` → `3,387` files:

```
2026-12-06T10:34:18.745224203Z
[2026-12-06T10:34:18Z] TZ-64 tz64-km1-unit.py reclaim /root/tz64-work, python 3.12.3
[2026-12-06T10:34:18Z] reclaim: /root/tz64-work/wt skipped: no file but its HEAD's, and HEAD b4617d7c735a0e9e13967be3fad06b145c530f44 is its upstream's
[2026-12-06T10:34:18Z] reclaim: K2's records' copies held by the Release tz-64-k2-records, proved by their download - left to it
[2026-12-06T10:34:18Z] R copied cf9226b8787f3b221374ee8912b234a219157b8be93f4d344396c753b24593ef /root/btc-forensics/tz64-work--aux--assemble.py
[2026-12-06T10:34:18Z] R copied 2f3cc4d789182a16b0adbb93b1e04214095d3e86df265ff88d45f557ac9df9e6 /root/btc-forensics/tz64-work--aux--b-token-handover.txt
[2026-12-06T10:34:18Z] R copied 6f3a492a9e642cb3ef77788fb851fb02417d195f3f8d719124eb7b59640262b6 /root/btc-forensics/tz64-work--aux--fp-table.md
[2026-12-06T10:34:18Z] R copied 31a4a6251e48677f1c6cf627bf96d4745e85660fda1f1c3cb504a08838178988 /root/btc-forensics/tz64-work--aux--k2rec-local.sha
[2026-12-06T10:34:18Z] R copied 31a4a6251e48677f1c6cf627bf96d4745e85660fda1f1c3cb504a08838178988 /root/btc-forensics/tz64-work--aux--k2rec-remote.sha
[2026-12-06T10:34:18Z] R copied ab87b3e94d2fcc45ad4fef1d03ed2f8e40bea2882093b6aeb951dfdaace1f38c /root/btc-forensics/tz64-work--aux--kh-local.sha
[2026-12-06T10:34:18Z] R copied ab87b3e94d2fcc45ad4fef1d03ed2f8e40bea2882093b6aeb951dfdaace1f38c /root/btc-forensics/tz64-work--aux--kh-remote.sha
[2026-12-06T10:34:18Z] R copied 7cd9ee01ebb1a0d45cbb98e0956ba539cb4f037990245aafa09a23be45b65ab3 /root/btc-forensics/tz64-work--aux--monitor-seen.txt
[2026-12-06T10:34:18Z] R copied 28c06498cc209f7cfe422615b488f6c32c5c64f92971529abf65f9e301ccf29a /root/btc-forensics/tz64-work--aux--report-template.md
[2026-12-06T10:34:18Z] R copied 6e02ef5dd12cc99c31dd36c061ba806ab54fe5d0a879231a43e756bea1d32ce9 /root/btc-forensics/tz64-work--kh--logs--40-host.log
[2026-12-06T10:34:18Z] R copied 60efc46a85b888a8101bb8c1fa516363d02f6dffbe7014ef28b6afb4015762cc /root/btc-forensics/tz64-work--kh--logs--41-logins.log
[2026-12-06T10:34:18Z] R copied 2b352ea9b0f260871857adc83b108dcfd90d5943b0e4cfb6eef4b523d6c0165d /root/btc-forensics/tz64-work--kh--logs--42-studio.log
[2026-12-06T10:34:18Z] R copied 3f8d3ae1312903cdd91bb8096ccdb7368d39bb25595e5fa0e09dad50b3e13b1f /root/btc-forensics/tz64-work--kh--logs--51-unit-selftest.log
[2026-12-06T10:34:18Z] R copied 50fdb7e28a850d75a1e2e95724dd4b497fbece8967eef2e7a87ce34e771d98ea /root/btc-forensics/tz64-work--kh--logs--55-token.log
[2026-12-06T10:34:18Z] R copied 34dc5ecb77477af1374f7aec4af4b2359cd9d1352754a83727d070b85d944bf7 /root/btc-forensics/tz64-work--kh--logs--60-deploy.log
[2026-12-06T10:34:18Z] R copied 735e011c7062825b97cf496592aa913bb25755988bdebe9fd41f9130443eb486 /root/btc-forensics/tz64-work--kh--logs--61-k2records.log
[2026-12-06T10:34:18Z] R copied e1da91c2eeb6626d964099241b4d392637af856030ac78c7d21ba408de5eec71 /root/btc-forensics/tz64-work--kh--logs--70-status.log
[2026-12-06T10:34:18Z] R copied 36a67087a22093025f1a3554e735561b75e66db15c87824ddf851b87fd057e34 /root/btc-forensics/tz64-work--kh--logs--71-unit.log
[2026-12-06T10:34:18Z] R copied eb4b6031814d87f8daab04a4377102b4d1d49bcc1fccf7d2bf0463d3e6724383 /root/btc-forensics/tz64-work--kh--logs--72-host-after.log
[2026-12-06T10:34:18Z] R copied 777e3a3c53a4dc6fa16816743de101184bd7f29a6a8e22a9482c7959abfa838e /root/btc-forensics/tz64-work--logs--00-ready.log
[2026-12-06T10:34:18Z] R copied 6a9ec792413eef502ea81beb5ce141b17286f54126200b4af05545c11a83f2d9 /root/btc-forensics/tz64-work--logs--01-stage.log
[2026-12-06T10:34:18Z] R copied 101169ad6f6bfbc60aa4696df7caff4f3f0ecfd98118639d54b444531b3b38a3 /root/btc-forensics/tz64-work--logs--02-fingerprint.log
[2026-12-06T10:34:18Z] R copied 7370c4c63825b5ab49eea3629db98fa0ce99d232daf20d6dfb11a5d4bc526cb6 /root/btc-forensics/tz64-work--logs--03-host-gate.log
[2026-12-06T10:34:18Z] R copied fed7cc2530b4508241daa0b73facb43dc4c35296b118cf7242962a07d4a8ebab /root/btc-forensics/tz64-work--logs--05-number.log
[2026-12-06T10:34:18Z] R copied fe9bce1420af294c5551e098e4196bd6f51cc1951a96c87de2145b2148ac833f /root/btc-forensics/tz64-work--logs--05-refs.log
[2026-12-06T10:34:18Z] R copied d4f6a24cac8986e42008f204d7c59e379c36a5b3a9d8e066113f7a982fc74156 /root/btc-forensics/tz64-work--logs--06-access.log
[2026-12-06T10:34:18Z] R copied 0204b0cfe7b033b43aee95fc2c8f9e1d0bb7638dce5da60757627b3606de519f /root/btc-forensics/tz64-work--logs--07-copy.log
[2026-12-06T10:34:18Z] R copied a7c2efca1ef1d633354d59397ed78337309590613443ae12a77b4e8856b960ac /root/btc-forensics/tz64-work--logs--08-methods.log
[2026-12-06T10:34:18Z] R copied 6fb05ac12418bebbd60fc2cce013cdd09f0a24d62eebc7424722a7645ca0e5f7 /root/btc-forensics/tz64-work--logs--10-number.log
[2026-12-06T10:34:18Z] R copied 3b0c880bf8cfeb8ab2980b7d1d17fe8421eecb0e4b08b6a73ecda54bfe4d1d3b /root/btc-forensics/tz64-work--logs--10-refs.log
[2026-12-06T10:34:18Z] R copied 28981360b1c8d8b1fbf8289d52dc2b6d72a542d19b75be1fa91ceb9da5fdc190 /root/btc-forensics/tz64-work--logs--11-worktree.log
[2026-12-06T10:34:18Z] R copied 53a04d14da60d30da89099acf02f0bd83795131a34285222d010ebc28d500ff9 /root/btc-forensics/tz64-work--logs--12-fingerprint.log
[2026-12-06T10:34:18Z] R copied 73d0a8f30311101d5888e2808b0a7786afb56eca9e8048d18eeb71f4edb57068 /root/btc-forensics/tz64-work--logs--13-push.log
[2026-12-06T10:34:18Z] R copied 30aa41fd61e7305ed91ba765096ec1ec1f7b01a7fb126ff694dc32dd089930ad /root/btc-forensics/tz64-work--logs--14-pr.log
[2026-12-06T10:34:18Z] R copied 33f9d1f629b6b4307d2de8c69fcb8e41f962df478a77e66cad51cf4e05da07da /root/btc-forensics/tz64-work--logs--20-selftest.log
[2026-12-06T10:34:18Z] R copied 86e310241bce535b0382570e18b26a17c385742174f4d30afcc060fb971d31e0 /root/btc-forensics/tz64-work--logs--21-unit-selftest.log
[2026-12-06T10:34:18Z] R copied 896bb2e2036ac17b357aa36d819a192de5c875a0d64042a1f9afacf01f61ccd1 /root/btc-forensics/tz64-work--logs--30-scratch.log
[2026-12-06T10:34:18Z] R copied aa3e708c0a7436a2fb0023b6d240c58d9dd9ea5d0057f673dd43e53855a81f11 /root/btc-forensics/tz64-work--logs--32-reclaim-scratch.log
[2026-12-06T10:34:18Z] R copied 70e0343d46bf4235d476f34f22d17a3776384cd66e4975982752e8b16787c668 /root/btc-forensics/tz64-work--logs--35-token-handover.log
[2026-12-06T10:34:18Z] R copied e802582aec205fddd9fd2afee3d6153f4ec1f5c96a5a8a4035bd55f8e6aa5adc /root/btc-forensics/tz64-work--logs--35-token-reads.log
[2026-12-06T10:34:18Z] R copied c8a08c27dbaa63c2515111e8bf8b63de4ec114ba106476eba86b5ca8dd26f4a7 /root/btc-forensics/tz64-work--logs--36-deploy-start.log
[2026-12-06T10:34:18Z] R copied 0d2916601e5de335c2deea320dfa7b29cd73443fd9a63a2b2804fdc76de28412 /root/btc-forensics/tz64-work--logs--37-deploy-reads.log
[2026-12-06T10:34:18Z] R copied d0cf51eb16eddf8e1463754ae9528e50d933f616f361d33e682c411627001b00 /root/btc-forensics/tz64-work--logs--80-kh-copy.log
[2026-12-06T10:34:18Z] R copied a4771b1d8be86999acba75c6e53b4dcdd3a15b7f8f9ace23d83ef3c704cf3d76 /root/btc-forensics/tz64-work--logs--81-k2rec-copy.log
[2026-12-06T10:34:18Z] R copied d8ab1c06f3a24d9de80a46660b7854d936c9aba96ff83e521e1e15932a097463 /root/btc-forensics/tz64-work--logs--82-k2rec-upload.log
[2026-12-06T10:34:18Z] R copied 435b9b1e33340c8d9112b2c30cfa7eb2e96031caafc561feba7ba4714b6d91f7 /root/btc-forensics/tz64-work--logs--83-k2rec-download.log
[2026-12-06T10:34:18Z] R copied bd34626fd7010ab3d7e269179bcb682ff47986495114d76e80bf4a7c981c68c3 /root/btc-forensics/tz64-work--logs--90-closing.log
[2026-12-06T10:34:18Z] R copied 10250dcfbdc3061ce96055069f5069686029bda7918cfff76221c336ab9f21d9 /root/btc-forensics/tz64-work--logs--95-kh-reclaim.log
[2026-12-06T10:34:18Z] R copied 9370602b3b1c99beeb8c700c8a7eb28c646ec7adf9eeb64d661d664adac593d6 /root/btc-forensics/tz64-work--logs--99-selfcheck.log
[2026-12-06T10:34:18Z] R copied a355b4638855c099677c50f48ee6da4031a246e3e4f5e7f69ffd41ba9662f78a /root/btc-forensics/tz64-work--stage--b-deploy.sh
[2026-12-06T10:34:18Z] R copied 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 /root/btc-forensics/tz64-work--stage--deploy--systemd--km1-bot.service
[2026-12-06T10:34:18Z] R copied bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 /root/btc-forensics/tz64-work--stage--engine--k2-bot.py
[2026-12-06T10:34:18Z] R copied 800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1 /root/btc-forensics/tz64-work--stage--engine--km1-bot.py
[2026-12-06T10:34:18Z] R copied 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 /root/btc-forensics/tz64-work--stage--engine--km1-bot.service
[2026-12-06T10:34:18Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz64-work--stage--engine--tz56-k0-favourite.py
[2026-12-06T10:34:18Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz64-work--stage--engine--tz58-kalshi-host.py
[2026-12-06T10:34:18Z] R copied 6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3 /root/btc-forensics/tz64-work--stage--research--tz63a-k2-balance.py
[2026-12-06T10:34:18Z] R copied eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0 /root/btc-forensics/tz64-work--stage--research--tz64-km1-unit.py
[2026-12-06T10:34:18Z] RECLAIM PASS: 58 files considered, 58 copied, 0 already held; the forensic store 3329 -> 3387 files
[2026-12-06T10:34:18Z] PEAK 21676032 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

Then `git worktree remove`, `rm -rf /root/tz64-work`, `test -e` and `git worktree list` — `S/reclaim-after.log`, whole:

```
2026-12-06T10:34:22.478248673Z
worktree remove exit=0
exit=1
/root/btc-5m-twap       574a37e [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
3387
```

`exit=1`; the two worktrees map §3 registers. The session's own scratchpad directory is the next TZ's to reclaim.

---

## 6. What could not be implemented as written

**G-LOGINS read PASS: no key need be deleted.**

1. **Blocks run by the Boss:** B-TOKEN, its token written at 10:06:46 UTC (`55-token.log`); `/start` to KM1's bot before
   10:09:24 UTC; «Стоп» in KM1's chat, its stop record at 10:11:42 UTC. **Nothing was refused by the session's
   classifier**; every other block — B-RECLAIM-SCRATCH, B-DEPLOY, B-UPLOAD, the Kalshi host's reclaim and B-RECLAIM-OWN
   — the Executor ran.
2. **B-TOKEN was given twice.** §3.4 hands it once. At 10:02 UTC the Boss asked, in Russian, on which server to type the
   line; the Executor answered that it is the capture host, not the Kalshi host, and gave the same line again, unchanged,
   with the steps in plain words. He ran it once.
3. **Commands beyond the text, each reading and changing nothing:** `date -u` before §0.0; on the Kalshi host after the
   self-test, `grep -c Traceback` and `tail -n 3` of `51-unit-selftest.log` and `ls /tmp | grep -c km1-selftest` (`0`:
   its temporary tree removed); after B-DEPLOY ended, `grep` of `60-deploy.log` for its gate lines twice and `systemctl
   is-active tz64-deploy.service` (`inactive`); `systemctl is-active tz64-deploy.service` again in `95-kh-reclaim.log`
   before the removal; `ls` of the local `k2-records/`; `wc`, `grep` and `sed` of this run's own logs and of earlier
   reports to write this one; `git log -3` of `main`'s authors. None is in a numbered log but `95-kh-reclaim.log`'s.
4. **Additions to the logs:** `21-unit-selftest.log` ends with an `exit=0` line the session appended after §3.2's
   command; `00-ready.log` holds the first readiness line, run before the work tree existed, copied in by `echo` as §0.0
   allows; `37-deploy-reads.log` ends with the instant of the Executor's relay of the ask.
5. **Files under `aux/`** beside the comparisons §3.6 names: the handover's text, the monitor's list of lines already
   seen, the fingerprint table of §0, this report's template and its assembly script — copied into the forensic store
   with the logs (§9). B-RECLAIM-OWN's second half — `worktree remove`, `rm -rf`, `test -e`, `worktree list` — went
   into `S/reclaim-after.log`, a second file of the scratchpad beside `S/reclaim.log`, since `reclaim`'s own log was
   closed.
6. **The waits:** B-TOKEN's and B-DEPLOY's reads ran as background commands of the session as §3.4 and §3.5 ask. The
   session's background command is bounded at 2 hours; B-DEPLOY's reader carried §3.5's 3-hour bound in its own loop, and
   B-DEPLOY ended after 20 minutes. A second, local watcher read `37-deploy-reads.log` every 20 s to tell the session of
   its key lines; it made no request of either host.
7. **The relay came after the press.** G-PROVE's ask was printed at 10:11:26 UTC and sent by KM1's bot; the Boss pressed
   «Стоп» from it at 10:11:42 UTC, before the Executor's relay in the session at 10:11:53 UTC.
8. **The pull request's body** carries the session's attribution line beneath the text §3.1 gives; the commit, the
   trailer §3.1 allows. `gh pr create` printed `Warning: 1 uncommitted change` — the primary checkout's untracked
   `.claude/`, not the branch's.
9. **KM1's memory, deciding no gate:** its unit's `MemoryPeak` read `176,193,536` bytes in its first 15 minutes against
   `MemoryMax` `192M` (`201,326,592`), page cache included; the prove, run outside the unit, peaked at `180,383,744`
   bytes by its own count. A peak above the cap would have systemd restart the unit (`Restart=on-failure`, at most five
   an hour). Printed for the Architect.
10. **The capture host's margin** read `679,885,016` bytes at §0.3 and `548,001,498` at §3.6 — below map §7 item 175's
    `1,000,000,000`, under which "a TZ frees more". This TZ sets no threshold on it (§0.3) and frees nothing.
11. **`GET /api_keys` by KM1's key was refused `403`** — "this API key is restricted to a single sub-account and cannot
    access this endpoint". As §1.2 fixes, KM1 leaves Sports, Elections and Entertainment out for as long as this read
    names no end; KM1's prove bids were all `Climate and Weather`.
12. **`systemctl show` prints its properties in its own order**: §0.6's `k2-bot.service` line reads `0 0 failed`,
    MainPID, `NRestarts` and `ActiveState`.
