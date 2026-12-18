# TZ-74 — report: PM0, look 1 — the maker's side of the favourite on Polymarket by days

**Executed 2026-12-18, 14:58 to 16:20 UTC, on the capture host, by Claude Code with the model the TZ names (Claude Opus 5.5).**
**Reading: EARN** — the t of the sixteen day means against 0, `4.419868`, at or above the critical t
`3.8219733888635387812` at `1/1200`, 15 degrees of freedom; the mean of the day means `0.0234` a share; 13 of 16 days above
0. By §1's decisions, an EARN opens the Polymarket unit's TZ on the Stockholm host (map §9 row O4 step (3)), and nothing
else.

## 0. Fingerprint

`I0 fingerprint` (`logs/02-fingerprint.log`), run from `/root/tz74-work` against the primary checkout at `main`
`1529a42deb57094e5dab02bf82523cff356603fa`:

```
FINGERPRINT PASS: revision 2026-12-17-a; anchors 6 of 6, 4 re-derived; rows 97: frozen 94 of 94 equal, tracked 2, reported 1
```

**Revision read:** `2026-12-17-a` — the TZ's requirement.

| anchor | required | read |
|---|---|---|
| `A1` — observation set | `229a944f2d51` | `229a944f2d51` |
| `A2` — collector | `6c5089330629` | `6c5089330629`, re-derived from `research/twap-divergence.py` |
| `A3` — phase | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` | the same |
| `A4` — executor contract | `6ac6e10aeabc` | `6ac6e10aeabc`, re-derived from `BTC-EXECUTOR-INSTRUCTIONS.md` |
| `A5` — recorder | `0f6c90451cbd` | `0f6c90451cbd`, re-derived from `research/recorder/recorder.py` |
| `A6` — pricer | `729f0bcdbee3` | `729f0bcdbee3`, re-derived from `research/pfair.py` |

**The map and every file of its §0 table** — `wc -l` lines, bytes and SHA-256 as `fingerprint` printed them, 97 rows:

| file | lines | bytes | SHA-256 | state |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1292 | 454069 | `dfdbcb612611b4fde66fce8e6f1b4c600e77334be6d9146a9ad6a8d25ab0311b` | reported |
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
| `research/tz70-capture-host-ssh.py` | 2256 | 117502 | `e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07` | frozen equal |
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

**The model:** the TZ names Claude Opus 5.5; this session runs it.

## 1. Input

**Staged by §0.1's script** (`logs/01-stage.log`, `exit=0`), each asserted at the TZ's SHA-256:

| path | lines | bytes | SHA-256 |
|---|---|---|---|
| `stage/research/tz74-pm0-maker.py` (Appendix A) | 1,097 | 64,937 | `e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7` |
| `stage/tz74-reference.py` (Appendix B) | 266 | 12,061 | `ae383e3bd4bf8e352af4f483079a089350d703deabbac9a812d3f6c6674e367a` |
| `stage/research/tz56-k0-favourite.py` (from the primary checkout) | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

**Everything was collected fresh from the venue in this run** — nothing re-used from an earlier run: 2026-11-28's
rehearsal, `519` listing pages and `937` fill requests; the sixteen days, `4,567` listing pages and `18,075` fill
requests; every reply kept under `rehearsal/` and `run/` before it was used, and published (§3). Requests went to
`gamma-api.polymarket.com` and `data-api.polymarket.com` alone, anonymously, with the headers `probe` printed —
`{"Accept": "application/json", "Accept-Encoding": "gzip", "User-Agent": "btc-5m-twap-tz74"}`; no refusal, no `429`,
`retries {}` in every mode.

**Host gate, §0.3** (`logs/03-host-gate.log`, 14:58:53 UTC, epoch `1797605933`):

| check | read | result |
|---|---|---|
| H1 | `find` printed one path, `/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json` | PASS |
| H2 | `/dev/vda2`, size `31612203008`; `grep -c` of `e3975b5…` `10` | PASS |
| H3 | `3.12.3` | PASS |
| H4 | `gh auth status` logins `1` | PASS |
| memory gate | `MemAvailable` `218676 kB` = `223,924,224` bytes ≥ `157,499,106` at the first read; no reread needed | PASS |
| disk gate | `avail` `8,514,170,880` ≥ `5,661,691,000` | PASS |

**Printed, no threshold:** one processor; `MemTotal` `978640 kB`; swap `3174396 kB`, `2490588 kB` free; up since
2026-08-02 07:24:32; free space over the floor `8,514,170,880 − 4,361,691,000 = 4,152,479,880` bytes;
`telemetry-watch.service` `disabled`, `exit=1`; `du -sb` the recorder `2,094,384,334`, the reward book `608,961,281`, the
forensic store `898,984,776` at `3,676` files; worktrees the primary checkout and `/root/btc-recorder-svc`. The five
units:

| unit | MainPID | NRestarts | ActiveState | UnitFileState | ActiveEnterTimestamp |
|---|---|---|---|---|---|
| `btc-recorder.service` | 0 | 0 | inactive | disabled | — |
| `btc-rewardbook.service` | 0 | 0 | inactive | disabled | — |
| `btc-rewardbook-archive.timer` | — | — | inactive | disabled | — |
| `adv3-bot.service` | 2495523 | 0 | active | enabled | Fri 2026-12-18 06:24:33 UTC |
| `liq-guard.service` | 2495552 | 0 | active | enabled | Fri 2026-12-18 06:24:36 UTC |

**§0.5** — `NUMBER PASS - 2 of 2` (`logs/05-number.log`; `origin/main` `1529a42…`: `CryptoTZ/TZ-74-pm0-maker.md` alone, no
report). Refs (`logs/05-refs.log`, `logs/05-refs-summary.log`): `386` lines — `HEAD`, `48` heads, `70`
`refs/pull/N/head`, `59` `pairbook-streams-*`, `196` `rewardbook-streams-*` and `12` other tags. **Differing from map
§1's read of 2026-12-16 (387 lines):** `HEAD` and `refs/heads/main` at `1529a42deb57094e5dab02bf82523cff356603fa`,
not `b2f14eb`; `refs/pull/71/merge` absent (PR #71 merged). `refs/heads/tz-74-pm0-maker` and `refs/tags/tz-74-pm0-inputs`
absent: no BLOCK.

**§3.3** — `I scratch` (`logs/33-scratch.log`) named `437dbb6e-7894-49e4-8dd7-db14cd657ebc` and
`ea3abc49-2fe1-585a-b5c2-1a89a33882ae` `earlier`, `32911952-a537-47a1-a09b-97a7f24164f4` and
`92532f93-dcf5-4787-a30a-471e21c38783` `live`. B-RECLAIM-SCRATCH ran in the session for the two earlier ones
(`logs/33-reclaim-scratch.log`): `RECLAIM PASS: 8 files considered, 1 named by a report, 0 kept by name, 1 copied, 0
already held, 0 left to the Release tz-74-pm0-inputs that holds them; forensic store 3676 -> 3677 files`, then each
`test -e` `exit=1`.

## 2. Measurements

### 2.1 G-REHEARSAL — 2026-11-28, read already

`I rehearse` (`logs/35-rehearse.log`), one run, `exit=0`: framed in `65` s from `519` pages; `census: 300 rows of 932 in
62 s; 191 s projected for all`; censused in `184` s, `937` requests. `R` (`logs/35-reference.log`) and `I agree`
(`logs/35-agree.log`):

| figure | `rehearse` | the reference | |
|---|---|---|---|
| rows | `932` | `932` | equal |
| keys (series-days) | `103` | `103` | equal |
| reasons | `{'domain': 46046, 'late': 262, 'outside': 4494, 'result': 75}` | the same | equal |
| pages | `519` | `519` | equal |
| requests | `937` | `937` | equal |
| census_reasons | `{'None': 200, 'no_trade': 732}` | the same | equal |
| members | `200` | `200` | equal |
| digest | `a47dcb0eb60547c67666a5e39c2bb4819bd3a2c4a26855f31d49ee1daa617d67` | the same | equal |
| weight | `674/33` | `674/33` | equal |
| day_mean | `3288736907244319420431361/360008926448371200000000000` | the same | equal |

`G-REHEARSAL PASS: 10 of 10 figures equal to the reference's on the same kept replies`. The four kept-reply files, at
the SHA-256 `rehearse` recorded: `raw-frame-polymarket.jsonl.gz` `fcb09a18…c9c9fb`, its `.idx` `51f4e36a…38a2a7`,
`raw-census-polymarket.jsonl.gz` `05e67985…6d5e30`, its `.idx` `5131e783…38941e`. `rehearsal/instrument.json` and
`rehearsal/reference.json`, `867` bytes each, both `fbdf1776b130844ccf2284590505a1006d682172e177c91e800007ddf5f0ca5e`.
The rows, series-days, reasons, pages, requests and members are those of the Architect's runs of 2026-12-16 (TZ §1).

