# TZ-71a report — KM1's second version, TZ-71 corrected: Sports back, no stop on Kalshi's lag, memory bounded — on the Kalshi host, its state and reading carried on

**Status: G-DEPLOY PASS — KM1 quotes the favourite from subaccount `1` by its second version, the attestation read from its reader:** its code
replaced byte for byte on the Kalshi host (`361887d2…`), proved over its own state — G-REPROVE PASS, three bids placed
post-only and read resting, a cross refused, one cancelled by its id, its own stop, its ledger reconciled at read 1 — and
running since 21:30:06 UTC, MainPID `202414`, `NRestarts` `0`; at G-LIVE, 900 s on, 3 passes of the scan more than at its
start and **144 bids resting**, against 7 before this run; its unit's `MemoryPeak` `74,219,520` bytes. **The
attestation's reader** installed and its timer started: G-ATTEST PASS — Kalshi answered K2's key `200`, 2 keys listed,
**the account's location attestation ends 2026-12-13T20:35:38Z** — and KM1 reads its end from the reader's record
(`attestation read 403, reader, ends 2026-12-13T20:35:38Z`). G-STOP1 (KM1's first code stopped by `systemctl`, its bids
cancelled by its own shutdown), KH, G-LOGINS 5 of 5, G-UNIT, G-LIVE and G-K2 before and after PASS; K2 stays stopped,
its record `UNRECONCILED`. **G-STUDIO, a report: `13 of 15 conditions hold`, `exit=4`** — the studio's slice held at
`400M`/`450M` against `550M`/`600M`, and Docker's root and the studio's data on `/` (§6, first). PR #66 open.

Executor: the model the TZ's header names. Run from 21:18:56 UTC to 21:51 UTC on 2026-12-06 (a Sunday), outside both
windows of the header; nothing refused by the session's classifier; the Boss had no step.

---

## 0. Fingerprint

**Map revision read:** `2026-12-07-a`, as the TZ's header requires. **Anchors**, compared by `mode_fingerprint` at
§0.2 (staged instrument, 21:19:27 UTC) and §3.1 (committed instrument, 21:20:32 UTC), `A2`, `A4`, `A5` and `A6`
re-derived from their files:

| anchor | required | read |
|---|---|---|
| `A1` — observation set | `229a944f2d51` | `229a944f2d51` |
| `A2` — collector | `6c5089330629` | `6c5089330629`, re-derived |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` | equal |
| `A4` — executor contract | `6ac6e10aeabc` | `6ac6e10aeabc`, re-derived |
| `A5` — recorder | `0f6c90451cbd` | `0f6c90451cbd`, re-derived |
| `A6` — pricer | `729f0bcdbee3` | `729f0bcdbee3`, re-derived |

`FINGERPRINT PASS: revision 2026-12-07-a; anchors 6 of 6, 4 re-derived; rows 88: frozen 85 of 85 equal, tracked 2,
reported 1` — both runs. The table below is the §3.1 run's (`logs/12-fingerprint.log`), every row of map §0's table in
its order, in the primary checkout `/root/btc-5m-twap` at `3176361` — `engine/km1-bot.py`'s `frozen` row read from the
primary checkout, at TZ-64's `800d956c…`, not the worktree's:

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
| `engine/km1-bot.py` | 2,735 | 151,800 | frozen equal | `800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1` |
| `research/tz64-km1-unit.py` | 1,027 | 57,219 | frozen equal | `eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0` |
| `deploy/systemd/km1-bot.service` | 32 | 1,329 | frozen equal | `4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6` |
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | frozen equal | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` |
| `advisor/adv3.py` | 895 | 51,834 | frozen equal | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | frozen equal | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` |
| `advisor/selftest-adv3.py` | 256 | 19,111 | frozen equal | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` |
| `.gitignore` | 5 | 252 | tracked | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` |
| `SYSTEM-MAP.md` | 1,248 | 361,166 | reported | `8933cab297668b0d52301a6df3e3405b6118ec886f252d3956647748f6d1b183` |

---

## 1. Input

- **The specification** `CryptoTZ/TZ-71a-km1-v2.md` (6,151 lines, 394,707 bytes, `59938429…`) and **the map**
  `SYSTEM-MAP.md` (1,248 lines, 361,166 bytes, `8933cab2…`), from `main` at `3176361` after contract §1's pull
  (`1f1e265..3176361`, the Boss's upload of both, two commits). Read in full: the TZ's text, §0 to §10, and its
  Appendix F; of Appendices A, B and E the parts this run's gates name — the stage's hashes, not the Executor's reading,
  carry their bytes. Of the map: §0, §1, §3, §5's row KM1, §6's named rows, §7's named items — 233, 238 and 240 and
  241 among them, read whole — and §9's rows O7, O9 and O14. TZ-64's text and report and TZ-71's report, where this TZ
  cites them.
- **The stage**, §0.1's script run unchanged (`logs/01-stage.log`): twelve files, `945,163` bytes, each at §0.1's
  lines, bytes and SHA-256 — the six appendices extracted from the TZ and the six files copied from the checkout:

```
Sun Dec  6 09:19:21 PM UTC 2026
/root/tz71a-work/stage/attest/kalshi-attest.py 409 18997 2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1 created
/root/tz71a-work/stage/attest/kalshi-attest.service 24 1069 068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642 created
/root/tz71a-work/stage/attest/kalshi-attest.timer 14 447 64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367 created
/root/tz71a-work/stage/attest/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 created
/root/tz71a-work/stage/b-deploy.sh 259 14845 2b3f00a206603dc786a24c5cb5941f431a9007490e0f8ae1d6f430dad15fc8a0 created
/root/tz71a-work/stage/engine/k2-bot.py 3012 160168 bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 created
/root/tz71a-work/stage/engine/km1-bot.py 3237 183942 361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24 created
/root/tz71a-work/stage/engine/km1-bot.service 32 1329 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 created
/root/tz71a-work/stage/engine/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db created
/root/tz71a-work/stage/engine/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 created
/root/tz71a-work/stage/research/tz71a-km1-v2.py 1046 58211 eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110 created
/root/tz71a-work/stage/v1/km1-bot.py 2735 151800 800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1 created
exit=0
```

- **The Kalshi host's own records, read and nothing else:** KM1's state, orders, journal and prove records by KM1's own
  modes (`status`, `reprove`, `unit`); K2's tree by the shell reads §2 names — the existence of its key files and stop
  record, its unit's state, its code's SHA-256 and its stop record's reason — and K2's key by the reader's `read`
  alone, never printed; the journal and wtmp by K2's `logins`; the studio's install by the instrument's `studio`.
- **Nothing was re-collected.** No dataset is read or produced by this TZ; the venue's answers are KM1's and the
  reader's own requests.

---

## 2. Measurements

### 2.1 The Kalshi host — its access, its identity, its logins and the studio, before anything of this TZ's was installed

`logs/06-access.log`, whole — `R true` `exit=0`; the Executor's key; the pinned `ED25519` host key, RSA and ECDSA beside
it; `root`, the work tree absent, KM1's five files and K2's three key files present, the reader absent and `not-found`;
KM1 `MainPID 74995`, `NRestarts 0`, `active`, `enabled`, at `800d956c…`, with no stop record; K2 at `bbc0b7ef…`,
`failed`, its stop record standing; `14,065,610,752` bytes available on `/`:

```
Sun Dec  6 09:19:49 PM UTC 2026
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
km1 telegram-token exit=0
km1 chat-id exit=0
k2 key key-id exit=0
k2 key ed25519.key exit=0
k2 key ed25519.pub exit=0
reader code exit=1
reader record exit=1
not-found
74995 0 active enabled 
800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1  /root/km1-bot-svc/km1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  /root/k2-bot-svc/k2-bot.py
KM1 stop record exit=1
failed
K2 stop record exit=0
      Avail
14065610752
```

`logs/07-copy.log`, whole — `exit=0`, two `scp exit=0`, the twelve SHA-256 equal to §0.1's, the four line and byte
counts equal:

```
Sun Dec  6 09:19:56 PM UTC 2026
exit=0
scp exit=0
scp exit=0
361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24  engine/km1-bot.py
bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906  engine/k2-bot.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  engine/tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  engine/tz58-kalshi-host.py
4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6  engine/km1-bot.service
2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1  attest/kalshi-attest.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  attest/tz58-kalshi-host.py
068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642  attest/kalshi-attest.service
64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367  attest/kalshi-attest.timer
800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1  v1/km1-bot.py
eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110  research/tz71a-km1-v2.py
2b3f00a206603dc786a24c5cb5941f431a9007490e0f8ae1d6f430dad15fc8a0  b-deploy.sh
  3237 183942 engine/km1-bot.py
   409  18997 attest/kalshi-attest.py
   259  14845 b-deploy.sh
  1046  58211 research/tz71a-km1-v2.py
  4951 275995 total