### 2.2 The frame — G-FRAME

`I frame` (`logs/36-frame.log`), one run, `exit=0`, from 15:04:20 UTC: `now 2026-12-18T15:04:20Z, at or after
2026-12-18T12:00:00Z`.

```
polymarket frame: 18002 rows in 2129 series-days; others {'domain': 368268, 'late': 23, 'outside': 8894, 'result': 1708}; 4567 pages, 0 replayed, 4567 new, 512 s; retries {}
G-FRAME PASS: every one of the 16 days holds rows
```

`run/frame-polymarket.jsonl`, `7,327,236` bytes, `2a43d8b4d2e20ca0e146eabd068acc8dee753a691161c29b4eb14a10e4d70ec1`;
`18,002` rows, under `ROWS_MAX` `40,000`; `2,129` series-days, under `100,000`; the largest day `435` pages, under
`3,000`. "markets listed" counts every listing, the hour-wide overlaps between days included.

### 2.3 The census — G-CENSUS

`I census` (`logs/37-census.log`), one run, `exit=0`, 15:12:57 to 16:08:35 UTC:

```
census: 300 rows of 18002 in 68 s; 4105 s projected for all
polymarket census: 18002 rows, 3473 members; {'None': 3473, 'no_trade': 14529}; 18075 requests, 0 replayed, 18075 new, 3339 s; retries {}
G-CENSUS PASS: 18002 rows read, every one of the 16 days with at least 10 members
```

Rows by reason: `3,473` members, `14,529` `no_trade`, `0` `fee`. The fail-fast projected `4,105` s against `10,800`;
the census took `3,339` s. `run/census-polymarket.jsonl` `6,308,342` bytes,
`89e6d14584edbd1cd85e6cdfc6114983871f12a6d58e44d52824b8b3d0eee35d`; its label-free digest in `state.json`
`d72285f3cf14b38e6d9456de5db9a040d7e80bf2eb17b15d8e8dc952eba41c68`. The fewest members a day: `191`, on 2026-12-14.

### 2.4 By day — the frame, the census and the score

From `logs/36-frame.log`, `logs/37-census.log` and `logs/39-score-1.log`:

| day | listing pages | markets listed | frame rows | census members | series-days with members | weight | day mean, a share |
|---|---|---|---|---|---|---|---|
| 2026-12-01 | 284 | 28396 | 2359 | 279 | 107 | 37.847944 | 0.050972518182 |
| 2026-12-02 | 336 | 33536 | 1035 | 224 | 73 | 26.106710 | 0.057894226427 |
| 2026-12-03 | 269 | 26841 | 920 | 222 | 73 | 27.026515 | 0.011240897758 |
| 2026-12-04 | 221 | 22004 | 1088 | 255 | 79 | 29.463131 | 0.042847788903 |
| 2026-12-05 | 415 | 41401 | 954 | 224 | 72 | 23.376623 | -0.006822033876 |
| 2026-12-06 | 435 | 43435 | 942 | 200 | 67 | 19.890221 | 0.030178754341 |
| 2026-12-07 | 219 | 21828 | 1016 | 203 | 74 | 22.687879 | 0.011392403415 |
| 2026-12-08 | 218 | 21733 | 1408 | 219 | 79 | 21.851887 | -0.007214304595 |
| 2026-12-09 | 208 | 20733 | 1067 | 204 | 80 | 24.662121 | 0.002646063753 |
| 2026-12-10 | 257 | 25635 | 1133 | 226 | 87 | 27.819742 | 0.038074668206 |
| 2026-12-11 | 255 | 25413 | 1028 | 197 | 69 | 21.487879 | 0.037171659026 |
| 2026-12-12 | 377 | 37601 | 939 | 196 | 73 | 24.083333 | 0.014418109307 |
| 2026-12-13 | 420 | 41971 | 950 | 207 | 66 | 20.154401 | 0.037011807316 |
| 2026-12-14 | 194 | 19301 | 983 | 191 | 71 | 19.934848 | 0.041079071530 |
| 2026-12-15 | 208 | 20723 | 1072 | 202 | 72 | 19.374242 | -0.003547286589 |
| 2026-12-16 | 251 | 25076 | 1108 | 224 | 72 | 27.407468 | 0.016455418031 |
| **total** | 4567 | 455627 | 18002 | 3473 | — | — | — |

### 2.5 DETERMINISM

`I recensus` (`logs/38-recensus.log`), no request:

```
frame-polymarket.jsonl 2a43d8b4d2e20ca0e146eabd068acc8dee753a691161c29b4eb14a10e4d70ec1 and 2a43d8b4d2e20ca0e146eabd068acc8dee753a691161c29b4eb14a10e4d70ec1: equal
census-polymarket.jsonl 89e6d14584edbd1cd85e6cdfc6114983871f12a6d58e44d52824b8b3d0eee35d and 89e6d14584edbd1cd85e6cdfc6114983871f12a6d58e44d52824b8b3d0eee35d: equal
DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte
```