```

`40-host.log` (KH), whole:

```
2026-12-06T21:20:09.373837724Z
[2026-12-06T21:20:09Z] KM1 km1-bot.py host, python 3.12.3
[2026-12-06T21:20:09Z] KH1 Ubuntu 24.04 PASS
[2026-12-06T21:20:09Z] KH2 Python 3.12 PASS
[2026-12-06T21:20:09Z] KH3 not the capture host PASS
[2026-12-06T21:20:09Z] KH4 not the live host in Sofia PASS
[2026-12-06T21:20:09Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-06T21:20:09Z] KH PASS: 5 of 5
[2026-12-06T21:20:09Z] END host; peak 52682752 bytes; refused 0; lookups 0, requests 0
exit=0
```

`41-logins.log` (G-LOGINS), whole — `G-LOGINS PASS: 5 of 5; acceptances 283, foreign 0; sessions 177`:

```
2026-12-06T21:20:12.850413917Z
[2026-12-06T21:20:13Z] K2 k2-bot.py logins, python 3.12.3
[2026-12-06T21:20:14Z] LOGINS booted 2026-11-28T13:23:40Z; the journal's first entry 2026-11-28T13:23:46Z; 82611 lines
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T15:07:03Z password for root from the Boss's own login's address
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:41:01Z password for root from the capture host
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:41:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:41:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:41:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:41:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:41:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:41:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:42:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:42:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:42:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:42:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:43:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:43:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:43:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:43:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-28T23:43:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T00:02:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T00:02:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T00:02:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T00:02:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T00:03:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T00:03:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T00:03:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T00:03:11Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T00:03:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T10:10:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T10:10:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T10:10:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T10:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T10:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T10:10:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T10:10:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T10:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T10:11:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T10:11:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T10:11:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:10:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:10:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:10:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:10:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:11:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:11:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:11:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:42:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:42:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:42:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:42:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:42:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:42:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:42:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:42:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:42:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:43:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:46:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:47:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:48:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:48:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:49:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:49:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:49:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:49:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:50:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:50:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:50:50Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:50:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:51:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:51:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:51:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:53:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:54:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:55:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:56:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:57:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:58:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T11:59:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:00:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:01:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:02:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:03:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:03:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:04:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:05:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:06:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:07:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:08:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:08:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:08:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:08:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:08:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:08:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-29T12:09:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:14:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:14:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:14:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:14:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:14:30Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:14:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:14:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:14:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:15:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:16:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:20:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:20:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:31:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:31:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:32:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:33:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:34:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:35:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:36:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:37:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:38:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:38:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:39:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:39:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:40:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:40:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:41:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:41:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:44:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:44:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:44:53Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:44:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:45:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T10:45:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T11:57:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T11:57:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T11:58:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T11:58:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T11:58:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T11:58:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T11:58:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T11:58:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T11:59:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T11:59:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:03:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:04:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:04:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:04:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:05:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:05:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:06:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:07:40Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:08:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:09:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:10:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:11:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:12:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:13:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:14:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:16:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:17:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:18:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:19:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:20:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:21:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:21:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:21:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:21:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:21:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:21:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:22:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:22:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:22:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:22:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:22:24Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:22:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-11-30T12:24:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-04T16:56:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:51:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:51:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:51:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:51:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:51:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:51:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:51:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:51:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:51:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:51:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:52:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:52:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:56:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:57:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:57:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:58:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:58:47Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:59:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T09:59:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:00:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:00:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:01:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:01:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:02:24Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:02:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:03:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:03:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:04:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:05:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:05:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:06:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:06:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:06:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:07:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:07:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:07:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:08:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:09:27Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:10:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:11:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:12:30Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:12:54Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:13:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:14:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:15:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:16:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:17:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:18:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:19:40Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:20:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:21:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:22:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:23:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:24:47Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:25:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:26:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:27:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:27:56Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:28:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:28:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:28:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:28:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:28:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:28:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:28:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:28:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:28:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:31:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T10:58:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T11:46:50Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T13:07:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T13:16:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T13:40:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T14:30:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T14:35:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T14:45:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T14:59:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T14:59:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T15:54:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T16:21:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T17:00:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:28:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:28:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:28:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:28:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:28:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:28:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:28:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:28:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:28:48Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:29:25Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:29:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:29:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:29:59Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:29:59Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T19:40:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T21:19:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T21:19:50Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T21:19:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T21:19:57Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T21:20:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T21:20:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T21:20:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] ACCEPTED 2026-12-06T21:20:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-12-06T21:20:14Z] BOSS LOGIN at 2026-11-28T15:07:03Z: one, from an address not the capture host's
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T19:40:17Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T17:00:13Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T16:21:32Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T15:54:22Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T14:59:22Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T14:59:08Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T14:45:03Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T14:35:30Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T14:30:04Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T13:40:38Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T13:16:38Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T13:07:36Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T11:46:51Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T10:58:57Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-06T10:06:46Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-12-04T16:56:10Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-11-29T11:49:15Z: the capture host
[2026-12-06T21:20:14Z] SESSION root on pts/0 at 2026-11-28T15:07:04Z: the Boss's own login
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:47Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:36Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:35Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:30Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:29Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:23Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:14Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:13Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:51Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:49Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:48Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:17Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-12-06T21:20:14Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:10Z: before this boot
[2026-12-06T21:20:14Z] ACCOUNT linuxuser can log in; authorized keys none
[2026-12-06T21:20:14Z] ACCOUNT root can log in; authorized keys ['SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II']
[2026-12-06T21:20:14Z] L1 the journal holds this boot from its first minute PASS
[2026-12-06T21:20:14Z] L2 every acceptance root's from the capture host, by the Executor's key or B-ACCESS's password, or the Boss's own at 15:07:03 PASS
[2026-12-06T21:20:14Z] L3 wtmp read, every network session of this boot from the capture host or the Boss's own login PASS
[2026-12-06T21:20:14Z] L4 root's one authorized key the Executor's PASS
[2026-12-06T21:20:14Z] L5 no other account holds a key PASS
[2026-12-06T21:20:14Z] G-LOGINS PASS: 5 of 5; acceptances 283, foreign 0; sessions 177
[2026-12-06T21:20:14Z] END logins; peak 46039040 bytes; refused 0; lookups 0, requests 0
exit=0
```

`42-studio.log` (G-STUDIO at §0.6), whole — **`G-STUDIO FAIL: 13 of 15 conditions hold`, `exit=4`, a report** (§6
names the two conditions first):

```
2026-12-06T21:20:17.737963820Z
[2026-12-06T21:20:17Z] TZ-71a tz71a-km1-v2.py studio , python 3.12.3
[2026-12-06T21:20:18Z] STUDIO installed True: studio-* users 7; units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']; trees ['/srv/studio', '/etc/studio', '/var/lib/studio', '/usr/local/libexec/studio']; Docker True
[2026-12-06T21:20:18Z] STUDIO FAIL (1) studio-app.slice's limits: MemoryHigh=419430400 MemoryMax=471859200 MemorySwapMax=1610612736 CPUWeight=20 IOWeight=20
[2026-12-06T21:20:18Z] STUDIO PASS (1) Docker and containerd in it: containerd.service=studio-app.slice docker.service=studio-app.slice
[2026-12-06T21:20:18Z] STUDIO FAIL (2) Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio
[2026-12-06T21:20:18Z] STUDIO PASS (2) / keeps 6 GB: 14064529408 bytes available
[2026-12-06T21:20:18Z] STUDIO PASS (4) no studio-* user in docker: docker: 
[2026-12-06T21:20:18Z] STUDIO PASS (4) Docker's socket root:docker 0660: [432, 0, 'docker']
[2026-12-06T21:20:18Z] STUDIO PASS (4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount outside the studio's paths: 3 containers
[2026-12-06T21:20:18Z] STUDIO PASS (4) one container published, on 80 and 443 alone: studio-caddy-1:[80, 443]
[2026-12-06T21:20:18Z] STUDIO PASS (4) listening beyond loopback: 22, 80 and 443 alone: ports [22, 80, 443]
[2026-12-06T21:20:18Z] STUDIO PASS (5) studio-* users: system, nologin, no SSH key, no sudo: users 7; breaching []; sudoers naming them []
[2026-12-06T21:20:18Z] STUDIO PASS (6) no apt upgrade since 2026-11-28: 35 commands, upgrades []
[2026-12-06T21:20:18Z] STUDIO PASS (6) nothing pip-installed into the system Python: 0 entries []
[2026-12-06T21:20:18Z] STUDIO PASS (7) our drop-ins and K2's unit file byte for byte: 00-btc-5m-twap.conf equal zz-btc-5m-twap-limits.conf equal zz-btc-5m-twap-swap.conf equal k2-bot.service equal
[2026-12-06T21:20:18Z] STUDIO PASS (7) the swap and vm.swappiness: ['/swapfile', 2516582400, True] swappiness 10
[2026-12-06T21:20:18Z] STUDIO PASS (7) time synchronized, the automatic reboot unset: synchronized True, automatic reboot []
[2026-12-06T21:20:18Z] STUDIO read, not judged: boot 2026-11-28T13:23:40Z; uninstall []; the studio's units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']
[2026-12-06T21:20:18Z] G-STUDIO FAIL: 13 of 15 conditions hold - reported to the Boss, not a gate of this run (TZ-71a section 1)
[2026-12-06T21:20:18Z] PEAK 21495808 bytes; refused by the hook 0; lookups 0, requests 0; exit 4
exit=4
```

`72-host-after.log` (KH after, §3.5), whole:

```
2026-12-06T21:45:27.106173575Z
[2026-12-06T21:45:27Z] KM1 km1-bot.py host, python 3.12.3
[2026-12-06T21:45:27Z] KH1 Ubuntu 24.04 PASS
[2026-12-06T21:45:27Z] KH2 Python 3.12 PASS
[2026-12-06T21:45:27Z] KH3 not the capture host PASS
[2026-12-06T21:45:27Z] KH4 not the live host in Sofia PASS
[2026-12-06T21:45:27Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-06T21:45:27Z] KH PASS: 5 of 5
[2026-12-06T21:45:27Z] END host; peak 52682752 bytes; refused 0; lookups 0, requests 0
exit=0
```

### 2.2 KM1 and the reader — B-DEPLOY, `60-deploy.log` whole (the Kalshi host, copied)

Started by the Executor's line at 21:27:45 UTC (`logs/36-deploy-start.log`: `Running as unit: tz71a-deploy.service`,
its invocation ID `39e338ca…`, `exit=0`); read by the session's background command every 60 s into
`logs/37-deploy-reads.log` until its last line read `B-DEPLOY END exit=0` (§6).

```
2026-12-06T21:27:45.699Z B-DEPLOY BEGIN pid 201319
[2026-12-06T21:27:45Z] KM1 km1-bot.py host, python 3.12.3
[2026-12-06T21:27:46Z] KH1 Ubuntu 24.04 PASS
[2026-12-06T21:27:46Z] KH2 Python 3.12 PASS
[2026-12-06T21:27:46Z] KH3 not the capture host PASS
[2026-12-06T21:27:46Z] KH4 not the live host in Sofia PASS
[2026-12-06T21:27:46Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot/km1 present PASS
[2026-12-06T21:27:46Z] KH PASS: 5 of 5
[2026-12-06T21:27:46Z] END host; peak 52563968 bytes; refused 0; lookups 0, requests 0
[2026-12-06T21:27:46Z] TZ-71a tz71a-km1-v2.py studio , python 3.12.3
[2026-12-06T21:27:46Z] STUDIO installed True: studio-* users 7; units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']; trees ['/srv/studio', '/etc/studio', '/var/lib/studio', '/usr/local/libexec/studio']; Docker True
[2026-12-06T21:27:46Z] STUDIO FAIL (1) studio-app.slice's limits: MemoryHigh=419430400 MemoryMax=471859200 MemorySwapMax=1610612736 CPUWeight=20 IOWeight=20
[2026-12-06T21:27:46Z] STUDIO PASS (1) Docker and containerd in it: containerd.service=studio-app.slice docker.service=studio-app.slice
[2026-12-06T21:27:46Z] STUDIO FAIL (2) Docker's root and the studio's data off /: /srv/studio/docker /var/lib/studio
[2026-12-06T21:27:46Z] STUDIO PASS (2) / keeps 6 GB: 14064492544 bytes available
[2026-12-06T21:27:46Z] STUDIO PASS (4) no studio-* user in docker: docker: 
[2026-12-06T21:27:46Z] STUDIO PASS (4) Docker's socket root:docker 0660: [432, 0, 'docker']
[2026-12-06T21:27:46Z] STUDIO PASS (4) containers: none privileged or in the host's namespaces, each with no-new-privileges, no mount outside the studio's paths: 3 containers
[2026-12-06T21:27:46Z] STUDIO PASS (4) one container published, on 80 and 443 alone: studio-caddy-1:[80, 443]
[2026-12-06T21:27:46Z] STUDIO PASS (4) listening beyond loopback: 22, 80 and 443 alone: ports [22, 80, 443]
[2026-12-06T21:27:46Z] STUDIO PASS (5) studio-* users: system, nologin, no SSH key, no sudo: users 7; breaching []; sudoers naming them []
[2026-12-06T21:27:46Z] STUDIO PASS (6) no apt upgrade since 2026-11-28: 35 commands, upgrades []
[2026-12-06T21:27:46Z] STUDIO PASS (6) nothing pip-installed into the system Python: 0 entries []
[2026-12-06T21:27:46Z] STUDIO PASS (7) our drop-ins and K2's unit file byte for byte: 00-btc-5m-twap.conf equal zz-btc-5m-twap-limits.conf equal zz-btc-5m-twap-swap.conf equal k2-bot.service equal
[2026-12-06T21:27:46Z] STUDIO PASS (7) the swap and vm.swappiness: ['/swapfile', 2516582400, True] swappiness 10
[2026-12-06T21:27:46Z] STUDIO PASS (7) time synchronized, the automatic reboot unset: synchronized True, automatic reboot []
[2026-12-06T21:27:46Z] STUDIO read, not judged: boot 2026-11-28T13:23:40Z; uninstall []; the studio's units ['studio-agent@.service', 'studio-app.slice', 'studio-bot.service', 'studio-deploy.service', 'studio-deploy.timer', 'studio-job@.service', 'studio-peaks.service', 'studio-peaks.timer', 'studio-weekly-usage.service', 'studio-weekly-usage.timer', 'studio-worker.service']
[2026-12-06T21:27:46Z] G-STUDIO FAIL: 13 of 15 conditions hold - reported to the Boss, not a gate of this run (TZ-71a section 1)
[2026-12-06T21:27:46Z] PEAK 21495808 bytes; refused by the hook 0; lookups 0, requests 0; exit 4
2026-12-06T21:27:46.589Z B-DEPLOY G-STUDIO read: a condition fails - reported, not a gate of this run
/root/k2-bot-svc/k2-bot.py: OK
2026-12-06T21:27:46.646Z B-DEPLOY G-K2 before: failed, MainPID 0, its stop record: UNRECONCILED
2026-12-06T21:27:46.663Z B-DEPLOY KM1 before: MainPID=74995 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-12-06T21:27:46Z] KM1 km1-bot.py status, python 3.12.3
[2026-12-06T21:27:47Z] STATUS started 2026-12-06T10:09:27Z; b0 50; ceiling 50; orders {'closed': 1281, 'crossed': 1, 'live': 7}; keys {'owned': 53, 'free': 23, 'occupied': 7}; scans 136; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; attestation read 403; stop None
[2026-12-06T21:27:47Z] END status; peak 49831936 bytes; refused 0; lookups 0, requests 0
2026-12-06T21:27:47.120Z B-DEPLOY KM1 before: running
km1-bot.py: OK
km1-bot.py: OK
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
km1-bot.service: OK
km1-bot.py: OK
kalshi-attest.py: OK
tz58-kalshi-host.py: OK
kalshi-attest.service: OK
kalshi-attest.timer: OK
kalshi-attest.py: OK
tz58-kalshi-host.py: OK
kalshi-attest.service: OK
kalshi-attest.timer: OK
Created symlink /etc/systemd/system/timers.target.wants/kalshi-attest.timer → /etc/systemd/system/kalshi-attest.timer.
2026-12-06T21:27:48.431Z B-DEPLOY the reader's timer started: Result=success ActiveState=active SubState=waiting UnitFileState=enabled its first read 30 s after; read up to 180 s
2026-12-06T21:28:23.502Z B-DEPLOY G-ATTEST read: the service Result=success NRestarts=0 ExecMainStatus=0 ActiveState=inactive SubState=dead UnitFileState=static the timer Result=success ActiveState=active SubState=waiting UnitFileState=enabled 
[2026-12-06T21:28:20Z] ATTEST kalshi-attest.py read, python 3.12.3
[2026-12-06T21:28:20Z] ATTEST GET /api_keys by K2's key: status 200, 2 key(s) listed; the account's attestation ends 2026-12-13T20:35:38Z
[2026-12-06T21:28:20Z] END read; peak 34951168 bytes; refused 0; lookups 1, requests 1
2026-12-06T21:28:23.544Z B-DEPLOY G-ATTEST the record: http 200, keys 2, the attestation 2026-12-13T20:35:38Z, written 2026-12-06T21:28:20Z
2026-12-06T21:28:23.558Z B-DEPLOY G-ATTEST PASS: the first read the timer fired, Kalshi answering K2's key 200
2026-12-06T21:28:53.795Z B-DEPLOY KM1 stopped, exit=0: MainPID=0 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=inactive SubState=dead UnitFileState=enabled 
2026-12-06T21:28:53.804Z B-DEPLOY G-STOP1 its last term event: {"cancel_all":204,"k":"term","resting_gone":3,"t":1796592533.206}
2026-12-06T21:28:53.820Z B-DEPLOY G-STOP1 PASS: its bids cancelled and read gone by its own shutdown; its passes of the scan 136
km1-bot.py: OK
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
km1-bot.service: OK
total 588
drwx------ 2 root root   4096 Dec  6 21:28 .
drwx------ 9 root root   4096 Dec  6 21:27 ..
-rw------- 1 root root 160168 Dec  6 10:09 k2-bot.py
-rw------- 1 root root 183942 Dec  6 21:28 km1-bot.py
-rw------- 1 root root   1329 Dec  6 10:09 km1-bot.service
-rw------- 1 root root 116543 Dec  6 10:09 tz56-k0-favourite.py
-rw------- 1 root root 118906 Dec  6 10:09 tz58-kalshi-host.py
2026-12-06T21:28:53.832Z B-DEPLOY G-REPROVE: the order path by KM1's own code - at most three bids placed and read resting, a cross refused, one cancelled - its own stop, its ledger
[2026-12-06T21:28:53Z] KM1 km1-bot.py reprove, python 3.12.3
[2026-12-06T21:28:54Z] MemAvailable read 1: 353603584 bytes, floor 230208000
[2026-12-06T21:28:54Z] available on /: 14064304128 bytes, floor 2247483648
[2026-12-06T21:28:55Z] Q1 the exchange trading PASS
[2026-12-06T21:28:55Z] Q2 this key restricted to subaccount 1: Kalshi's listing of subaccount balances holds its rows alone PASS
[2026-12-06T21:28:55Z] Q3 the unit's state: its start, B0 and ceiling PASS
[2026-12-06T21:28:55Z] Q4 a prove of an earlier code of KM1's read PASS PASS
[2026-12-06T21:28:55Z] Q5 no stop record stands PASS
[2026-12-06T21:28:55Z] Q6 the bot answers, its chat pinned PASS
[2026-12-06T21:28:55Z] G-REPROVE Q PASS: 6 of 6
[2026-12-06T21:29:59Z] PROVE bid on KXUST10AD-26DEC07-T5.11 no at 93/100: live
[2026-12-06T21:29:59Z] PROVE bid on KXTRUMPAPPROVE-26DEC07-E38.6 no at 23/25: live
[2026-12-06T21:29:59Z] PROVE bid on KXTOPUSAGEAI-26NOV30-GOOG no at 47/50: live
[2026-12-06T21:30:06Z] G-POST PASS
[2026-12-06T21:30:06Z] G-REST PASS
[2026-12-06T21:30:06Z] G-CROSS PASS
[2026-12-06T21:30:06Z] G-CANCEL PASS
[2026-12-06T21:30:06Z] G-STOP PASS
[2026-12-06T21:30:06Z] G-LEDGER PASS
[2026-12-06T21:30:06Z] REPROVE record prove-2.json: prior ['800d956cd7f8']; bids [{'ticker': 'KXUST10AD-26DEC07-T5.11', 'side': 'no', 'price': '93/100', 'count': '1/10', 'status': 'live', 'series': 'KXUST10AD', 'category': 'Financials'}, {'ticker': 'KXTRUMPAPPROVE-26DEC07-E38.6', 'side': 'no', 'price': '23/25', 'count': '1/10', 'status': 'live', 'series': 'KXTRUMPAPPROVE', 'category': 'Politics'}, {'ticker': 'KXTOPUSAGEAI-26NOV30-GOOG', 'side': 'no', 'price': '47/50', 'count': '1/10', 'status': 'live', 'series': 'KXTOPUSAGEAI', 'category': 'Science and Technology'}]; cross ['crossed']; cancel {'reduced': '1/10', 'gone_reads': 3, 'final_reads': 1}; final reads 1, the cash less the unit's money 0; ledger {'orders': 1271, 'pruned': 22, 'fills': 53, 'settlements': 5, 'at_risk': '4419/1000'}
[2026-12-06T21:30:06Z] G-REPROVE PASS
[2026-12-06T21:30:06Z] END reprove; peak 86097920 bytes; refused 0; lookups 2, requests 281
[2026-12-06T21:30:06Z] KM1 km1-bot.py clear-stop, python 3.12.3
[2026-12-06T21:30:06Z] CLEARED the stop record reprove into /var/lib/km1-bot/stops/2-reprove.json; the chat read past 0 update(s)
[2026-12-06T21:30:06Z] END clear-stop; peak 52572160 bytes; refused 0; lookups 1, requests 1
2026-12-06T21:30:06.882Z B-DEPLOY started; read in 60 s
2026-12-06T21:31:06.910Z B-DEPLOY G-UNIT read: MainPID=202414 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-12-06T21:31:07Z] KM1 km1-bot.py unit start, python 3.12.3
[2026-12-06T21:31:07Z] UNIT start MainPID=202414 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=72716288 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Sun 2026-12-06 21:30:06 UTC
[2026-12-06T21:31:07Z] UNIT FILE /etc/systemd/system/km1-bot.service byte for byte the service's copy: True
[2026-12-06T21:31:07Z] END unit; peak 52695040 bytes; refused 0; lookups 0, requests 0
[2026-12-06T21:31:07Z] KM1 km1-bot.py status, python 3.12.3
[2026-12-06T21:31:07Z] STATUS started 2026-12-06T10:09:27Z; b0 50; ceiling 50; orders {'closed': 1291, 'crossed': 2, 'live': 3, 'sent': 1}; keys {'owned': 53, 'free': 26, 'occupied': 4}; scans 137; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; attestation read 403, None, ends None; hold None; stop None
[2026-12-06T21:31:07Z] END status; peak 52723712 bytes; refused 0; lookups 0, requests 0
2026-12-06T21:31:07.618Z B-DEPLOY G-UNIT PASS
2026-12-06T21:31:07.651Z B-DEPLOY G-LIVE read in 839 s
2026-12-06T21:45:06.667Z B-DEPLOY G-LIVE read: MainPID=202414 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-12-06T21:45:06Z] KM1 km1-bot.py unit live, python 3.12.3
[2026-12-06T21:45:06Z] UNIT live MainPID=202414 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=74219520 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Sun 2026-12-06 21:30:06 UTC
[2026-12-06T21:45:06Z] UNIT FILE /etc/systemd/system/km1-bot.service byte for byte the service's copy: True
[2026-12-06T21:45:06Z] END unit; peak 52682752 bytes; refused 0; lookups 0, requests 0
[2026-12-06T21:45:07Z] KM1 km1-bot.py status, python 3.12.3
[2026-12-06T21:45:07Z] STATUS started 2026-12-06T10:09:27Z; b0 50; ceiling 50; orders {'closed': 1745, 'crossed': 8, 'live': 144}; keys {'free': 70, 'occupied': 144, 'owned': 72}; scans 140; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; attestation read 403, reader, ends 2026-12-13T20:35:38Z; hold None; stop None
[2026-12-06T21:45:07Z] END status; peak 52592640 bytes; refused 0; lookups 0, requests 0
2026-12-06T21:45:07.394Z B-DEPLOY G-LIVE the unit's passes of the scan: 140, 137 at its start
2026-12-06T21:45:07.414Z B-DEPLOY G-LIVE memory: MemAvailable 334155776; KM1 69754880 now, 74219520 at its peak; its anon 68759552; system.slice 232296448; the studio 396906496
2026-12-06T21:45:07.449Z B-DEPLOY G-LIVE PASS
/root/k2-bot-svc/k2-bot.py: OK
2026-12-06T21:45:07.499Z B-DEPLOY G-K2 PASS: K2 stopped as before, its stop record UNRECONCILED
2026-12-06T21:45:07.510Z B-DEPLOY the reader's timer: Result=success ActiveState=active SubState=waiting UnitFileState=enabled 
2026-12-06T21:45:07.512Z B-DEPLOY END exit=0
```

`70-status.log` (§3.5), whole:

```
2026-12-06T21:45:24.904418266Z
[2026-12-06T21:45:25Z] KM1 km1-bot.py status, python 3.12.3
[2026-12-06T21:45:25Z] STATUS started 2026-12-06T10:09:27Z; b0 50; ceiling 50; orders {'closed': 1748, 'crossed': 8, 'live': 143}; keys {'free': 71, 'owned': 72, 'occupied': 143}; scans 140; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; attestation read 403, reader, ends 2026-12-13T20:35:38Z; hold None; stop None
[2026-12-06T21:45:25Z] END status; peak 52699136 bytes; refused 0; lookups 0, requests 0
exit=0
```

`71-unit.log` (§3.5), whole:

```
2026-12-06T21:45:26.049083224Z
[2026-12-06T21:45:26Z] KM1 km1-bot.py unit closing, python 3.12.3
[2026-12-06T21:45:26Z] UNIT closing MainPID=202414 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=74559488 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Sun 2026-12-06 21:30:06 UTC
[2026-12-06T21:45:26Z] UNIT FILE /etc/systemd/system/km1-bot.service byte for byte the service's copy: True
[2026-12-06T21:45:26Z] END unit; peak 52715520 bytes; refused 0; lookups 0, requests 0
exit=0
```

### 2.3 The self-tests

| self-test | host | its line | peak, bytes | wall clock |
|---|---|---|---|---|
| the instrument, staged, §0.1 | capture | `SELFTEST PASS: 36 checks, 36 passed; refused by the hook: 0` | 20,578,304 | under 1 s |
| the instrument, committed, §3.2 | capture | `SELFTEST PASS: 36 checks, 36 passed; refused by the hook: 0` | 20,840,448 | under 1 s |
| KM1's, from the stage | capture, Python 3.12.3 | `SELFTEST PASS: 113 checks` | 65,363,968 | 21:20:58 → 21:27:22, 384 s |
| the reader's, from the stage | capture | `SELFTEST PASS: 10 checks` | 34,877,440 | under 1 s |
| KM1's, in a `MemoryMax=192M` scope | Kalshi, Python 3.12.3 | `SELFTEST PASS: 113 checks` | 79,151,104 | 21:21:00 → 21:27:28, 388 s |
| the reader's, in a `MemoryMax=192M` scope | Kalshi | `SELFTEST PASS: 10 checks` | 35,930,112 | under 1 s |

**KM1's `SCAN MEMORY` lines:**

```
capture host: [2026-12-06T21:27:20Z] SCAN MEMORY 24 pages of 1000 markets, 1950028 bytes a page: 24000 candidates held 11590165 bytes, 482.9 a candidate, the pass's peak 17469305; at 144 pages 75420130 bytes, its bound 96000000
Kalshi host:  [2026-12-06T21:27:25Z] SCAN MEMORY 24 pages of 1000 markets, 1950028 bytes a page: 24000 candidates held 11588396 bytes, 482.8 a candidate, the pass's peak 17467563; at 144 pages 75409543 bytes, its bound 96000000
```

No `Traceback` in either of KM1's self-test logs (`grep -c Traceback`, `0` on each host); every `exit=0`. The
self-tests' `FAIL` lines are their own expected cases — a prove with no «Стоп», Q5 with a stop record standing — each
asserted as a failure by its check.

### 2.4 The capture host — §0.3's and §3.5's reads, the room and its margin

`logs/03-host-gate.log`, whole:

```
Sun Dec  6 09:19:34 PM UTC 2026
1796591974
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     217596 kB
SwapTotal:       3174396 kB
SwapFree:        2414152 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8680361984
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
730367519	/var/lib/btc-rewardbook
833578331	/root/btc-forensics
137774239
3416
/root/.ssh/kalshi-host exit=0
1
/root/tz71-work exit=1
/root/btc-5m-twap       3176361 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/b178dc4e-e3ce-5cd9-95ee-d535c106c1a9/scratchpad
total 48
drwx------ 10 root root  4096 Dec  6 21:18 .
drwx------ 55 root root 12288 Dec  6 21:18 ..
drwx------  3 root root  4096 Dec  5 16:59 1025d5b9-77f5-5daa-a28e-3c219fd1f5d6
drwx------  3 root root  4096 Dec  6 21:18 1c03c3cb-0973-48ed-bbbb-b31dfb74a844
drwx------  5 root root  4096 Dec  6 19:25 541e79a9-0a48-561b-aedb-9248e796e83c
drwx------  3 root root  4096 Dec  6 19:25 9057a6bf-f286-4b38-9fa3-db664aef5982
drwx------  5 root root  4096 Dec  6 21:18 b178dc4e-e3ce-5cd9-95ee-d535c106c1a9
drwx------  3 root root  4096 Dec  5 16:59 c561adbf-57c7-4438-8705-1efbc4db15e8
drwx------  3 root root  4096 Dec  6 09:49 df50eea8-d65b-49be-8d7d-37b464a41c49
drwx------  6 root root  4096 Dec  6 10:02 e13af01d-1710-5b66-8fc0-a87a6577c2dd
```

H1 one `manifest.json`; H2 `/dev/vda2` `31612203008`, the runtime's sha counted `8`; H3 `3.12.3`; H4 four paths; H5
`/root/.ssh/kalshi-host exit=0` and `1`; `MemAvailable` `217596 kB` (`222,818,304` bytes) against `201,432,000`;
`avail` `8,680,361,984` against `7,845,535,636` — **eight of eight**. Printed: the six units active as before;
`telemetry-watch.service` `disabled`, `exit=1`; the reward book's store `730,367,519` bytes, its stream files
`137,774,239`; the forensic store `833,578,331` bytes, `3,416` files; **the margin `1,072,600,587` bytes** —
`8,680,361,984 + 137,774,239 − 7,300,000,000 − 445,535,636`, above item 175's `1,000,000,000`; `/root/tz71-work
exit=1`, TZ-71's tree gone; the two worktrees map §3 registers; the session directories beside this one.

`logs/90-closing.log`, whole:

```
Sun Dec  6 09:45:43 PM UTC 2026
1796593543
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     214748 kB
SwapTotal:       3174396 kB
SwapFree:        2311452 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8620531712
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
761967946	/var/lib/btc-rewardbook
833578331	/root/btc-forensics
169108305
3416
/root/.ssh/kalshi-host exit=0
1
/root/tz71-work exit=1
/root/btc-5m-twap       3176361 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz71a-work/wt     3e7ac55 [tz-71a-km1-v2]
/tmp/claude-0/-root-btc-5m-twap/b178dc4e-e3ce-5cd9-95ee-d535c106c1a9/scratchpad
total 32
drwx------  6 root root  4096 Dec  6 21:21 .
drwx------ 55 root root 12288 Dec  6 21:18 ..
drwx------  3 root root  4096 Dec  5 16:59 1025d5b9-77f5-5daa-a28e-3c219fd1f5d6
drwx------  3 root root  4096 Dec  6 21:18 1c03c3cb-0973-48ed-bbbb-b31dfb74a844
drwx------  5 root root  4096 Dec  6 21:18 b178dc4e-e3ce-5cd9-95ee-d535c106c1a9
drwx------  3 root root  4096 Dec  5 16:59 c561adbf-57c7-4438-8705-1efbc4db15e8
== the Kalshi host
/etc/kalshi-bot:
total 32
drwx------   3 root root 4096 Nov 30 10:40 .
drwxr-xr-x 118 root root 4096 Dec  6 12:04 ..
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