`score`'s second run `unchanged … score.json 4936 bytes sha256 51b4b941…2e5445`; `pack`'s second run `unchanged` for
`release-set.json` and `release-notes.md`.

### 2.6 The score — every line

`I score` (`logs/39-score-1.log`), 16:10:25 UTC, its second run at 16:10:26 the same bytes. **The instant §3.1's push
reached `origin`:** 14:59:28 UTC (`logs/31-branch.log`), before `score`'s first run at 16:10:25 UTC.

```
label gate: frame and census as recorded; G-REHEARSAL and DETERMINISM passed; HEAD 1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2 on origin; this file e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7, committed
day 2026-12-01T00:00:00Z: 279 members in 107 series-days, weight 37.847944, mean money a share 0.050972518182
day 2026-12-02T00:00:00Z: 224 members in 73 series-days, weight 26.106710, mean money a share 0.057894226427
day 2026-12-03T00:00:00Z: 222 members in 73 series-days, weight 27.026515, mean money a share 0.011240897758
day 2026-12-04T00:00:00Z: 255 members in 79 series-days, weight 29.463131, mean money a share 0.042847788903
day 2026-12-05T00:00:00Z: 224 members in 72 series-days, weight 23.376623, mean money a share -0.006822033876
day 2026-12-06T00:00:00Z: 200 members in 67 series-days, weight 19.890221, mean money a share 0.030178754341
day 2026-12-07T00:00:00Z: 203 members in 74 series-days, weight 22.687879, mean money a share 0.011392403415
day 2026-12-08T00:00:00Z: 219 members in 79 series-days, weight 21.851887, mean money a share -0.007214304595
day 2026-12-09T00:00:00Z: 204 members in 80 series-days, weight 24.662121, mean money a share 0.002646063753
day 2026-12-10T00:00:00Z: 226 members in 87 series-days, weight 27.819742, mean money a share 0.038074668206
day 2026-12-11T00:00:00Z: 197 members in 69 series-days, weight 21.487879, mean money a share 0.037171659026
day 2026-12-12T00:00:00Z: 196 members in 73 series-days, weight 24.083333, mean money a share 0.014418109307
day 2026-12-13T00:00:00Z: 207 members in 66 series-days, weight 20.154401, mean money a share 0.037011807316
day 2026-12-14T00:00:00Z: 191 members in 71 series-days, weight 19.934848, mean money a share 0.041079071530
day 2026-12-15T00:00:00Z: 202 members in 72 series-days, weight 19.374242, mean money a share -0.003547286589
day 2026-12-16T00:00:00Z: 224 members in 72 series-days, weight 27.407468, mean money a share 0.016455418031
over 16 days: mean of the day means 0.023362485071 a share, variance 0.000447032872; t against 0 4.419868, against 0.01 2.528002; critical t 3.8219733888635387812 at 1/1200, 15 degrees of freedom; days above 0: 13
wrote /root/tz74-work/run/score.json 4936 bytes sha256 51b4b9413f64eb1c036fa4454f3f8524cbd5e317ce4f2bedbbc048f8492e5445
PM0, look 1 of 3, the maker's side of the favourite on Polymarket by days: EARN
```

### 2.7 The barred line — deciding nothing

```
barred: {"by_fee": {"None": [38, "-0.004664466528"], "culture_fees": [165, "0.015504580598"], "economics_fees": [90, "-0.008800501779"], "mentions_fees": [43, "0.051481206245"], "politics_fees": [31, "0.103153381186"], "tech_fees": [33, "0.060095887426"], "weather_fees": [3057, "0.023950363034"]}, "members": 3473, "members_mean_12": "0.023629810931"}
```

Members unweighted: `3,473`, mean `0.023629810931` a share. By fee type of at least 30 members: `weather_fees` `3,057`
members, `0.023950363034`; `culture_fees` `165`, `0.015504580598`; `economics_fees` `90`, `−0.008800501779`;
`mentions_fees` `43`, `0.051481206245`; no fee type `38`, `−0.004664466528`; `tech_fees` `33`, `0.060095887426`;
`politics_fees` `31`, `0.103153381186`. **Recorded, not a gate: 3,057 of the 3,473 members, 88.0 %, are weather
markets.**

### 2.8 The Release's assets

`I pack` (`logs/310-pack-1.log`, `logs/310-pack-2.log`): `PACK: 9 assets, 368502147 bytes, at commit
1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2; set sha256 936891762bc4fc6698f4bd1eab0af6929e22e50b127c61ec1abea6479157b2c4`.

| asset | bytes | SHA-256 |
|---|---|---|
| `tz74-frame-polymarket.jsonl.gz` | 1,089,152 | `2667d2a495633b165d5c490a45c7a14beedcdab45082499de8bb909cab8d378a` |
| `tz74-census-polymarket.jsonl.gz` | 556,178 | `6eeba7e0b5e973c49b54d02ff25fee142e6e91871fe296f7cf36fd9415418c3a` |
| `tz74-raw-frame-polymarket.jsonl.gz` | 192,132,963 | `8d7263c5c0780e1cbb9365a09071592e223fcb17154d7f38f9eab9eae8eb00d7` |
| `tz74-raw-census-polymarket.jsonl.gz` | 143,998,830 | `025eb211ee27232fc7f1e047e939f9a6ddce49b1e15f12fdab48d09a4d286a4a` |
| `tz74-rehearsal-raw-frame-polymarket.jsonl.gz` | 24,144,601 | `fcb09a18fe52d49b5f8eb1af444fd8af50ed4155fc63dde8fe07f9a67ec9c9fb` |
| `tz74-rehearsal-raw-census-polymarket.jsonl.gz` | 6,573,753 | `05e67985f7abfc66fc29b9cfd5038711179f1397dc9552e0b08e9cf3996d5e30` |
| `tz74-rehearsal-instrument.json` | 867 | `fbdf1776b130844ccf2284590505a1006d682172e177c91e800007ddf5f0ca5e` |
| `tz74-rehearsal-reference.json` | 867 | `fbdf1776b130844ccf2284590505a1006d682172e177c91e800007ddf5f0ca5e` |
| `tz74-score.json` | 4,936 | `51b4b9413f64eb1c036fa4454f3f8524cbd5e317ce4f2bedbbc048f8492e5445` |

### 2.9 The files this report names

| file | SHA-256 |
|---|---|
| `state.json` | `766def4ef56c07c484cc122e8cf73d32b7f6fd604cf8bf5334259e09fa1c26bd` |
| `read-ledger.jsonl` | `01944041e836b466d6559d634eb65c6d0203733cf803eb7f5e23dec6db229150` |
| `release-set.json` | `936891762bc4fc6698f4bd1eab0af6929e22e50b127c61ec1abea6479157b2c4` |
| `release-notes.md` | `b7f11efc893988379cd87ed8fae825b55c2f097fd2de5969cff9782b42cacdaf` |
| `verify.json` | `a8ad968e829ff401454106e251c7bcdefa8da2b9fdf625352b0a45f5b94e46ee` |
| `run/score.json` | `51b4b9413f64eb1c036fa4454f3f8524cbd5e317ce4f2bedbbc048f8492e5445` |
| `rehearsal/instrument.json` | `fbdf1776b130844ccf2284590505a1006d682172e177c91e800007ddf5f0ca5e` |
| `rehearsal/reference.json` | `fbdf1776b130844ccf2284590505a1006d682172e177c91e800007ddf5f0ca5e` |
| `run/frame-polymarket.jsonl` | `2a43d8b4d2e20ca0e146eabd068acc8dee753a691161c29b4eb14a10e4d70ec1` |
| `run/census-polymarket.jsonl` | `89e6d14584edbd1cd85e6cdfc6114983871f12a6d58e44d52824b8b3d0eee35d` |
| `stage/research/tz74-pm0-maker.py` | `e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7` |
| `stage/tz74-reference.py` | `ae383e3bd4bf8e352af4f483079a089350d703deabbac9a812d3f6c6674e367a` |
| `stage/research/tz56-k0-favourite.py` | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |

### 2.10 Peak memory, every mode (V15, recorded, not asserted)

`fingerprint` `34,807,808`; `number` `32,833,536`; `selftest` `42,668,032`; `still` `33,103,872` and `32,845,824`;
`scratch` `33,099,776`; `reclaim` of the scratch directories `33,890,304`; `probe` `36,249,600`; `rehearse` `43,372,544`;
`agree` `33,103,872`; `frame` `43,708,416`; `census` `45,318,144`; `recensus` `46,100,480`; `score` `40,312,832` and
`40,181,760`; `pack` `32,841,728` twice; `verify` `34,148,352`; §9's `reclaim` `34,873,344`. Every one under
`PEAK_BOUND` `65,679,360`; every mode `malloc tuned: True` and `opens, requests and processes refused: 0`. Each mode's
first `MemAvailable` read: `probe` `269,107,200`, `rehearse` `265,367,552`, `frame` `250,765,312`, `census`
`158,871,552` — `1,372,446` above the floor — each at or above `157,499,106` at its first read.