/root/kalshi-attest-svc:
total 148
drwx------ 2 root root   4096 Dec  6 21:27 .
drwx------ 9 root root   4096 Dec  6 21:27 ..
-rw------- 1 root root  18997 Dec  6 21:27 kalshi-attest.py
-rw------- 1 root root 118906 Dec  6 21:27 tz58-kalshi-host.py

/root/km1-bot-svc:
total 588
drwx------ 2 root root   4096 Dec  6 21:28 .
drwx------ 9 root root   4096 Dec  6 21:27 ..
-rw------- 1 root root 160168 Dec  6 10:09 k2-bot.py
-rw------- 1 root root 183942 Dec  6 21:28 km1-bot.py
-rw------- 1 root root   1329 Dec  6 10:09 km1-bot.service
-rw------- 1 root root 116543 Dec  6 10:09 tz56-k0-favourite.py
-rw------- 1 root root 118906 Dec  6 10:09 tz58-kalshi-host.py

/var/lib/kalshi-attest:
total 16
drwx------  2 root root 4096 Dec  6 21:28 .
drwxr-xr-x 56 root root 4096 Dec  6 21:27 ..
-rw-------  1 root root   64 Dec  6 21:28 attest.json
-rw-r--r--  1 root root  292 Dec  6 21:28 service.log
MainPID=0
NRestarts=0
Id=k2-bot.service
ActiveState=failed
UnitFileState=enabled