## 3. Publication

| item | value |
|---|---|
| branch | `tz-74-pm0-maker`, at `1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2` on `origin`, pushed 14:59:28 UTC |
| implementation commit | `1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2` — `research/tz74-pm0-maker.py` alone, `e7adb8c4…4921d7` |
| pull request | #72, `https://github.com/seahomebatumi-ai/btc-5m-twap/pull/72` (`gh pr create --fill`, `logs/31-pr.log`, `exit=0`), open, not merged |
| Release | `tz-74-pm0-inputs`, `https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-74-pm0-inputs`, published, not the latest |
| tag | `tz-74-pm0-inputs`, lightweight, at `1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2` |
| assets | nine, `368,502,147` bytes, §2.8 |

**B-UPLOAD** ran verbatim in the session (`logs/311-upload.log`): `exit=0`, `Fri Dec 18 04:10:57 PM UTC 2026`.

**G-UPLOAD, G-DOWNLOAD, G-TAG** — `I verify` (`logs/312-verify.log`), no credential, from 16:13:07 UTC, 130 s after
B-UPLOAD's date (the wait run as a background command, `logs/312-wait.log`, `Fri Dec 18 04:13:06 PM UTC 2026`). The
local hash (`pack`) and the downloaded hash (`verify`) of each asset:

| asset | local SHA-256 | API digest | download | equal |
|---|---|---|---|---|
| `tz74-frame-polymarket.jsonl.gz` | `2667d2a4…8d378a` | `sha256:2667d2a4…8d378a` | `1089152` bytes, True | yes |
| `tz74-census-polymarket.jsonl.gz` | `6eeba7e0…418c3a` | `sha256:6eeba7e0…418c3a` | `556178` bytes, True | yes |
| `tz74-raw-frame-polymarket.jsonl.gz` | `8d7263c5…eb00d7` | `sha256:8d7263c5…eb00d7` | `192132963` bytes, True | yes |
| `tz74-raw-census-polymarket.jsonl.gz` | `025eb211…286a4a` | `sha256:025eb211…286a4a` | `143998830` bytes, True | yes |
| `tz74-rehearsal-raw-frame-polymarket.jsonl.gz` | `fcb09a18…c9c9fb` | `sha256:fcb09a18…c9c9fb` | `24144601` bytes, True | yes |
| `tz74-rehearsal-raw-census-polymarket.jsonl.gz` | `05e67985…6d5e30` | `sha256:05e67985…6d5e30` | `6573753` bytes, True | yes |
| `tz74-rehearsal-instrument.json` | `fbdf1776…0ca5e` | `sha256:fbdf1776…0ca5e` | `867` bytes, True | yes |
| `tz74-rehearsal-reference.json` | `fbdf1776…0ca5e` | `sha256:fbdf1776…0ca5e` | `867` bytes, True | yes |
| `tz74-score.json` | `51b4b941…2e5445` | `sha256:51b4b941…2e5445` | `4936` bytes, True | yes |

```
tag tz-74-pm0-inputs on origin: [['1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2', 'refs/tags/tz-74-pm0-inputs']]; the pack's commit 1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2; the Release's target 1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2; assets beyond the set []
G-UPLOAD PASS: 9 of 9 assets by name, size, state and digest; G-DOWNLOAD PASS: 9 of 9 downloads, 368502147 bytes; G-TAG PASS: tz-74-pm0-inputs at 1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2
```

**Separation self-check** (contract §4.2; `logs/9-separation.log`, after `git fetch origin`):

```
$ git rev-list origin/main | grep -c 1c5f1f73a7c90c8b522ae11187f1cd233fbd92f2
0
$ git diff --name-only origin/main origin/tz-74-pm0-maker
research/tz74-pm0-maker.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(exit 1)
```

## 4. Gate

**§4.6, quoted:** EARN — the t of the day means against 0 at or above `3.8219733888635387812`; NO EARN — not EARN, and
the t of the day means against `1` cent a share at or below `−3.8219733888635387812`; UNDECIDABLE — neither. `α = 1/1200`
an answer at this look, `1/400` over item 256's three.

| quantity | value |
|---|---|
| days | 16 |
| mean of the day means | `0.0234` a share (`0.023362485071`) |
| variance of the day means, `N − 1` | `0.000447032872` |
| t against 0 | **`4.419868`** |
| t against `0.01` | `2.528002` |
| critical t, `1/1200`, 15 degrees of freedom | `3.8219733888635387812` |
| days above 0 | 13 of 16 |
| **reading** | **EARN** — `4.420 ≥ 3.822` |