MainPID=202414
NRestarts=0
Id=km1-bot.service
ActiveState=active
UnitFileState=enabled

MainPID=0
NRestarts=0
Id=kalshi-attest.service
ActiveState=inactive
UnitFileState=static

Id=kalshi-attest.timer
ActiveState=active
UnitFileState=enabled
== contract section 4.2's separation self-check
fetch exit=0
$ git rev-list origin/main | grep -c 3e7ac552077940b8b2cfdb01bd493955dd94d65b
0
$ git diff --name-only origin/main origin/tz-71a-km1-v2
deploy/systemd/kalshi-attest.service
deploy/systemd/kalshi-attest.timer
engine/kalshi-attest.py
engine/km1-bot.py
research/tz71a-km1-v2.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(grep exit=1)
```

At §3.5, 21:45:43 UTC: H1 to H5 as at §0.3; `MemAvailable` `214748 kB` (`219,901,952` bytes); `avail`
`8,620,531,712`; the six units as at §0.3, each `MainPID` and `ActiveEnterTimestamp` unchanged and `NRestarts` `0`;
`telemetry-watch.service` `disabled`; the reward book's store `761,967,946` bytes, its stream files `169,108,305`; the
forensic store `833,578,331` bytes, `3,416` files, as before B-RECLAIM-OWN; **the margin `1,044,104,381` bytes** —
`8,620,531,712 + 169,108,305 − 7,300,000,000 − 445,535,636`, above `1,000,000,000`; this run's worktree beside the two
map §3 registers, removed by §9. **On the Kalshi host:** KM1's tree `0700`, `km1-bot.py` `183,942` bytes written at
21:28, its other four files of 10:09 unchanged; the reader's tree `0700`, its two files `0600`; `/var/lib/kalshi-attest`
`0700`, `attest.json` `0600` (`64` bytes) and systemd's `service.log`; `/etc/kalshi-bot` and `/etc/kalshi-bot/km1` as
TZ-64 left them; `k2-bot.service` `failed`, `MainPID` `0`; `km1-bot.service` `active`, `MainPID` `202414`, `NRestarts`
`0`, `enabled`; `kalshi-attest.service` `inactive`, `static`; `kalshi-attest.timer` `active`, `enabled`.

### 2.5 Every free-space and `MemAvailable` read, with its instant and its bound

| instant (UTC) | where | read | bound | |
|---|---|---|---|---|
| 21:18:56 | §0.0, first read (session) | `/var/lib` `8,682,250,240`; `MemAvailable` `216,809,472` | `7,845,535,636`; `201,432,000` | `ready=1` |
| 21:19:06 | §0.0, again into `00-ready.log` | `8,681,967,616`; `222,568,448` | the same | `ready=1` |
| 21:19:34 | §0.3, capture host | `avail` `8,680,361,984`; `MemAvailable` `222,818,304` | the same | PASS |
| 21:19:49 | §0.6, Kalshi host `/` | `14,065,610,752` | `2,247,483,648` | PASS |
| 21:20:18 | G-STUDIO (2), Kalshi host `/` | `14,064,529,408` | `6,000,000,000` (item 233 (2)) | PASS |
| 21:27:46 | B-DEPLOY step 0, G-STUDIO (2) | `14,064,492,544` | `6,000,000,000` | PASS |
| 21:28:54 | KM1's `reprove`, its floors | `MemAvailable` `353,603,584`; `/` `14,064,304,128` | `230,208,000`; `2,247,483,648` | read 1 |
| 21:45:07 | G-LIVE, Kalshi host | `MemAvailable` `334,155,776`; KM1 `69,754,880` now, `74,219,520` at its peak, `anon` `68,759,552`; `system.slice` `232,296,448`; the studio's `396,906,496` | none (printed) | — |
| 21:45:43 | §3.5, capture host | `avail` `8,620,531,712`; `MemAvailable` `219,901,952` | none (printed) | — |

---

## 3. Publication

- **Branch** `tz-71a-km1-v2`, from `origin/main` at `3176361`; **commit `3e7ac552077940b8b2cfdb01bd493955dd94d65b`** —
  the five files, `5 files changed, 2099 insertions(+), 104 deletions(-)`, each at §0.1's SHA-256
  (`logs/11-worktree.log`); pushed and read on `origin` (`logs/13-push.log`). **Pull request #66**, `TZ-71a: KM1's
  second version`, open — not to be merged before the Architect's verdict (`logs/14-pr.log`).
- **On the Kalshi host, kept:** `/root/km1-bot-svc/km1-bot.py`, replaced `0600` at `361887d2…`, its three frozen files
  and its unit file's copy unchanged; `/root/kalshi-attest-svc/` `0700`, its two files `0600`;
  `/etc/systemd/system/kalshi-attest.service` and `kalshi-attest.timer` `0644`; `/var/lib/kalshi-attest/` `0700`, its
  `attest.json`; KM1's `/var/lib/km1-bot/` carried on — `prove-2.json`, the reprove's record, and
  `stops/2-reprove.json`, its stop moved into the history by `clear-stop`.

`logs/11-worktree.log`, `logs/13-push.log` and `logs/14-pr.log`, whole:

```
Sun Dec  6 09:20:28 PM UTC 2026
fetch exit=0
Preparing worktree (new branch 'tz-71a-km1-v2')
branch 'tz-71a-km1-v2' set up to track 'origin/main'.
HEAD is now at 3176361 Add files via upload
worktree exit=0
361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24  /root/tz71a-work/wt/engine/km1-bot.py
2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1  /root/tz71a-work/wt/engine/kalshi-attest.py
068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642  /root/tz71a-work/wt/deploy/systemd/kalshi-attest.service
64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367  /root/tz71a-work/wt/deploy/systemd/kalshi-attest.timer
eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110  /root/tz71a-work/wt/research/tz71a-km1-v2.py
 deploy/systemd/kalshi-attest.service |   24 +
 deploy/systemd/kalshi-attest.timer   |   14 +
 engine/kalshi-attest.py              |  409 +++++++++++++
 engine/km1-bot.py                    |  710 +++++++++++++++++++----
 research/tz71a-km1-v2.py             | 1046 ++++++++++++++++++++++++++++++++++
 5 files changed, 2099 insertions(+), 104 deletions(-)
```

```
Sun Dec  6 09:20:36 PM UTC 2026
[tz-71a-km1-v2 3e7ac55] TZ-71a: KM1's second version - Sports back by the attestation's reader, no stop on Kalshi's lag, the scan's and the orders' memory bounded, its reprove; engine/km1-bot.py, engine/kalshi-attest.py, deploy/systemd/kalshi-attest.service, deploy/systemd/kalshi-attest.timer, research/tz71a-km1-v2.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 5 files changed, 2099 insertions(+), 104 deletions(-)
 create mode 100644 deploy/systemd/kalshi-attest.service
 create mode 100644 deploy/systemd/kalshi-attest.timer
 create mode 100644 engine/kalshi-attest.py
 create mode 100644 research/tz71a-km1-v2.py
commit exit=0
remote: 
remote: Create a pull request for 'tz-71a-km1-v2' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-71a-km1-v2        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-71a-km1-v2 -> tz-71a-km1-v2
branch 'tz-71a-km1-v2' set up to track 'origin/tz-71a-km1-v2'.
push exit=0
3e7ac552077940b8b2cfdb01bd493955dd94d65b	refs/heads/tz-71a-km1-v2
3e7ac552077940b8b2cfdb01bd493955dd94d65b
```

```
Sun Dec  6 09:20:42 PM UTC 2026
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/66
exit=0
```

**Contract §4.2's separation self-check** (`logs/90-closing.log`, after a fetch), verbatim:

```
$ git rev-list origin/main | grep -c 3e7ac552077940b8b2cfdb01bd493955dd94d65b
0
$ git diff --name-only origin/main origin/tz-71a-km1-v2
deploy/systemd/kalshi-attest.service
deploy/systemd/kalshi-attest.timer
engine/kalshi-attest.py
engine/km1-bot.py
research/tz71a-km1-v2.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(grep exit=1)
```

---

## 4. Gate

**G-DEPLOY PASS** — every gate from FINGERPRINT to G-K2 after read PASS (§5), G-ATTEST PASS and G-STUDIO a report:
KM1 quotes the favourite from subaccount `1` by its second version, its reading carried on; its reading at every 100th
unit stays the next step of its track.

**G-REPROVE's bids:** `KXUST10AD-26DEC07-T5.11` `no` at `0.93` (Financials), `KXTRUMPAPPROVE-26DEC07-E38.6` `no` at `0.92`
(Politics) and `KXTOPUSAGEAI-26NOV30-GOOG` `no` at `0.94` (Science and Technology), each `0.10` contract, each `live` and
read resting; the cross — a post-only bid at the favourite's ask on the first bid's market (`order_path`, `live[0]`) —
refused, `crossed`; the first bid cancelled by its id, `reduced` `0.10`, read gone at read 3 and final at read 1; its own
stop `reprove`, `cancel_all` `204`; G-LEDGER at read 1, the cash less the unit's money `0`, the ledger `1,271` orders kept
— `22` pruned — `53` fills, `5` settlements, at risk `4419/1000`; prior code `800d956cd7f8`; record `prove-2.json`.

**The reader's record:** Kalshi answered K2's key `200`, `2` keys listed; **the account's location attestation ends
2026-12-13T20:35:38Z**; written 2026-12-06T21:28:20Z by the run the timer fired 30 s after its start.

**KM1's reading and its passes of the scan, as its `status` gives them after G-LIVE** (`70-status.log`, 21:45:25 UTC):
`reading {'n': 0, 'verdict': 'UNDECIDABLE'}`; `scans 140` — `137` at its start, `136` when its first code stopped;
orders `closed` `1,748`, `crossed` `8`, `live` `143`; keys `owned` `72`, `occupied` `143`, `free` `71`; `attestation
read 403, reader, ends 2026-12-13T20:35:38Z`; `hold None`; `stop None`.

| gate | deciding read | result |
|---|---|---|
| §0.0 | `ready=1`, twice; `mkdir` `exit=0` | PASS |
| SELFTEST, the instrument, before its first use | `36 of 36` | PASS |
| FINGERPRINT | `85 of 85` frozen rows equal, twice | PASS |
| H1 to H5, memory, disk | `8 of 8` | PASS |
| NUMBER, refs | `2 of 2`; `refs/heads/tz-71a-km1-v2 absent`, twice | PASS |
| access, the copy | §0.6's reads; twelve SHA-256 equal | PASS |
| KH | `5 of 5`, at §0.6, B-DEPLOY's start and §3.5 | PASS |
| G-LOGINS | `5 of 5`; acceptances 283, foreign 0; sessions 177 | PASS |
| G-STUDIO, a report | `13 of 15 conditions hold`, `exit=4`, at §0.6 and B-DEPLOY step 0 | reported |
| the branch | five files, the push, PR #66 | PASS |
| SELFTEST | the instrument's `36 of 36`; KM1's `113` and the reader's `10` on each host | PASS |
| G-K2 before | code `OK`; `failed`, its stop record `UNRECONCILED` | PASS |
| KM1 before | `active`, MainPID `74995`, no stop record; its code `800d956c…` `OK`; the staged bytes `OK`; its unit file `cmp` equal | PASS |
| the reader's install | found nowhere; its four files `OK` | PASS |
| G-ATTEST | the timer's run, `ExecMainStatus=0`, `http 200` | PASS |
| G-STOP1 | `inactive`; `"cancel_all":204`, `"resting_gone":3` | PASS |
| the replacement | five files `OK` at the second version's SHA-256s | PASS |
| G-REPROVE | Q `6 of 6`; G-POST, G-REST, G-CROSS, G-CANCEL, G-STOP, G-LEDGER; `G-REPROVE PASS`; `CLEARED the stop record reprove` | PASS |
| G-UNIT | `active`, `enabled`, `SERVE start: `, `memory.low` `104857600` | PASS |
| G-LIVE | `active`, MainPID `202414` unchanged, `NRestarts` `0`, no stop record, scans `140` ≥ `137 + 2` | PASS |
| G-K2 after | code `OK`; `UNRECONCILED` as before | PASS |
| G-RESTORE | not run: no FAIL | — |
| the Kalshi host's logs | nine files, `cmp` equal | PASS |
| G-PRINT | `0` of each form in every log | PASS |

---

## 5. Validation

Each line below is asserted by the code that prints it, or is the shell's own exit.

### V1 — §0.0, §0.1 and the instrument's self-test before its first use

`ready=1` at 21:18:56 and 21:19:06 UTC, `mkdir` `exit=0` (`logs/00-ready.log`); twelve `created` lines at their
SHA-256, `exit=0` (§1); `SELFTEST PASS: 36 checks, 36 passed; refused by the hook: 0`, peak `20,578,304`, `exit=0`
(`logs/01-selftest.log`, 21:19:23 UTC) — before `fingerprint`. Asserted by §0.0's block, §0.1's script and the
instrument's `mode_selftest`.

```
# section 0.0, first read, run as a background command of the session before the work tree existed, its output as printed:
ready=1: read 1 of 30; second 76736 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 8682250240 bytes free on /var/lib, 7845535636 needed; MemAvailable 216809472, 201432000 needed; at 1796591936 2026-12-06T21:18:56Z