**PASS for EARN.** **§1's decision it takes:** EARN — the Polymarket unit's TZ on the Stockholm host, map §9 row O4 step
(3): PM0's rule, a post-only bid joining the best bid in this domain and window at the venue's minimum size, held to
settlement, a fixed loss limit whose amount the Boss states then, L1's control and CANON PART IV's rules. TZ-74a and
TZ-74b, looks 2 and 3, are not needed for this rule. Per §1, "what a reading is, and is not": the EARN is the makers'
pool's fills at the prices and instants takers chose, not the fills a bid of ours would get — it opens a live step
that measures our own fills, and nothing else. **KM1 runs on whatever this reads.**

The other gates: G-PROBE PASS 2 of 2; G-REHEARSAL PASS 10 of 10; G-FRAME PASS 16 of 16 days; G-CENSUS PASS, every day
at least 10 members (the fewest 191); DETERMINISM PASS — `recensus` 2 of 2, `score` and `pack` second runs unchanged;
G-UPLOAD 9 of 9, G-DOWNLOAD 9 of 9, G-TAG PASS; G-STILL PASS.

## 5. Validation

| # | must print | printed | asserted |
|---|---|---|---|
| V1 | `FINGERPRINT PASS: revision 2026-12-17-a; anchors 6 of 6, 4 re-derived; rows 97: frozen 94 of 94 equal, tracked 2, reported 1` | the same (`logs/02-fingerprint.log`) | yes — `mode_fingerprint` stops at the first mismatch |
| V2 | `NUMBER PASS - 2 of 2` | the same (`logs/05-number.log`) | yes |
| V3 | `SELFTEST PASS: 67 of 67 checks`, then `SELFTEST PASS: 46 of 46 checks`; `opens, requests and processes refused: 0` | the same (`logs/32-selftest.log`), `exit=0` | yes |
| V4 | `G-PROBE PASS: 2 of 2 endpoints served and parsed` | the same (`logs/34-probe.log`) | yes |
| V5 | ten figure lines, `rehearsal: 10 figures and 4 kept-reply files written for agree`; the reference's ten lines; four `kept` lines, ten `G-REHEARSAL … equal` lines and `G-REHEARSAL PASS: 10 of 10 figures equal to the reference's on the same kept replies` | each, §2.1 (`logs/35-rehearse.log`, `logs/35-reference.log`, `logs/35-agree.log`) | yes |
| V6 | `now …Z, at or after 2026-12-18T12:00:00Z`; each day's pages and markets; rows by day, sixteen above 0; `G-FRAME PASS: every one of the 16 days holds rows` | `now 2026-12-18T15:04:20Z, at or after 2026-12-18T12:00:00Z`; sixteen day lines; rows by day 920 to 2,359; `G-FRAME PASS` (`logs/36-frame.log`) | yes |
| V7 | the fail-fast's line; members by day; `G-CENSUS PASS: <rows> rows read, every one of the 16 days with at least 10 members` | `census: 300 rows of 18002 in 68 s; 4105 s projected for all`; members by day 191 to 279; `G-CENSUS PASS: 18002 rows read, every one of the 16 days with at least 10 members` (`logs/37-census.log`) | yes |
| V8 | two `… equal` lines and `DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte` | the same (`logs/38-recensus.log`) | yes |
| V9 | `label gate: …`; sixteen `day …` lines; `over 16 days` with both t's and `critical t 3.8219733888635387812 at 1/1200, 15 degrees of freedom`; the barred line; `PM0, look 1 of 3, … : <reading>`; second run `unchanged …score.json` | each, §2.6 and §2.7; reading `EARN`; `unchanged /root/tz74-work/run/score.json 4936 bytes sha256 51b4b941…` (`logs/39-score-1.log`, `logs/39-score-2.log`) | yes |
| V10 | nine `asset` lines; `PACK: 9 assets, …`; the second run's `unchanged` lines | each (`logs/310-pack-1.log`, `logs/310-pack-2.log`) | yes |
| V11 | B-UPLOAD `exit=0` and its date | `exit=0`, `Fri Dec 18 04:10:57 PM UTC 2026` (`logs/311-upload.log`) | yes — the block's `&&` chain |
| V12 | nine `V` lines, `api True`, `download True`; `G-UPLOAD PASS: 9 of 9 … G-DOWNLOAD PASS: 9 of 9 … G-TAG PASS: tz-74-pm0-inputs at <commit>` | each, §3 (`logs/312-verify.log`) | yes |
| V13 | `G-STILL PASS` or `FAIL` with its cause | `G-STILL PASS: unchanged since 2026-12-18T14:59:41Z` (`logs/313-still.log`) | recorded, not asserted |
| V14 | `RECLAIM PASS: …`; `tz74-work exit=1` | `RECLAIM PASS: 68 files considered, 28 named by a report, 34 kept by name, 46 copied, 0 already held, 16 left to the Release tz-74-pm0-inputs that holds them; forensic store 3677 -> 3723 files`; `tz74-work exit=1` (§6 below has B-RECLAIM-OWN's output) | yes |
| V15 | `peak memory of this run: <n> bytes`; `malloc tuned: True`; `opens, requests and processes refused: 0` | every mode, §2.10 | the peak recorded, not asserted; refusals `0` in every mode |

**§3.13's closing reads** (`logs/313-host.log`, 16:13:45 UTC, epoch `1797610425`): `MemAvailable` `222884 kB`; `/dev/vda2`
`8,086,552,576` bytes available; the manifest path and `grep -c` `10` as at §0.3; `3.12.3`; the five units as §3.3
recorded them; `telemetry-watch.service` `disabled`; `du -sb` the recorder `2,094,384,334`, the reward book
`608,961,281`, the forensic store `898,989,574` at `3,677` files; `gh` `1`; worktrees the primary checkout,
`/root/btc-recorder-svc` and `/root/tz74-work/wt`. Refs (`logs/313-refs.log`): `390` lines — §0.5's `386` and
`refs/heads/tz-74-pm0-maker`, `refs/pull/72/head` at `1c5f1f73…`, `refs/pull/72/merge` and `refs/tags/tz-74-pm0-inputs`
at `1c5f1f73…`.

## 6. What could not be implemented as written

1. **§3.6's wait and `frame` ran in one background command**, the wait's output to `logs/36-wait.log` (`Fri Dec 18
   03:04:20 PM UTC 2026`, the instant already past), then `I frame` into `logs/36-frame.log`. The TZ names each a
   background command; they ran as one, in that order.
2. **The map's §3 units table reads `btc-rewardbook.service` "enabled, running" and its archive timer enabled; the host
   reads both `disabled` and `inactive`** at §0.3 and §3.13, as TZ-70's report already read them on 2026-12-16. §0.3
   prints the units with no threshold and G-STILL compares them to §3.3 alone, so nothing in this TZ turns on it; no
   journal was read (§2 item 3 allows it at §3.13 on a change alone, and G-STILL found none). Reported for the map.
3. **One working file was written to the session's scratchpad and moved out:** the Markdown fingerprint table built
   from `logs/02-fingerprint.log` was written first under the scratchpad, against §0.0, then moved to
   `logs/8-fp-table.md` at once; it holds only lines of that log. The by-day table of §2.4 is `logs/8-day-table.md`,
   built from the three logs it cites.
4. **Log names the TZ does not fix:** `logs/01-stage.log` (§0.1), `logs/05-refs-summary.log` (§0.5's counts by prefix
   and differing lines), `logs/31-branch.log` (§3.1's block), `logs/312-wait.log` (§3.12's wait) and
   `logs/9-separation.log` (contract §4.2).
5. **The memory gate's four rereads did not run:** the first read, `223,924,224` bytes, cleared the floor.
6. **B-RECLAIM-SCRATCH, B-UPLOAD and B-RECLAIM-OWN ran in the session**; the classifier refused none, so nothing was
   handed to the Boss.
7. `git commit` in the worktree printed git's notice that the committer identity, `root <root@vultr.guest>`, was
   configured automatically; the commit message is the TZ's, as dictated.

8. **§9 — reclaim** (`logs/9-reclaim.log`, forensic copy `/root/btc-forensics/tz74-work--logs--9-reclaim.log`):
   the worktree skipped, `no file but its HEAD's, and HEAD 1c5f1f73… is its upstream's`; sixteen files left to the
   Release by digest, and `RECLAIM PASS: 68 files considered, 28 named by a report, 34 kept by name, 46 copied, 0 already held, 16 left to the Release tz-74-pm0-inputs that holds them; forensic store 3677 -> 3723 files`. The forensic store holds the work tree's `46` files as
   `tz74-work--*`: the logs, `state.json`, `read-ledger.jsonl`, `release-set.json`, `release-notes.md`, `verify.json`,
   the frame and the census of `run/` and `recensus/`, and the three staged files. This report was finished from those
   copies. B-RECLAIM-OWN ran in the session verbatim, its output redirected to the session's scratchpad, the one
   exception §0.0 names.

**B-RECLAIM-OWN's output, whole:**

```
tz74-work exit=1
/root/btc-5m-twap       1529a42 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```