[exited with code 0]
# mkdir /root/tz71a-work /root/tz71a-work/logs /root/tz71a-work/aux: exit=0
# section 0.0, the read run again into this log:
Sun Dec  6 09:19:06 PM UTC 2026
ready=1: read 1 of 30; second 76746 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 8681967616 bytes free on /var/lib, 7845535636 needed; MemAvailable 222568448, 201432000 needed; at 1796591946 2026-12-06T21:19:06Z
exit=0
```

### V2 — FINGERPRINT

`FINGERPRINT PASS: revision 2026-12-07-a; anchors 6 of 6, 4 re-derived; rows 88: frozen 85 of 85 equal, tracked 2,
reported 1` at §0.2 (`logs/02-fingerprint.log`, 21:19:27 UTC) and §3.1 (`logs/12-fingerprint.log`, 21:20:32 UTC), each
`exit=0`. Asserted by `mode_fingerprint` (§0's table).

### V3 — §0.3

H1 to H5, the memory and disk gates: eight of eight (§2.4); TZ-71's tree `/root/tz71-work exit=1`. Read by the shell,
judged against §0.3's thresholds as written.

### V4 — NUMBER and refs

`NUMBER PASS - 2 of 2` and `REFS 363 lines; refs/heads/tz-71a-km1-v2 absent`, at §0.5 and §3.1, each `exit=0`.
Asserted by `mode_number` and `mode_refs`. The counts by kind against map §1's read of 2026-11-30 (304 lines), named
and not blocking: heads `42` (`main` and 41 `tz-*`) against 38, pull refs `64` against 61, tags `256` against 204.

```
Sun Dec  6 09:20:28 PM UTC 2026
[2026-12-06T21:20:28Z] TZ-71a tz71a-km1-v2.py refs , python 3.12.3
[2026-12-06T21:20:28Z] REF 31763614fad7d3f019d16828d7e9269721470dc8	HEAD
[2026-12-06T21:20:28Z] REF 31763614fad7d3f019d16828d7e9269721470dc8	refs/heads/main
[2026-12-06T21:20:28Z] REFS HEAD                                     1
[2026-12-06T21:20:28Z] REFS refs/heads/main                          1
[2026-12-06T21:20:28Z] REFS refs/heads/tz-*                          41
[2026-12-06T21:20:28Z] REFS refs/pull/*/head                         64
[2026-12-06T21:20:28Z] REFS refs/tags/pairbook-streams-*             59
[2026-12-06T21:20:28Z] REFS refs/tags/rewardbook-streams-*           186
[2026-12-06T21:20:28Z] REFS refs/tags/tz-01a-dataset                 1
[2026-12-06T21:20:28Z] REFS refs/tags/tz-01a-dataset^{}              1
[2026-12-06T21:20:28Z] REFS refs/tags/tz-27-pairbook-streams         1
[2026-12-06T21:20:28Z] REFS refs/tags/tz-27-pairbook-streams^{}      1
[2026-12-06T21:20:28Z] REFS refs/tags/tz-44-l0-inputs                1
[2026-12-06T21:20:28Z] REFS refs/tags/tz-45-l0-rule-w-inputs         1
[2026-12-06T21:20:28Z] REFS refs/tags/tz-56a-k0-inputs               1
[2026-12-06T21:20:28Z] REFS refs/tags/tz-57-k0-poly-inputs           1
[2026-12-06T21:20:28Z] REFS refs/tags/tz-62-km0-inputs               1
[2026-12-06T21:20:28Z] REFS refs/tags/tz-63a-k2-records              1
[2026-12-06T21:20:28Z] REFS refs/tags/tz-64-k2-records               1
[2026-12-06T21:20:28Z] REFS 363 lines; refs/heads/tz-71a-km1-v2 absent
[2026-12-06T21:20:28Z] PEAK 20578304 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

### V5 — §0.6, access and the copy

`exit=0`; the Executor's key `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`; one pinned `ED25519` key
`SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`; `root`; `work tree exit=1`; KM1's five files and K2's three key
files `exit=0`; `reader code exit=1`, `reader record exit=1`, `not-found`; KM1 `active`, `enabled`, at `800d956c…`,
`KM1 stop record exit=1`; K2 at `bbc0b7ef…`, `failed`, `K2 stop record exit=0`; `/` `14,065,610,752` ≥
`2,247,483,648`; the copy's twelve SHA-256 equal to §0.1's (§2.1). Read by the shell.

### V6 — KH, G-LOGINS, G-STUDIO

`KH PASS: 5 of 5`, `exit=0`; `G-LOGINS PASS: 5 of 5; acceptances 283, foreign 0; sessions 177`, `exit=0`; G-STUDIO's
report — `G-STUDIO FAIL: 13 of 15 conditions hold - reported to the Boss, not a gate of this run (TZ-71a section 1)`,
`exit=4`, each `STUDIO` line in §2.1. Asserted by KM1's `mode_host`, K2's `mode_logins` and the instrument's
`mode_studio`.

### V7 — the branch

The five files at §0.1's SHA-256, `diff --stat` naming them alone, `5 files changed, 2099 insertions(+), 104
deletions(-)`; commit `3e7ac552…` pushed and read on `origin`; PR #66 (§3).

### V8 — the self-tests

`SELFTEST PASS: 36 checks, 36 passed` (`logs/20-selftest.log`); `SELFTEST PASS: 113 checks` on the capture host
(`logs/21-unit-selftest.log`) and on the Kalshi host in its `MemoryMax=192M` scope (`51-unit-selftest.log`), each with
its `SCAN MEMORY` line; the reader's `SELFTEST PASS: 10 checks` on each host (`logs/22-attest-selftest.log`,
`52-attest-selftest.log`); every `exit=0` (§2.3). Asserted by each file's `mode_selftest`.

### V9 — B-DEPLOY

`G-STUDIO read: a condition fails - reported, not a gate of this run`; `G-K2 before: failed, MainPID 0, its stop
record: UNRECONCILED`; `KM1 before: running` with its `status`; the staged bytes `OK`; the reader's install `OK` lines —
two for its tree, two for its unit files; `G-ATTEST PASS` with its record's line; `G-STOP1 PASS` with its `term` event;
the replacement's five `OK` lines; Q `6 of 6`, every `REPROVE` and gate line, `G-REPROVE PASS`; `CLEARED the stop
record reprove`; `G-UNIT PASS`; `G-LIVE PASS` with the passes of the scan and its memory line; `G-K2 PASS`; `B-DEPLOY
END exit=0` (§2.2). Asserted by Appendix F's `fail` on every step, and by KM1's `mode_reprove`.

### V10 — §3.5

KM1's `status` and `unit closing` lines (§2.2); `KH PASS: 5 of 5` after (§2.1); the Kalshi host's logs copied, nine
files, `cmp exit=0` (`logs/80-kh-copy.log`, below); G-PRINT `0` of each form in every one of the 34 logs
(`logs/99-selfcheck.log`, below); contract §4.2's separation self-check (§3).

```
Sun Dec  6 09:45:31 PM UTC 2026
tar exit=0 0
remote sha exit=0
local sha exit=0
cmp exit=0
07a1d555dc5f408e40f2c775b8e1881b0f72d4793ea13633f537b0dbff3f583c  logs/40-host.log
007d3ef8a7010eea3f2ba2e80c0a2a3fa0fe5dbd5207e756b7c267319aa5d57d  logs/41-logins.log
c0a5c8027d789582b082abca47d73acf25ffc6f4559a62c34b00f07389a55f35  logs/42-studio.log
57fbf432d7ecf51e16303125385331e7d126f46fe92d4b8efb0da8a2465c090c  logs/51-unit-selftest.log
412c22aedc3457608a42a6147fb6e889a494db9624f6b2a51b94252038d8b011  logs/52-attest-selftest.log
602f810c64331fb60f03885ebde4ee06d0d775f14bf79addcf5d265f4482a3dc  logs/60-deploy.log
b172bf48f2bf462e2d082150c6ebd1f4b2ae7d9dde4b08731023d28212cb73ad  logs/70-status.log
5249cac651a623d07fb688f61914913b6e1d6d5c91f6a8eaa4757fa4e8054bab  logs/71-unit.log
2e629d2ea3e6fb67b71022c2ab0e24138611e2bf58a9817954a054ebd1f9d280  logs/72-host-after.log
```

```
Sun Dec  6 09:45:55 PM UTC 2026
logs/00-ready.log ipv4 0 token 0 private-key 0 uuid 0
logs/01-selftest.log ipv4 0 token 0 private-key 0 uuid 0
logs/01-stage.log ipv4 0 token 0 private-key 0 uuid 0
logs/02-fingerprint.log ipv4 0 token 0 private-key 0 uuid 0
logs/03-host-gate.log ipv4 0 token 0 private-key 0 uuid -
logs/05-number.log ipv4 0 token 0 private-key 0 uuid 0
logs/05-refs.log ipv4 0 token 0 private-key 0 uuid 0
logs/06-access.log ipv4 0 token 0 private-key 0 uuid 0
logs/07-copy.log ipv4 0 token 0 private-key 0 uuid 0
logs/10-number.log ipv4 0 token 0 private-key 0 uuid 0
logs/10-refs.log ipv4 0 token 0 private-key 0 uuid 0
logs/11-worktree.log ipv4 0 token 0 private-key 0 uuid 0
logs/12-fingerprint.log ipv4 0 token 0 private-key 0 uuid 0
logs/13-push.log ipv4 0 token 0 private-key 0 uuid 0
logs/14-pr.log ipv4 0 token 0 private-key 0 uuid 0
logs/20-selftest.log ipv4 0 token 0 private-key 0 uuid 0
logs/21-unit-selftest.log ipv4 0 token 0 private-key 0 uuid 0
logs/22-attest-selftest.log ipv4 0 token 0 private-key 0 uuid 0
logs/30-scratch.log ipv4 0 token 0 private-key 0 uuid -
logs/32-reclaim-scratch.log ipv4 0 token 0 private-key 0 uuid -
logs/36-deploy-start.log ipv4 0 token 0 private-key 0 uuid 0
logs/37-deploy-reads.log ipv4 0 token 0 private-key 0 uuid 0
logs/80-kh-copy.log ipv4 0 token 0 private-key 0 uuid 0
logs/90-closing.log ipv4 0 token 0 private-key 0 uuid -
logs/99-selfcheck.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/40-host.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/41-logins.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/42-studio.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/51-unit-selftest.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/52-attest-selftest.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/60-deploy.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/70-status.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/71-unit.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/72-host-after.log ipv4 0 token 0 private-key 0 uuid 0
```

### V11 — §9

**The Kalshi host** (`logs/95-kh-reclaim.log`, copied by `reclaim` below), whole — `tz71a-deploy` read `inactive`,
then the work tree removed:

```
Sun Dec  6 09:46:05 PM UTC 2026
inactive
exit=1
```

Nothing of K2's, KM1's or the reader's removed there: `/root/k2-bot-svc`, `/root/km1-bot-svc`, `/root/kalshi-attest-svc`,
the unit and timer files, `/var/lib/k2-bot`, `/var/lib/km1-bot`, `/var/lib/kalshi-attest` and `/etc/kalshi-bot` stay.

**B-RECLAIM-SCRATCH** (§3.3, `logs/30-scratch.log` and `logs/32-reclaim-scratch.log`, each copied into the
forensic store below): four `earlier` session directories — `541e79a9…` of 2 files, `9057a6bf…` of 0, `df50eea8…` of 0 and
`e13af01d…` of 11 — `RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3416 -> 3416
files`, nothing of them kept, each removed, `exit=1`; two `live`, left, beside this session's own.

**B-RECLAIM-OWN** — `S/reclaim.log`, whole: every file of the work tree but the worktree's copied into
`/root/btc-forensics/` by exclusive create, each by its SHA-256 (the `R copied` lines name them) — the capture host's
logs, the Kalshi host's copied logs under `kh/`, `aux/` and the stage; the worktree skipped, its HEAD its upstream's;
`RECLAIM PASS: 64 files considered, 64 copied, 0 already held`, **the forensic store `3,416` → `3,480` files**; then the
worktree removed, the work tree removed, `exit=1`, and the two worktrees map §3 registers:

```
2026-12-06T21:48:47.180001128Z
[2026-12-06T21:48:47Z] TZ-71a tz71a-km1-v2.py reclaim /root/tz71a-work, python 3.12.3
[2026-12-06T21:48:47Z] reclaim: /root/tz71a-work/wt skipped: no file but its HEAD's, and HEAD 3e7ac552077940b8b2cfdb01bd493955dd94d65b is its upstream's
[2026-12-06T21:48:47Z] R copied 355418d44100be3aed7017f1ccbc8683d67cf41d1837b257965f155abf1fa4db /root/btc-forensics/tz71a-work--aux--assemble.py
[2026-12-06T21:48:47Z] R copied d943a07ba4d48c2fc79100f5ac2e68e73ad6e4ba2caa0dfc358622aaa3aac66e /root/btc-forensics/tz71a-work--aux--deploy-reads.sh
[2026-12-06T21:48:47Z] R copied 5c838880eac4c299b418b6245efc77e0cfe396123ab0d7968cd771f40f7be993 /root/btc-forensics/tz71a-work--aux--fp-table.md
[2026-12-06T21:48:47Z] R copied 4fc5ec1a727f367aa3e894596fa1b0d0ab940c03f18207da091d30eb722f858b /root/btc-forensics/tz71a-work--aux--kh-local.sha
[2026-12-06T21:48:47Z] R copied 4fc5ec1a727f367aa3e894596fa1b0d0ab940c03f18207da091d30eb722f858b /root/btc-forensics/tz71a-work--aux--kh-remote.sha
[2026-12-06T21:48:47Z] R copied 53354fab00292a20dc09111dfe6bc4848e0b45376ef9224bd5d5ca65431c2620 /root/btc-forensics/tz71a-work--aux--monitor-seen.txt
[2026-12-06T21:48:47Z] R copied d7308e37aa14ce3d67bcc97d063074b613b06b93242909464f013364a5381c34 /root/btc-forensics/tz71a-work--aux--ready.py
[2026-12-06T21:48:47Z] R copied 6ec2a874c9df97f8fce0b36e0ddaecaa758cd697ef8d51f8c53151fcdb48ca11 /root/btc-forensics/tz71a-work--aux--report-template.md
[2026-12-06T21:48:47Z] R copied 4c4d41f723889313302f4935da6a686abe3a4f6b71a11bd0a68a31fb62c3fd36 /root/btc-forensics/tz71a-work--aux--parts--CLOSING_SUMMARY.md
[2026-12-06T21:48:47Z] R copied 574a4c58435f0b4e803118655a54d3838326f48baf6d0076fd9e3f27ad36c741 /root/btc-forensics/tz71a-work--aux--parts--END_TIME.md
[2026-12-06T21:48:47Z] R copied 76c2088ebb1ecb8851a4a1f3f12f764113433f7885d5713bae335ef2c23bf910 /root/btc-forensics/tz71a-work--aux--parts--GATE.md
[2026-12-06T21:48:47Z] R copied 52c1b9da8e6cebd342fd20b59bfc6d585e3dd91dc9ba1f66db2d1531565b5db9 /root/btc-forensics/tz71a-work--aux--parts--READS_TABLE.md
[2026-12-06T21:48:47Z] R copied 505f4907e05feef80a64861927839f753ac2479ff39bd7532e35026e70fae194 /root/btc-forensics/tz71a-work--aux--parts--SEPARATION.md
[2026-12-06T21:48:47Z] R copied ee4b6f0fcfa6e47933c392ef98c5d3965e9391fe37c4a7bea6807258f0d045fe /root/btc-forensics/tz71a-work--aux--parts--SIX.md
[2026-12-06T21:48:47Z] R copied 23fe64b50de084eb39050d88423a4f12ea772f27137984c14dfbac9ac59ea32f /root/btc-forensics/tz71a-work--aux--parts--STATUS.md
[2026-12-06T21:48:47Z] R copied 05f9a20578bbcecddd2354a7bd49252324fd7a479ca890380da7755db64e1e9e /root/btc-forensics/tz71a-work--aux--parts--V11.md
[2026-12-06T21:48:47Z] R copied 79b35bd465cd94e2ee26d2067f07a732b7293b41e6a2810494af00c5290ff566 /root/btc-forensics/tz71a-work--aux--parts--VALIDATION.md
[2026-12-06T21:48:47Z] R copied 07a1d555dc5f408e40f2c775b8e1881b0f72d4793ea13633f537b0dbff3f583c /root/btc-forensics/tz71a-work--kh--logs--40-host.log
[2026-12-06T21:48:47Z] R copied 007d3ef8a7010eea3f2ba2e80c0a2a3fa0fe5dbd5207e756b7c267319aa5d57d /root/btc-forensics/tz71a-work--kh--logs--41-logins.log
[2026-12-06T21:48:47Z] R copied c0a5c8027d789582b082abca47d73acf25ffc6f4559a62c34b00f07389a55f35 /root/btc-forensics/tz71a-work--kh--logs--42-studio.log
[2026-12-06T21:48:47Z] R copied 57fbf432d7ecf51e16303125385331e7d126f46fe92d4b8efb0da8a2465c090c /root/btc-forensics/tz71a-work--kh--logs--51-unit-selftest.log
[2026-12-06T21:48:47Z] R copied 412c22aedc3457608a42a6147fb6e889a494db9624f6b2a51b94252038d8b011 /root/btc-forensics/tz71a-work--kh--logs--52-attest-selftest.log
[2026-12-06T21:48:47Z] R copied 602f810c64331fb60f03885ebde4ee06d0d775f14bf79addcf5d265f4482a3dc /root/btc-forensics/tz71a-work--kh--logs--60-deploy.log
[2026-12-06T21:48:47Z] R copied b172bf48f2bf462e2d082150c6ebd1f4b2ae7d9dde4b08731023d28212cb73ad /root/btc-forensics/tz71a-work--kh--logs--70-status.log
[2026-12-06T21:48:47Z] R copied 5249cac651a623d07fb688f61914913b6e1d6d5c91f6a8eaa4757fa4e8054bab /root/btc-forensics/tz71a-work--kh--logs--71-unit.log
[2026-12-06T21:48:47Z] R copied 2e629d2ea3e6fb67b71022c2ab0e24138611e2bf58a9817954a054ebd1f9d280 /root/btc-forensics/tz71a-work--kh--logs--72-host-after.log
[2026-12-06T21:48:47Z] R copied fd340dfa66d2dbfb3768b2d8e3eec0ed415774bf6a697a2228cd75713212eec8 /root/btc-forensics/tz71a-work--logs--00-ready.log
[2026-12-06T21:48:47Z] R copied 9df3cb575ccbd5b0929bf84fe115a7f2c538228e6fe9a278e7f1357362f5a7e9 /root/btc-forensics/tz71a-work--logs--01-selftest.log
[2026-12-06T21:48:47Z] R copied 04061ba562858d3167893743c1c86ef921ad79ee56a1bbdfeaf7d9ce0653f288 /root/btc-forensics/tz71a-work--logs--01-stage.log
[2026-12-06T21:48:47Z] R copied f48a6fcc9a459e19cc739bac404f958c1ea90a0bacce743ee90de363e6604c37 /root/btc-forensics/tz71a-work--logs--02-fingerprint.log
[2026-12-06T21:48:47Z] R copied 14b0d8093e7586732ad0f3a6b5d90c06e6bb6e05b7bbcbb9c1cb0502dfa08b9f /root/btc-forensics/tz71a-work--logs--03-host-gate.log
[2026-12-06T21:48:47Z] R copied e076fac11471cb48f931fb6f16ff8d724d53e547a7f0978edfa96b41f7706645 /root/btc-forensics/tz71a-work--logs--05-number.log
[2026-12-06T21:48:47Z] R copied d2a59f7d47d4460e7cf733363fbdf3d3042cf3702ba66773c95d36acdc203d89 /root/btc-forensics/tz71a-work--logs--05-refs.log
[2026-12-06T21:48:47Z] R copied 083a1e58a91677d619beda5ab1e774854bc5a4e8ffb3a0cf3a6abe85a75fe362 /root/btc-forensics/tz71a-work--logs--06-access.log
[2026-12-06T21:48:47Z] R copied e4c96f0fed39e32accfedc9755b1ee80aa6be7e3d6ed08f51b82493d4f6cd592 /root/btc-forensics/tz71a-work--logs--07-copy.log
[2026-12-06T21:48:47Z] R copied d7ab2d5e18d8de509cae8b76c0222a8c7ce92e304987460bbe5333ce2716f314 /root/btc-forensics/tz71a-work--logs--10-number.log
[2026-12-06T21:48:47Z] R copied 0af33035ff7a394f14154811a9abb29e85a97802b5a7cce7831b10f164db020c /root/btc-forensics/tz71a-work--logs--10-refs.log
[2026-12-06T21:48:47Z] R copied dd937c90ede516225e09da4056469ea431dfbeed396e88ca50a0e218a8b3db48 /root/btc-forensics/tz71a-work--logs--11-worktree.log
[2026-12-06T21:48:47Z] R copied 0ab435675f5802ca4497fb970bd569f146d475e4f4eb4c898a8e5bd224f8c85e /root/btc-forensics/tz71a-work--logs--12-fingerprint.log
[2026-12-06T21:48:47Z] R copied 7f3a493f5f1b3989c35ce8eeab738d07bf6cba73ff6ac39d63e13b0f277135a8 /root/btc-forensics/tz71a-work--logs--13-push.log
[2026-12-06T21:48:47Z] R copied 006fe04f532b8116be9230c1ba55d703344fd629f6661b8d374d2ec0f309f0ad /root/btc-forensics/tz71a-work--logs--14-pr.log
[2026-12-06T21:48:47Z] R copied 1abc853d0669e65f79589afbe1be906024e77de18cfb47c8aca800e11c27e315 /root/btc-forensics/tz71a-work--logs--20-selftest.log
[2026-12-06T21:48:47Z] R copied 09bd84250f2b45676f4cde63528deca9e605552f48baa975f569f94ecc38ff12 /root/btc-forensics/tz71a-work--logs--21-unit-selftest.log
[2026-12-06T21:48:47Z] R copied ddac04923060c4b0f2e1786189546cc6261a71eaea73184b6b97f4c46b7160e5 /root/btc-forensics/tz71a-work--logs--22-attest-selftest.log
[2026-12-06T21:48:47Z] R copied 8f4387a422a3f1ddfafa4b6e28ced70bd166d9bb32b1adb1a2e9a3811e7bd0e5 /root/btc-forensics/tz71a-work--logs--30-scratch.log
[2026-12-06T21:48:47Z] R copied 16e93d1b7eb117068af9c50e0145bdcc70d3264c9f18156fe88b68f1933111af /root/btc-forensics/tz71a-work--logs--32-reclaim-scratch.log
[2026-12-06T21:48:47Z] R copied d3f7172b7672e4dab4b2fbe7161952c28bfaa5d10df883536cf95e9ab6fb6993 /root/btc-forensics/tz71a-work--logs--36-deploy-start.log
[2026-12-06T21:48:47Z] R copied 680166fb7d67940def28a2581c1f2804dcb7db7453b0f9296bf3ff0c14eea53a /root/btc-forensics/tz71a-work--logs--37-deploy-reads.log
[2026-12-06T21:48:47Z] R copied e6e58238e1c6c30128fca8ce84b415671c50542d7a93c0e0b4101912ef2d2552 /root/btc-forensics/tz71a-work--logs--80-kh-copy.log
[2026-12-06T21:48:47Z] R copied 47a5c666f42e7c98634421e9d3ac420acd806386812c08cc8effa334fa723c15 /root/btc-forensics/tz71a-work--logs--90-closing.log
[2026-12-06T21:48:47Z] R copied 67185f48850198da0b00872c00d3b53ad73934f967deec39555a3b116ca92e3b /root/btc-forensics/tz71a-work--logs--95-kh-reclaim.log
[2026-12-06T21:48:47Z] R copied 224bfab92695f13f7229defe27902a51c3ce1025b4b732ad8b2d7554200735fc /root/btc-forensics/tz71a-work--logs--99-selfcheck.log
[2026-12-06T21:48:47Z] R copied 2b3f00a206603dc786a24c5cb5941f431a9007490e0f8ae1d6f430dad15fc8a0 /root/btc-forensics/tz71a-work--stage--b-deploy.sh
[2026-12-06T21:48:47Z] R copied 2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1 /root/btc-forensics/tz71a-work--stage--attest--kalshi-attest.py
[2026-12-06T21:48:47Z] R copied 068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642 /root/btc-forensics/tz71a-work--stage--attest--kalshi-attest.service
[2026-12-06T21:48:47Z] R copied 64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367 /root/btc-forensics/tz71a-work--stage--attest--kalshi-attest.timer
[2026-12-06T21:48:47Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz71a-work--stage--attest--tz58-kalshi-host.py
[2026-12-06T21:48:47Z] R copied bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 /root/btc-forensics/tz71a-work--stage--engine--k2-bot.py
[2026-12-06T21:48:47Z] R copied 361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24 /root/btc-forensics/tz71a-work--stage--engine--km1-bot.py
[2026-12-06T21:48:47Z] R copied 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 /root/btc-forensics/tz71a-work--stage--engine--km1-bot.service
[2026-12-06T21:48:47Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz71a-work--stage--engine--tz56-k0-favourite.py
[2026-12-06T21:48:47Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz71a-work--stage--engine--tz58-kalshi-host.py
[2026-12-06T21:48:47Z] R copied eb8acd71c4d21ff303a35ab910f643de6ce34629941ba4c66189fa4070c85110 /root/btc-forensics/tz71a-work--stage--research--tz71a-km1-v2.py
[2026-12-06T21:48:47Z] R copied 800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1 /root/btc-forensics/tz71a-work--stage--v1--km1-bot.py
[2026-12-06T21:48:47Z] RECLAIM PASS: 64 files considered, 64 copied, 0 already held; the forensic store 3416 -> 3480 files
[2026-12-06T21:48:47Z] PEAK 21102592 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
2026-12-06T21:48:51.022290606Z
worktree remove exit=0
exit=1
/root/btc-5m-twap       3176361 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
3480
```

The session's own scratchpad directory is the next TZ's to reclaim.

---

## 6. What could not be implemented as written

**G-STUDIO read `exit=4` — the two conditions that failed, for the Boss to give the studio's architect** (map §7 item
233; the same read at §0.6, 21:20:18 UTC, and at B-DEPLOY step 0, 21:27:46 UTC):

- **(1) `studio-app.slice`'s limits:** read `MemoryHigh=419430400` (400M) and `MemoryMax=471859200` (450M) against the
  conditions' `576716800` (550M) and `629145600` (600M); `MemorySwapMax=1610612736`, `CPUWeight=20` and `IOWeight=20`
  as asked. The slice is set lower than item 233 (1) fixes. At G-LIVE the studio's slice held `396,906,496` bytes.
- **(2) Docker's root and the studio's data off `/`:** read `/srv/studio/docker` and `/var/lib/studio` on the root
  file system, not on a fixed-size file system of their own. `/` held `14,064,492,544` bytes free at B-DEPLOY's read,
  above (2)'s `6,000,000,000`, which passed.

The thirteen other conditions read PASS. Printed and not judged, as §0.6 says: the boot `2026-11-28T13:23:40Z`,
`uninstall []` — the read found no uninstall command where it looks, for (9) — and the studio's eleven units.

**G-LOGINS read PASS: no key need be deleted. G-RESTORE did not run: KM1 runs its second version.**

1. **Blocks:** nothing was refused by the session's classifier, and the Boss ran nothing — B-RECLAIM-SCRATCH, B-DEPLOY,
   the Kalshi host's reclaim and B-RECLAIM-OWN the Executor ran.
2. **Commands beyond the text, each reading and changing nothing — most of them not logged, a departure from §3's
   rule that such a command goes into its step's log:** `date -u`, `git fetch origin` and `git merge --ff-only
   origin/main` as contract §1's pull, then `git pull` (`Already up to date`); `wc` and `sha256sum` of the TZ and the
   map; `tail` and `grep` of `21-unit-selftest.log` while it ran and after; on the Kalshi host by `R`, of `51-` and
   `52-…selftest.log` — `tail -c 600` and `grep -c PASS` while KM1's ran, then `tail -n 3`, `grep -c Traceback`
   (`0`), `grep "SCAN MEMORY"`, `head -n 2` and `grep "^exit="`; `wc -l` of its logs; `sed -n 1,25p` of
   `41-logins.log` with `grep -c` of its IPv4 forms (`0`) and acceptances (`283`); `grep` and `sed` of `60-deploy.log`'s
   lines five times while B-DEPLOY ran, one of them, at 21:31:38 UTC, appended to `37-deploy-reads.log` marked as the
   Executor's; `systemctl is-active tz71a-deploy.service` (`inactive`) in `95-kh-reclaim.log` before the removal; `grep`
   of the copied logs for long hexadecimal strings — one, the invocation ID `36-deploy-start.log` prints, masked here as
   `39e338ca…`; `wc`, `grep`, `sed` and `cat` of this run's logs and of earlier reports to write this one.
3. **Additions to the logs:** `00-ready.log` opens with three `#` lines of the Executor's and the first read as the
   background command printed it, before the read run again; `exit=` lines echoed after the TZ's commands in
   `01-stage.log`, `11-worktree.log`, `13-push.log` (with `git rev-parse HEAD` beside `ls-remote`), `14-pr.log`, the
   self-tests' and `32-reclaim-scratch.log`'s; `37-deploy-reads.log` is the reader script's — each read headed `== read N
   at …` and closed by `ssh exit=`, its last line `B-DEPLOY ended, read 18: … B-DEPLOY END exit=0`.
4. **Files under `aux/`:** `ready.py`, §0.0's block as a file for its second run; `deploy-reads.sh`, §3.4's 60-s read;
   `monitor-seen.txt`, a local watcher's list of lines seen; `fp-table.md`, §0's table; this report's template, its
   parts and `assemble.py`; `kh-remote.sha` and `kh-local.sha`, §3.5's comparison. Copied into the forensic store with
   the logs (§9).
5. **The waits:** §0.0's first read, KM1's self-tests on both hosts, the reader's on the Kalshi host and §3.4's reads ran
   as background commands of the session; §3.4's reads by `aux/deploy-reads.sh`, bounded at 5,400 s in its own loop,
   ended at read 18. A local watcher read `37-deploy-reads.log` every 20 s to tell the session of its gate lines — its
   first form stopped after one event and replaced by one that prints new lines alone; neither made a request of either
   host.
6. **The pull request's body** carries the session's attribution line beneath the text §3.1 gives; the commit, the
   trailer §3.1 allows. The commit's committer is the capture host's default identity, as in earlier TZs.
7. **KM1's `status` at G-UNIT**, 61 s after its start, read `attestation read 403, None, ends None`: the second version's
   loop runs its ledger, books and scan before its first `attest_cycle` (Appendix A, `step`), and `status` reads
   `state.json` as last saved. At G-LIVE it read `attestation read 403, reader, ends 2026-12-13T20:35:38Z` — its own
   key still refused `403`, the end taken from the reader's record. **Bids resting rose from 7 before this run to 144 at
   G-LIVE and 143 at §3.5**, keys owned from 53 to 72; no read of this run counts which of them are Sports, Elections
   or Entertainment. The reprove's three bids — Financials, Politics, Science and Technology — were placed on the state
   the first code left, before any `attest_cycle` of the second.
8. **KM1's memory, deciding no gate:** its unit's `MemoryPeak` `72,716,288` bytes at G-UNIT, `74,219,520` at G-LIVE and
   `74,559,488` at §3.5, `anon` `68,759,552` at G-LIVE — against `MemoryMax` `192M` and the first version's `176,193,536`
   at TZ-64's G-LIVE; the reprove, run outside the unit, peaked at `86,097,920` bytes by its own count.
9. **KM1 down:** `systemctl stop` at 21:28:23 UTC; its first code's `term` event at 21:28:53, `resting_gone` `3`; the
   reprove's bids resting from 21:29:59 to its stop at 21:30:06; the second version started at 21:30:06 — about one
   minute and forty seconds without KM1's own bids.
10. **`systemctl show` prints its properties in its own order:** `06-access.log`'s KM1 line reads `74995 0 active
    enabled` — MainPID, `NRestarts`, `ActiveState`, `UnitFileState`. K2's unit reads `failed`, `enabled`: not `active`,
    as §0.6 and G-K2 require.
11. **The capture host's margin** read `1,072,600,587` bytes at §0.3 and `1,044,104,381` at §3.5, above item 175's
    `1,000,000,000`.
