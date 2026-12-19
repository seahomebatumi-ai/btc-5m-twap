# TZ-70a report — the capture host's SSH by key alone: HARDENED, G-SSH PASS 6 of 6

**TZ:** `CryptoTZ/TZ-70a-capture-host-ssh.md`, on `main` at `f4bb3fc`. **Executor model:** Claude Opus 5.5, the model
the TZ names. **Run:** 2026-12-19, 18:34 UTC (`EXECUTE`) to 18:45:42 UTC (§9 reclaim), on the capture host (Warsaw), in the session's own shell.

**For the Boss:** root on the capture host now logs in **by key alone**. sshd refuses every password, and the Boss's
Termius key is accepted. His first login after the change came by that key at 18:43:08 UTC. **His next action:** none on
this host. Any other device he used to log in by password now needs a key too. Vultr's console still takes root's
password.

**§1.6's row the run took:** **G-PRE `OPEN`, G-KEY `PROVEN`** → §3.4 at once (§3.3 not run) → **B-HARDEN `HARDENED`,
G-SSH PASS**: root by key alone, kept.

---

## 0. Fingerprint

- `main` at `f4bb3fc` after contract §1 step 1's pull. The TZ requires revision `2026-12-19-f` and says it ships at
  `b98f53c` in one upload. `b98f53c` carries revision `2026-12-19-e`. The upload landed as two
  commits on it: `c7564e4` (the map), then `f4bb3fc` (the TZ). The map reads revision `2026-12-19-f`.
- **Revision read:** `2026-12-19-f`, equal to the TZ's. **Anchors read from map §0:** `A1` `229a944f2d51`, `A2`
  `6c5089330629`, `A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4`
  `6ac6e10aeabc`, `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3`, each equal to the TZ's header. `A2`, `A4`, `A5` and `A6` were
  re-derived from their files by `I0 fingerprint`.
- `I0 fingerprint` (`logs/02-fingerprint.log`, SHA-256 `bc8bb34bb05eb0b611e23e344efad8bd7632692762946726aa92c05d1c0be27c`), asserted:

```
[2026-12-19T18:36:26Z] FINGERPRINT PASS: revision 2026-12-19-f; anchors 6 of 6, 4 re-derived; rows 99: frozen 96 of 96 equal, tracked 2, reported 1; literals 2 of 2 equal
```

**The map §0 table's 99 rows**, each in lines, bytes and SHA-256 as the fingerprint mode printed them. The
96 `frozen` rows were asserted equal, and the one `reported` row is the map itself, 1311 lines, 489903
bytes, SHA-256 `b1296a5f432bf4c909db3338d85b7dbc25185f1252375c92b7e86f29c40713a3`:

| path | lines | bytes | SHA-256 | status |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1311 | 489903 | `b1296a5f432bf4c909db3338d85b7dbc25185f1252375c92b7e86f29c40713a3` | reported |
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
| `research/tz74-pm0-maker.py` | 1097 | 64937 | `e7adb8c49e4b97fa0998d108a1fbd9cd463f63c2f18a8ae8ee8932a6004921d7` | frozen equal |
| `research/tz75-pm1-weather.py` | 1191 | 70766 | `a522a0bfcb4abe8858afde7ec6c160e919808d68a041722ba1c91c3a422634f1` | frozen equal |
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

- **Nothing was re-collected** and no capture's data was read except §0.3's counts: `df`, one `manifest.json` path and
  `grep -c` of the recorder's `runtime.jsonl`.
- **The instrument**, staged by §0.1's script verbatim (`logs/01-stage.log`, SHA-256 `129b70c4de0606018e4320422b73ffd6dcfbe362334f00f69dac33d189567db3`):

`logs/01-stage.log` — SHA-256 `129b70c4de0606018e4320422b73ffd6dcfbe362334f00f69dac33d189567db3`, 2 lines:

```
/root/tz70a-work/stage/research/tz70-capture-host-ssh.py 2256 117502 e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07
/root/tz70a-work/stage/research/tz70a-capture-host-ssh.py 979 56134 7867afad0350ebd244c146f38ff5639a5c3241ffd1c30979a20c5702935185a4
```

- **Read by the instrument on the host:** sshd's configuration in force (`sshd -T -C`) for root and each login
  account; `/etc/ssh/sshd_config` and its drop-ins; the methods sshd offers, by loopback probe; `/etc/passwd`,
  `/etc/group`; `/etc/shadow`, its password field's class only; root's and each login account's `authorized_keys` and
  `authorized_keys2`, by fingerprint; `btmp`/`btmp.1` counts; the journal's `sshd` acceptances. `ssh before` read the
  journal from 2026-10-08 16:48:44 in 158.9 s. `sudo -l -U` was run for each login account other than root.
- **Every log this report quotes, by SHA-256.** These are the work tree's files. §9 copied each one into
  `/root/btc-forensics/` as `tz70a-work--<path>` by exclusive create, and the report was finished from those copies:

| file | bytes | SHA-256 |
|---|---|---|
| `logs/00-worktree.log` | 110 | `11f9e3ea7227b4b2f0abf6e01a27e5ba2b46faaaba5bba1c5bb1dc9a31719e00` |
| `logs/01-stage.log` | 267 | `129b70c4de0606018e4320422b73ffd6dcfbe362334f00f69dac33d189567db3` |
| `logs/01-selftest.log` | 341 | `5ad7219e8a73b14884369820f82dfc48188fd0fb6f60ce228a0852799a0a4ea6` |
| `logs/02-fingerprint.log` | 18440 | `bc8bb34bb05eb0b611e23e344efad8bd7632692762946726aa92c05d1c0be27c` |
| `logs/03-host-gate.log` | 1908 | `81ad119faa0f9dea59ee402a4ac3e55041a9a785b664103963e9a0a490d43b70` |
| `logs/05-number.log` | 405 | `b3e8317ef2c4d84ff633c125388279a86a5296fb390fe202cdae6cf0a265c487` |
| `logs/05-refs.log` | 1827 | `c68f208a0fc7d1f8b3114e5fc7c7d28d9371076a44208974d4408048204faba3` |
| `logs/31-branch.log` | 1665 | `05113671673f0429af7e6f6f21221566fde529775ffc29b80e0601ec48595443` |
| `logs/31-pr.log` | 96 | `8e14e786208847251027fd53a6087057e169eca92a7643d47bb52fd02f3035b4` |
| `logs/32-ssh-before.log` | 6407 | `d055359a19526b7f4574d4c3885bef6e0adfce14e8e7972950ff24c5222ba2f3` |
| `logs/34-harden.log` | 1282 | `62b1a90289d62e466c8e5bcd99c78c65d3aafba3cd29c94a3b6a61f48fada6ee` |
| `logs/34-ssh-after.log` | 5208 | `b26ebcd5f1088d89979b0b1b856f80635c8afaf075ba2f9fefc89e9b902764a8` |
| `logs/35-await-after.log` | 433 | `80f1fa116c5e8414bebc66e72159ae8737e54e9dd9e210429ada57afa112c299` |
| `logs/36-scratch.log` | 1220 | `163042f1cc275ec5c1fa70d0e9d2ecfa1bc1ee854a6e7e5a3fe2e02b3b2ea0c1` |
| `logs/36-reclaim-scratch.log` | 932 | `cb08f60bee7dd85dc8b701d27b09c1e2d6af3dc73f7e66de7a96518f3758443e` |
| `logs/37-host.log` | 1806 | `ae5faac6408f7b6c30bb2e1eafa92f6940375ba97fedaa76f565f6426eaacda3` |
| `logs/37-refs.log` | 29634 | `b25a1a1e7ce1fabaea4f400a532f11a0d1605b4ddd44079f011d1fc504512819` |
| `logs/37-print.log` | 74 | `9bb86c6ef9e33b840f8a6369202665b410338f7854b0f1d14720150181cca5cd` |
| `state/ssh-before.json` | 24288 | `1aead475133c971a67be8a87db491e90bc6471658ef4ad96099efb5e6a972c5f` |
| `state/ssh-after.json` | 17995 | `8fe6392287ea65621de1d69cbd0a35e6b1ae9cc7225071d78672c96cf0df0412` |
| `state/harden.json` | 156 | `14fdfc38e2e0d2914210d24502ba7a42c1b553ad1d2a1748c0a7d634271ff0f0` |
| `state/await-after.json` | 96 | `57638a87ab74fefc40cad94f19a23520f9ae9f9ebd6aa45f82fc0b17cb889452` |
| `<S>/reclaim.log` | 4235 | `010daaf6a126bd578f548b286028e4c6c84c69cfbc446cdfca16fd6b5c7fbd60` |


## 2. Measurements

### 2.1 §0.3 — the host gate

`logs/03-host-gate.log` — SHA-256 `81ad119faa0f9dea59ee402a4ac3e55041a9a785b664103963e9a0a490d43b70`, 75 lines:

```
Sat Dec 19 06:36:33 PM UTC 2026
1797705393
1
MemTotal:         978640 kB
MemAvailable:     189276 kB
SwapTotal:       3174396 kB
SwapFree:        2455624 kB
2026-08-02 07:24:32
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8402399232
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

MainPID=2495523
Result=success
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-18 06:24:33 UTC

MainPID=2495552
Result=success
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-18 06:24:36 UTC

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
1012343741	/root/btc-forensics
3770
1
/usr/sbin/sshd
/usr/bin/ssh
/usr/bin/journalctl
/usr/bin/systemd-run
/usr/bin/sudo
OpenSSH_9.6p1 Ubuntu-3ubuntu13.20, OpenSSL 3.0.13 30 Jan 2024
drop-in exit=1
inactive
guard exit=4
/root/btc-5m-twap       f4bb3fc [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/27af6fb2-2e09-54b9-b683-41495522d921/scratchpad
total 36
drwx------  7 root root  4096 Dec 19 18:34 .
drwx------ 56 root root 12288 Dec 19 18:34 ..
drwx------  5 root root  4096 Dec 19 18:34 27af6fb2-2e09-54b9-b683-41495522d921
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  5 root root  4096 Dec 19 06:06 55f47e00-f7e5-527b-8d0b-1a3186e221b1
drwx------  3 root root  4096 Dec 19 18:34 8f8dcfd4-100e-4c2f-8cc5-9047d224ad00
drwx------  3 root root  4096 Dec 19 06:06 9ed11169-1116-47c7-8732-b2ced18d1bbe
```

H1 one `manifest.json` path · H2 `/dev/vda2`, `31612203008`, `grep -c` `10` · H3 `3.12.3` · H4 `1` login · H5 four paths
· H6 `drop-in exit=1`, `guard exit=4` · memory `MemAvailable` `189276` kB = `193,818,624` bytes ≥ `119,900,000` at the
first read (the four further reads not needed) · disk `avail` `8,402,399,232` ≥ `4,461,691,000`. **8 of 8 PASS.**

### 2.2 §3.2 — `ssh before`, every line

`logs/32-ssh-before.log` — SHA-256 `d055359a19526b7f4574d4c3885bef6e0adfce14e8e7972950ff24c5222ba2f3`, 55 lines:

```
Sat Dec 19 06:36:54 PM UTC 2026
[2026-12-19T18:36:54Z] TZ-70a tz70a-capture-host-ssh.py ssh before, python 3.12.3
[2026-12-19T18:39:34Z] SSH before sshd -t exit 0
[2026-12-19T18:39:34Z] SSH before in force for root, from an address outside: port 22
[2026-12-19T18:39:34Z] SSH before in force for root, from an address outside: permitrootlogin yes
[2026-12-19T18:39:34Z] SSH before in force for root, from an address outside: pubkeyauthentication yes
[2026-12-19T18:39:34Z] SSH before in force for root, from an address outside: passwordauthentication yes
[2026-12-19T18:39:34Z] SSH before in force for root, from an address outside: kbdinteractiveauthentication no
[2026-12-19T18:39:34Z] SSH before in force for root, from an address outside: authenticationmethods any
[2026-12-19T18:39:34Z] SSH before in force for root, from an address outside: usepam yes
[2026-12-19T18:39:34Z] SSH before in force for root, from an address outside: permitemptypasswords no
[2026-12-19T18:39:34Z] SSH before in force for root, from an address outside: authorizedkeysfile .ssh/authorized_keys .ssh/authorized_keys2
[2026-12-19T18:39:34Z] SSH before in force for root, from an address outside: maxauthtries 6
[2026-12-19T18:39:34Z] SSH before in force for ai_developer: passwordauthentication yes, kbdinteractiveauthentication no
[2026-12-19T18:39:34Z] SSH before in force for linuxuser: passwordauthentication yes, kbdinteractiveauthentication no
[2026-12-19T18:39:34Z] SSH before sshd_config: present; Include lines [(12, '/etc/ssh/sshd_config.d/*.conf')]; lines setting an authentication keyword [(71, 'kbdinteractiveauthentication', 'no'), (94, 'usepam', 'yes'), (132, 'permitrootlogin', 'yes')]; Match lines in sshd's files 0
[2026-12-19T18:39:34Z] SSH before the drop-ins' directory: ['50-cloud-init.conf']
[2026-12-19T18:39:34Z] SSH before drop-in 50-cloud-init.conf: file mode 0600 uid 0 bytes 27 sha256 6bf43c7543d384fe7c3442bd97b1c91b9da62b51521184b6c1e421a7ef8bac1d, read by sshd True, sets [('passwordauthentication', 'yes')]
[2026-12-19T18:39:34Z] SSH before Include of the drop-ins before every password keyword of sshd_config: True
[2026-12-19T18:39:34Z] SSH before /etc/ssh/sshd_config.d/00-btc-5m-twap.conf: absent; guard tz70a-ssh-revert.timer: inactive
[2026-12-19T18:39:34Z] SSH before ssh.service {'ActiveState': 'active', 'UnitFileState': 'enabled', 'MainPID': '1301404'}; ssh.socket {'ActiveState': 'inactive', 'UnitFileState': 'disabled'}
[2026-12-19T18:39:34Z] SSH before methods sshd offers root: ['publickey,password'] (read from loopback)
[2026-12-19T18:39:34Z] SSH before account root uid 0 shell /bin/bash password P
[2026-12-19T18:39:34Z] SSH before account linuxuser uid 1000 shell /bin/bash password L
[2026-12-19T18:39:34Z] SSH before account ai_developer uid 1001 shell /bin/bash password P
[2026-12-19T18:39:34Z] SSH before ai_developer's authorized_keys: 1 key lines
[2026-12-19T18:39:34Z] SSH before ai_developer's authorized_keys #1: ssh-ed25519 256 bits SHA256:nASn+RFUHI9m31HWQdGme4TYwyK2iikzajXVE7V5uQo, options no, comment yes
[2026-12-19T18:39:34Z] SSH before ai_developer's authorized_keys2: absent
[2026-12-19T18:39:34Z] SSH before linuxuser's authorized_keys: 0 key lines
[2026-12-19T18:39:34Z] SSH before linuxuser's authorized_keys2: absent
[2026-12-19T18:39:34Z] SSH before root's authorized_keys: 1 key lines
[2026-12-19T18:39:34Z] SSH before root's authorized_keys #1: ssh-ed25519 256 bits SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE, options no, comment yes
[2026-12-19T18:39:34Z] SSH before root's authorized_keys2: absent
[2026-12-19T18:39:34Z] SSH before /var/log/btmp: 256213 failed login records
[2026-12-19T18:39:34Z] SSH before /var/log/btmp.1: 533117 failed login records
[2026-12-19T18:39:34Z] SSH before the journal from 2026-10-08 16:48:44, read in 158.9 s: read
[2026-12-19T18:39:34Z] SSH before accepted root by password: 235 logins from 7 addresses, the first 2026-10-10T08:29:04Z, the last 2026-12-16T18:39:33Z
[2026-12-19T18:39:34Z] SSH before accepted root by publickey: 4 logins from 2 addresses, the first 2026-12-16T18:41:41Z, the last 2026-12-19T18:31:31Z
[2026-12-19T18:39:34Z] SSH before accepted root by the key SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE: 4 logins, the first 2026-12-16T18:41:41Z, the last 2026-12-19T18:31:31Z
[2026-12-19T18:39:34Z] SSH before accounts other than root that logged in by password: []
[2026-12-19T18:39:34Z] SSH before sshd accepts the Boss's key SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE for root: yes (asked of loopback)
[2026-12-19T18:39:34Z] SSH before root by a password from address 1, network 1: 39 logins, the first 2026-10-10T08:29:04Z, the last 2026-12-16T17:16:40Z
[2026-12-19T18:39:34Z] SSH before root by a password from address 2, network 1: 65 logins, the first 2026-10-10T19:24:10Z, the last 2026-12-16T17:38:51Z
[2026-12-19T18:39:34Z] SSH before root by a password from address 3, network 1: 45 logins, the first 2026-10-11T08:35:48Z, the last 2026-12-16T18:39:33Z
[2026-12-19T18:39:34Z] SSH before root by a password from address 4, network 1: 62 logins, the first 2026-10-21T09:23:27Z, the last 2026-12-16T17:32:34Z
[2026-12-19T18:39:34Z] SSH before root by a password from address 5, network 2: 18 logins, the first 2026-11-06T10:11:51Z, the last 2026-11-13T17:30:46Z
[2026-12-19T18:39:34Z] SSH before root by a password from address 6, network 3: 1 logins, 2026-11-06T20:05:47Z
[2026-12-19T18:39:34Z] SSH before root by a password from address 7, network 4: 5 logins, 2026-11-18T22:05:38Z, 2026-11-20T19:07:07Z, 2026-11-21T10:01:47Z, 2026-11-21T10:02:11Z, 2026-12-07T21:36:33Z
[2026-12-19T18:39:34Z] SSH before logins by a password since 2026-12-16T17:28:49Z: 4, from 3 addresses, the last 2026-12-16T18:39:33Z
[2026-12-19T18:39:34Z] SSH before account linuxuser as root: groups adm,cdrom,dip,linuxuser,lxd,plugdev,sudo, of them a way to root lxd,sudo; sudo 1 rules, by its password; its authorized keys changed 2026-04-13T13:41:52Z
[2026-12-19T18:39:34Z] SSH before account ai_developer as root: groups ai_developer,users, of them a way to root none; sudo no; its authorized keys changed 2026-07-10T14:17:44Z
[2026-12-19T18:39:34Z] G-PRE OPEN
[2026-12-19T18:39:34Z] G-KEY PROVEN: logins of root by the Boss's key since 2026-12-16T17:28:49Z: 4, the last 2026-12-19T18:31:31Z
[2026-12-19T18:39:34Z] PEAK 28909568 bytes; refused by the hooks 0; exit 0
ssh before exit=0
```

### 2.3 §3.3 — B-AWAIT

**Not run.** G-KEY read `PROVEN` at `ssh before`: 4 logins of root by the Boss's key since 2026-12-16T17:28:49Z, the
last 2026-12-19T18:31:31Z. §3.2 says to go to §3.4 at once. The first and second Russian texts of §3.3 were not sent.

### 2.4 §3.4 — B-HARDEN

Run by the Executor as a background command. **The session's classifier refused nothing**, so no paste was handed to
the Boss.

`logs/34-harden.log` — SHA-256 `62b1a90289d62e466c8e5bcd99c78c65d3aafba3cd29c94a3b6a61f48fada6ee`, 17 lines:

```
Sat Dec 19 06:39:49 PM UTC 2026
[2026-12-19T18:39:50Z] TZ-70a tz70a-capture-host-ssh.py harden , python 3.12.3
[2026-12-19T18:39:54Z] guard armed: in 600 s the drop-in is removed and sshd reloaded, unless this run stops it
[2026-12-19T18:39:54Z] the drop-in installed, file mode 0644 uid 0 bytes 367; sshd -t exit 0 
[2026-12-19T18:39:54Z] systemctl reload ssh.service exit 0 
[2026-12-19T18:39:55Z] sshd answers at read 1: root passwordauthentication no: yes
[2026-12-19T18:39:55Z] sshd answers at read 1: root kbdinteractiveauthentication no: yes
[2026-12-19T18:39:55Z] sshd answers at read 1: root permitrootlogin without-password: yes
[2026-12-19T18:39:55Z] sshd answers at read 1: root pubkeyauthentication yes: yes
[2026-12-19T18:39:55Z] sshd answers at read 1: linuxuser refused a password: yes
[2026-12-19T18:39:55Z] sshd answers at read 1: ai_developer refused a password: yes
[2026-12-19T18:39:55Z] sshd answers at read 1: publickey alone offered: yes
[2026-12-19T18:39:55Z] sshd answers at read 1: the Boss's key accepted: yes
[2026-12-19T18:39:55Z] the guard stopped exit 0 , now inactive; the drop-in file mode 0644 uid 0 bytes 367
[2026-12-19T18:39:55Z] B-HARDEN HARDENED exit=0
[2026-12-19T18:39:55Z] PEAK 29040640 bytes; refused by the hooks 0; exit 0
harden exit=0
```

`state/harden.json` (SHA-256 `14fdfc38e2e0d2914210d24502ba7a42c1b553ad1d2a1748c0a7d634271ff0f0`):

`state/harden.json` — SHA-256 `14fdfc38e2e0d2914210d24502ba7a42c1b553ad1d2a1748c0a7d634271ff0f0`, 7 lines:

```
{
 "ended": 1797705595.1588395,
 "guard_at": 1797705594.7504241,
 "reload_at": 1797705594.7593532,
 "started": 1797705590.1463163,
 "verdict": "HARDENED"
}
```

### 2.5 §3.4 — `ssh after`

`logs/34-ssh-after.log` — SHA-256 `b26ebcd5f1088d89979b0b1b856f80635c8afaf075ba2f9fefc89e9b902764a8`, 48 lines:

```
Sat Dec 19 06:39:55 PM UTC 2026
[2026-12-19T18:39:55Z] TZ-70a tz70a-capture-host-ssh.py ssh after, python 3.12.3
[2026-12-19T18:39:55Z] SSH after sshd -t exit 0
[2026-12-19T18:39:55Z] SSH after in force for root, from an address outside: port 22
[2026-12-19T18:39:55Z] SSH after in force for root, from an address outside: permitrootlogin without-password
[2026-12-19T18:39:55Z] SSH after in force for root, from an address outside: pubkeyauthentication yes
[2026-12-19T18:39:55Z] SSH after in force for root, from an address outside: passwordauthentication no
[2026-12-19T18:39:55Z] SSH after in force for root, from an address outside: kbdinteractiveauthentication no
[2026-12-19T18:39:55Z] SSH after in force for root, from an address outside: authenticationmethods any
[2026-12-19T18:39:55Z] SSH after in force for root, from an address outside: usepam yes
[2026-12-19T18:39:55Z] SSH after in force for root, from an address outside: permitemptypasswords no
[2026-12-19T18:39:55Z] SSH after in force for root, from an address outside: authorizedkeysfile .ssh/authorized_keys .ssh/authorized_keys2
[2026-12-19T18:39:55Z] SSH after in force for root, from an address outside: maxauthtries 6
[2026-12-19T18:39:55Z] SSH after in force for ai_developer: passwordauthentication no, kbdinteractiveauthentication no
[2026-12-19T18:39:55Z] SSH after in force for linuxuser: passwordauthentication no, kbdinteractiveauthentication no
[2026-12-19T18:39:55Z] SSH after sshd_config: present; Include lines [(12, '/etc/ssh/sshd_config.d/*.conf')]; lines setting an authentication keyword [(71, 'kbdinteractiveauthentication', 'no'), (94, 'usepam', 'yes'), (132, 'permitrootlogin', 'yes')]; Match lines in sshd's files 0
[2026-12-19T18:39:55Z] SSH after the drop-ins' directory: ['00-btc-5m-twap.conf', '50-cloud-init.conf']
[2026-12-19T18:39:55Z] SSH after drop-in 00-btc-5m-twap.conf: file mode 0644 uid 0 bytes 367 sha256 f3ad5696e2155fb053b6a6556fcb995892114e4daa939bab2317790e06fbca4b, read by sshd True, sets [('passwordauthentication', 'no'), ('kbdinteractiveauthentication', 'no'), ('permitrootlogin', 'prohibit-password')]
[2026-12-19T18:39:55Z] SSH after drop-in 50-cloud-init.conf: file mode 0600 uid 0 bytes 27 sha256 6bf43c7543d384fe7c3442bd97b1c91b9da62b51521184b6c1e421a7ef8bac1d, read by sshd True, sets [('passwordauthentication', 'yes')]
[2026-12-19T18:39:55Z] SSH after Include of the drop-ins before every password keyword of sshd_config: True
[2026-12-19T18:39:55Z] SSH after /etc/ssh/sshd_config.d/00-btc-5m-twap.conf: file mode 0644 uid 0 bytes 367; guard tz70a-ssh-revert.timer: inactive
[2026-12-19T18:39:55Z] SSH after ssh.service {'ActiveState': 'active', 'UnitFileState': 'enabled', 'MainPID': '1301404'}; ssh.socket {'ActiveState': 'inactive', 'UnitFileState': 'disabled'}
[2026-12-19T18:39:55Z] SSH after methods sshd offers root: ['publickey'] (read from loopback)
[2026-12-19T18:39:55Z] SSH after account root uid 0 shell /bin/bash password P
[2026-12-19T18:39:55Z] SSH after account linuxuser uid 1000 shell /bin/bash password L
[2026-12-19T18:39:55Z] SSH after account ai_developer uid 1001 shell /bin/bash password P
[2026-12-19T18:39:55Z] SSH after ai_developer's authorized_keys: 1 key lines
[2026-12-19T18:39:55Z] SSH after ai_developer's authorized_keys #1: ssh-ed25519 256 bits SHA256:nASn+RFUHI9m31HWQdGme4TYwyK2iikzajXVE7V5uQo, options no, comment yes
[2026-12-19T18:39:55Z] SSH after ai_developer's authorized_keys2: absent
[2026-12-19T18:39:55Z] SSH after linuxuser's authorized_keys: 0 key lines
[2026-12-19T18:39:55Z] SSH after linuxuser's authorized_keys2: absent
[2026-12-19T18:39:55Z] SSH after root's authorized_keys: 1 key lines
[2026-12-19T18:39:55Z] SSH after root's authorized_keys #1: ssh-ed25519 256 bits SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE, options no, comment yes
[2026-12-19T18:39:55Z] SSH after root's authorized_keys2: absent
[2026-12-19T18:39:55Z] SSH after /var/log/btmp: 256218 failed login records
[2026-12-19T18:39:55Z] SSH after /var/log/btmp.1: 533117 failed login records
[2026-12-19T18:39:55Z] SSH after sshd accepts the Boss's key SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE for root: yes (asked of loopback)
[2026-12-19T18:39:59Z] SSH after logins of root by the Boss's key since 2026-12-16T17:28:49Z: 4, the last 2026-12-19T18:31:31Z
[2026-12-19T18:39:59Z] SSH after since the change at 2026-12-19T18:39:54Z: logins of root by the Boss's key 0, logins of any account by a password 0
[2026-12-19T18:39:59Z] G-SSH K1 the drop-in at its SHA-256, 0644, root's: PASS
[2026-12-19T18:39:59Z] G-SSH K2 root, from an address outside: passwordauthentication no, kbdinteractiveauthentication no, permitrootlogin without-password, pubkeyauthentication yes: PASS
[2026-12-19T18:39:59Z] G-SSH K3 every login account refused a password: PASS
[2026-12-19T18:39:59Z] G-SSH K4 publickey alone offered: PASS
[2026-12-19T18:39:59Z] G-SSH K5 the guard inactive and sshd -t passing: PASS
[2026-12-19T18:39:59Z] G-SSH K6 the Boss's key accepted by sshd for root, and his login by it seen since it was added: PASS
[2026-12-19T18:39:59Z] G-SSH PASS: 6 of 6
[2026-12-19T18:39:59Z] PEAK 29175808 bytes; refused by the hooks 0; exit 0
ssh after exit=0
```

### 2.6 §3.5 — the Boss told, and `await after`

§3.5's Russian text was sent to the Boss as the turn's final message right after `await after` started. The log:

`logs/35-await-after.log` — SHA-256 `80f1fa116c5e8414bebc66e72159ae8737e54e9dd9e210429ada57afa112c299`, 7 lines:

```
Sat Dec 19 06:40:08 PM UTC 2026
[2026-12-19T18:40:08Z] TZ-70a tz70a-capture-host-ssh.py await after, python 3.12.3
[2026-12-19T18:40:08Z] AWAIT after: root's logins after 2026-12-19T18:39:54Z, for at most 900 s
[2026-12-19T18:43:09Z] AWAIT after: a login of root by the Boss's key at 2026-12-19T18:43:08Z
[2026-12-19T18:43:09Z] AWAIT KEY exit=0
[2026-12-19T18:43:09Z] PEAK 29175808 bytes; refused by the hooks 0; exit 0
await exit=0
```

### 2.7 §3.6 — `scratch` and B-RECLAIM-SCRATCH

`logs/36-scratch.log` — SHA-256 `163042f1cc275ec5c1fa70d0e9d2ecfa1bc1ee854a6e7e5a3fe2e02b3b2ea0c1`, 12 lines:

```
[2026-12-19T18:40:08Z] TZ-70a tz70a-capture-host-ssh.py scratch /tmp/claude-0/-root-btc-5m-twap/27af6fb2-2e09-54b9-b683-41495522d921, python 3.12.3
[2026-12-19T18:40:08Z] running 1479557 started 2026-12-10T13:35:57Z claude
[2026-12-19T18:40:08Z] running 1479567 started 2026-12-10T13:35:59Z claude
[2026-12-19T18:40:08Z] running 1479594 started 2026-12-10T13:36:00Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-19T18:40:08Z] running 1479620 started 2026-12-10T13:36:02Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-19T18:40:08Z] running 2685284 started 2026-12-19T18:34:46Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-19T18:40:08Z] 32911952-a537-47a1-a09b-97a7f24164f4 born 2026-12-10T13:36:02Z: live, process [1479557, 1479567, 1479594, 1479620]
[2026-12-19T18:40:08Z] 55f47e00-f7e5-527b-8d0b-1a3186e221b1 born 2026-12-19T06:06:42Z: earlier
[2026-12-19T18:40:08Z] 8f8dcfd4-100e-4c2f-8cc5-9047d224ad00 born 2026-12-19T18:34:46Z: live, process [2685284]
[2026-12-19T18:40:08Z] 9ed11169-1116-47c7-8732-b2ced18d1bbe born 2026-12-19T06:06:42Z: earlier
[2026-12-19T18:40:08Z] PEAK 29171712 bytes; refused by the hooks 0; exit 0
scratch exit=0
```

The session's own directory, `27af6fb2-2e09-54b9-b683-41495522d921`, is the argument. `scratch` named two directories
earlier, and B-RECLAIM-SCRATCH ran for those two in the session:

`logs/36-reclaim-scratch.log` — SHA-256 `cb08f60bee7dd85dc8b701d27b09c1e2d6af3dc73f7e66de7a96518f3758443e`, 8 lines:

```
Sat Dec 19 06:40:20 PM UTC 2026
[2026-12-19T18:40:20Z] TZ-70a tz70a-capture-host-ssh.py reclaim /tmp/claude-0/-root-btc-5m-twap/55f47e00-f7e5-527b-8d0b-1a3186e221b1 /tmp/claude-0/-root-btc-5m-twap/9ed11169-1116-47c7-8732-b2ced18d1bbe, python 3.12.3
[2026-12-19T18:40:20Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/55f47e00-f7e5-527b-8d0b-1a3186e221b1, an earlier session's directory of 17 files: nothing of it is kept
[2026-12-19T18:40:20Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/9ed11169-1116-47c7-8732-b2ced18d1bbe, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-19T18:40:20Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3770 -> 3770 files
[2026-12-19T18:40:20Z] PEAK 29179904 bytes; refused by the hooks 0; exit 0
/tmp/claude-0/-root-btc-5m-twap/55f47e00-f7e5-527b-8d0b-1a3186e221b1 exit=1
/tmp/claude-0/-root-btc-5m-twap/9ed11169-1116-47c7-8732-b2ced18d1bbe exit=1
```

### 2.8 §3.7 — the closing reads

`logs/37-host.log` — SHA-256 `ae5faac6408f7b6c30bb2e1eafa92f6940375ba97fedaa76f565f6426eaacda3`, 74 lines:

```
Sat Dec 19 06:43:21 PM UTC 2026
1797705801
1
MemTotal:         978640 kB
MemAvailable:     249320 kB
SwapTotal:       3174396 kB
SwapFree:        2302536 kB
2026-08-02 07:24:32
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8372457472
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

MainPID=2495523
Result=success
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-18 06:24:33 UTC

MainPID=2495552
Result=success
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-18 06:24:36 UTC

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
1012343741	/root/btc-forensics
3770
1
/usr/sbin/sshd
/usr/bin/ssh
/usr/bin/journalctl
/usr/bin/systemd-run
/usr/bin/sudo
OpenSSH_9.6p1 Ubuntu-3ubuntu13.20, OpenSSL 3.0.13 30 Jan 2024
drop-in exit=0
inactive
guard exit=4
/root/btc-5m-twap       f4bb3fc [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz70a-work/wt     ddeff56 [tz-70a-capture-host-ssh]
/tmp/claude-0/-root-btc-5m-twap/27af6fb2-2e09-54b9-b683-41495522d921/scratchpad
total 28
drwx------  5 root root  4096 Dec 19 18:40 .
drwx------ 56 root root 12288 Dec 19 18:34 ..
drwx------  5 root root  4096 Dec 19 18:34 27af6fb2-2e09-54b9-b683-41495522d921
drwx------  3 root root  4096 Dec 10 13:36 32911952-a537-47a1-a09b-97a7f24164f4
drwx------  3 root root  4096 Dec 19 18:34 8f8dcfd4-100e-4c2f-8cc5-9047d224ad00
```

`drop-in exit=0` (B-HARDEN read `HARDENED`); `guard exit=4`; the forensic store at `3770` files before §9 and `3794` after it; the worktree
`/root/tz70a-work/wt` still listed, as §9 removes it.

`logs/37-refs.log` (SHA-256 `b25a1a1e7ce1fabaea4f400a532f11a0d1605b4ddd44079f011d1fc504512819`), `git ls-remote origin` — its line for the branch:

```
ddeff5633cfc302318319fd59c25331fd0dc0403	refs/heads/tz-70a-capture-host-ssh
```

### 2.9 §9 — B-RECLAIM-OWN

`<S>/reclaim.log` — `/tmp/claude-0/-root-btc-5m-twap/27af6fb2-2e09-54b9-b683-41495522d921/scratchpad/reclaim.log`, SHA-256 `010daaf6a126bd578f548b286028e4c6c84c69cfbc446cdfca16fd6b5c7fbd60`, 32 lines:

```
Sat Dec 19 06:45:42 PM UTC 2026
[2026-12-19T18:45:42Z] TZ-70a tz70a-capture-host-ssh.py reclaim /root/tz70a-work, python 3.12.3
[2026-12-19T18:45:42Z] reclaim: /root/tz70a-work/wt skipped: no file but its HEAD's, and HEAD ddeff5633cfc302318319fd59c25331fd0dc0403 is its upstream's
[2026-12-19T18:45:42Z] R copied 11f9e3ea7227b4b2f0abf6e01a27e5ba2b46faaaba5bba1c5bb1dc9a31719e00 /root/btc-forensics/tz70a-work--logs--00-worktree.log
[2026-12-19T18:45:42Z] R copied 5ad7219e8a73b14884369820f82dfc48188fd0fb6f60ce228a0852799a0a4ea6 /root/btc-forensics/tz70a-work--logs--01-selftest.log
[2026-12-19T18:45:42Z] R copied 129b70c4de0606018e4320422b73ffd6dcfbe362334f00f69dac33d189567db3 /root/btc-forensics/tz70a-work--logs--01-stage.log
[2026-12-19T18:45:42Z] R copied bc8bb34bb05eb0b611e23e344efad8bd7632692762946726aa92c05d1c0be27c /root/btc-forensics/tz70a-work--logs--02-fingerprint.log
[2026-12-19T18:45:42Z] R copied 81ad119faa0f9dea59ee402a4ac3e55041a9a785b664103963e9a0a490d43b70 /root/btc-forensics/tz70a-work--logs--03-host-gate.log
[2026-12-19T18:45:42Z] R copied b3e8317ef2c4d84ff633c125388279a86a5296fb390fe202cdae6cf0a265c487 /root/btc-forensics/tz70a-work--logs--05-number.log
[2026-12-19T18:45:42Z] R copied c68f208a0fc7d1f8b3114e5fc7c7d28d9371076a44208974d4408048204faba3 /root/btc-forensics/tz70a-work--logs--05-refs.log
[2026-12-19T18:45:42Z] R copied 05113671673f0429af7e6f6f21221566fde529775ffc29b80e0601ec48595443 /root/btc-forensics/tz70a-work--logs--31-branch.log
[2026-12-19T18:45:42Z] R copied 8e14e786208847251027fd53a6087057e169eca92a7643d47bb52fd02f3035b4 /root/btc-forensics/tz70a-work--logs--31-pr.log
[2026-12-19T18:45:42Z] R copied d055359a19526b7f4574d4c3885bef6e0adfce14e8e7972950ff24c5222ba2f3 /root/btc-forensics/tz70a-work--logs--32-ssh-before.log
[2026-12-19T18:45:42Z] R copied 62b1a90289d62e466c8e5bcd99c78c65d3aafba3cd29c94a3b6a61f48fada6ee /root/btc-forensics/tz70a-work--logs--34-harden.log
[2026-12-19T18:45:42Z] R copied b26ebcd5f1088d89979b0b1b856f80635c8afaf075ba2f9fefc89e9b902764a8 /root/btc-forensics/tz70a-work--logs--34-ssh-after.log
[2026-12-19T18:45:42Z] R copied 80f1fa116c5e8414bebc66e72159ae8737e54e9dd9e210429ada57afa112c299 /root/btc-forensics/tz70a-work--logs--35-await-after.log
[2026-12-19T18:45:42Z] R copied cb08f60bee7dd85dc8b701d27b09c1e2d6af3dc73f7e66de7a96518f3758443e /root/btc-forensics/tz70a-work--logs--36-reclaim-scratch.log
[2026-12-19T18:45:42Z] R copied 163042f1cc275ec5c1fa70d0e9d2ecfa1bc1ee854a6e7e5a3fe2e02b3b2ea0c1 /root/btc-forensics/tz70a-work--logs--36-scratch.log
[2026-12-19T18:45:42Z] R copied ae5faac6408f7b6c30bb2e1eafa92f6940375ba97fedaa76f565f6426eaacda3 /root/btc-forensics/tz70a-work--logs--37-host.log
[2026-12-19T18:45:42Z] R copied 9bb86c6ef9e33b840f8a6369202665b410338f7854b0f1d14720150181cca5cd /root/btc-forensics/tz70a-work--logs--37-print.log
[2026-12-19T18:45:42Z] R copied b25a1a1e7ce1fabaea4f400a532f11a0d1605b4ddd44079f011d1fc504512819 /root/btc-forensics/tz70a-work--logs--37-refs.log
[2026-12-19T18:45:42Z] R copied e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07 /root/btc-forensics/tz70a-work--stage--research--tz70-capture-host-ssh.py
[2026-12-19T18:45:42Z] R copied 7867afad0350ebd244c146f38ff5639a5c3241ffd1c30979a20c5702935185a4 /root/btc-forensics/tz70a-work--stage--research--tz70a-capture-host-ssh.py
[2026-12-19T18:45:42Z] R copied 57638a87ab74fefc40cad94f19a23520f9ae9f9ebd6aa45f82fc0b17cb889452 /root/btc-forensics/tz70a-work--state--await-after.json
[2026-12-19T18:45:42Z] R copied 14fdfc38e2e0d2914210d24502ba7a42c1b553ad1d2a1748c0a7d634271ff0f0 /root/btc-forensics/tz70a-work--state--harden.json
[2026-12-19T18:45:42Z] R copied 8fe6392287ea65621de1d69cbd0a35e6b1ae9cc7225071d78672c96cf0df0412 /root/btc-forensics/tz70a-work--state--ssh-after.json
[2026-12-19T18:45:42Z] R copied 1aead475133c971a67be8a87db491e90bc6471658ef4ad96099efb5e6a972c5f /root/btc-forensics/tz70a-work--state--ssh-before.json
[2026-12-19T18:45:42Z] RECLAIM PASS: 24 files considered, 24 copied, 0 already held; the forensic store 3770 -> 3794 files
[2026-12-19T18:45:42Z] PEAK 29036544 bytes; refused by the hooks 0; exit 0
tz70a-work exit=1
/root/btc-5m-twap       f4bb3fc [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

### 2.10 Every mode's peak and refusals (V13)

| log | PEAK bytes | refused by the hooks | exit |
|---|---|---|---|
| `logs/01-selftest.log` | 28905472 | 0 | 0 |
| `logs/02-fingerprint.log` | 30478336 | 0 | 0 |
| `logs/05-number.log` | 28774400 | 0 | 0 |
| `logs/05-refs.log` | 28774400 | 0 | 0 |
| `logs/32-ssh-before.log` | 28909568 | 0 | 0 |
| `logs/34-harden.log` | 29040640 | 0 | 0 |
| `logs/34-ssh-after.log` | 29175808 | 0 | 0 |
| `logs/35-await-after.log` | 29175808 | 0 | 0 |
| `logs/36-scratch.log` | 29171712 | 0 | 0 |
| `logs/36-reclaim-scratch.log` | 29179904 | 0 | 0 |

## 3. Publication

- **Branch** `tz-70a-capture-host-ssh`, one commit, **`ddeff5633cfc302318319fd59c25331fd0dc0403`**, holding
  `research/tz70a-capture-host-ssh.py` alone: 979 lines, `0` deleted, SHA-256
  `7867afad0350ebd244c146f38ff5639a5c3241ffd1c30979a20c5702935185a4`, equal to Appendix A and §0.1's table. It was pushed
  through the URL's own credential (`push exit=0`), and `ls-remote` names `ddeff56…`. It was pushed before any mode whose
  output a Validation row compares ran from the worktree.
- **Pull request:** https://github.com/seahomebatumi-ai/btc-5m-twap/pull/74, `--base main --head
  tz-70a-capture-host-ssh --fill`. **Not merged.**
- **No Release**: the TZ calls for none (§2 item 9).
- §3.1's log:

`logs/31-branch.log` — SHA-256 `05113671673f0429af7e6f6f21221566fde529775ffc29b80e0601ec48595443`, 32 lines:

```
Preparing worktree (new branch 'tz-70a-capture-host-ssh')
branch 'tz-70a-capture-host-ssh' set up to track 'origin/main'.
HEAD is now at f4bb3fc Add files via upload
7867afad0350ebd244c146f38ff5639a5c3241ffd1c30979a20c5702935185a4  /root/tz70a-work/wt/research/tz70a-capture-host-ssh.py
e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07  /root/tz70a-work/wt/research/tz70-capture-host-ssh.py
[tz-70a-capture-host-ssh ddeff56] TZ-70a: the capture host's SSH by key alone - research/tz70a-capture-host-ssh.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 1 file changed, 979 insertions(+)
 create mode 100644 research/tz70a-capture-host-ssh.py
979	0	research/tz70a-capture-host-ssh.py
remote: 
remote: Create a pull request for 'tz-70a-capture-host-ssh' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-70a-capture-host-ssh        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-70a-capture-host-ssh -> tz-70a-capture-host-ssh
branch 'tz-70a-capture-host-ssh' set up to track 'origin/tz-70a-capture-host-ssh'.
push exit=0
Sat Dec 19 06:36:43 PM UTC 2026
ddeff5633cfc302318319fd59c25331fd0dc0403	refs/heads/tz-70a-capture-host-ssh
```

`logs/31-pr.log` — SHA-256 `8e14e786208847251027fd53a6087057e169eca92a7643d47bb52fd02f3035b4`, 3 lines:

```
Warning: 1 uncommitted change
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/74
pr exit=0
```

- **Contract §4.2 separation self-check**, verbatim:

```
$ git rev-list origin/main | grep -c ddeff5633cfc302318319fd59c25331fd0dc0403
0
$ git diff --name-only origin/main origin/tz-70a-capture-host-ssh
research/tz70a-capture-host-ssh.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
(nothing; grep exit=1)
```

## 4. Gate

| gate | PASS | read | result |
|---|---|---|---|
| §0 | `FINGERPRINT PASS`; H1 to H6, memory and disk; `NUMBER PASS - 2 of 2`; the branch absent; both self-tests | `FINGERPRINT PASS …`; 8 of 8; `NUMBER PASS - 2 of 2`; `refs/heads/tz-70a-capture-host-ssh absent`; `144 of 144`, `80 of 80` | **PASS** |
| **G-PRE** | `OPEN` or `KEYONLY` | `G-PRE OPEN` | **PASS** |
| **G-KEY** | `PROVEN` | `G-KEY PROVEN`: 4 logins of root by the key since 2026-12-16T17:28:49Z, the last 2026-12-19T18:31:31Z | **PASS** |
| **B-HARDEN** | `B-HARDEN HARDENED exit=0` | `B-HARDEN HARDENED exit=0` at 18:39:55, sshd's 8 answers all held at read 1 of 5 | **PASS** |
| **G-SSH** | `6 of 6` | `G-SSH PASS: 6 of 6` | **PASS** |
| **G-PRINT** | three `exit=1` | `G-PRINT IPv4 grep exit=1`, `G-PRINT hash grep exit=1`, `G-PRINT key grep exit=1` | **PASS** |

**§1.6's row:** G-PRE `OPEN`, G-KEY `PROVEN` → §3.4 at once → **B-HARDEN `HARDENED`, G-SSH PASS — root by key alone,
kept.** The verdict this TZ exists for. `await after`: `AWAIT KEY exit=0`, recorded and judging nothing.

**Kept on the host:** `/etc/ssh/sshd_config.d/00-btc-5m-twap.conf`, `0644`, root's, 367 bytes, SHA-256
`f3ad5696e2155fb053b6a6556fcb995892114e4daa939bab2317790e06fbca4b`, which is TZ-70's `SSHD_SHA256` (the fingerprint's
`LITERAL SSHD_SHA256 … equal`). sshd was reloaded once, at 18:39:54 UTC. `tz70a-ssh-revert.timer` was armed at 18:39:54
and stopped at 18:39:55, and reads inactive. **The way back** (TZ §1.4), from Vultr's console: `rm
/etc/ssh/sshd_config.d/00-btc-5m-twap.conf && systemctl reload ssh.service`.

**Read for the verdict, judging nothing** (§1.3):
- **root by a password, by address:** 235 logins from 7 addresses in 4 networks, 2026-10-10 to 2026-12-16. Addresses 1
  to 4, all in network 1, made 211 of them, the last on 2026-12-16. Address 5 (network 2) made 18, from 2026-11-06 to
  2026-11-13. Address 6 (network 3) made **1**, at 2026-11-06T20:05:47Z. Address 7 (network 4) made **5**, at
  2026-11-18T22:05:38Z, 2026-11-20T19:07:07Z, 2026-11-21T10:01:47Z, 2026-11-21T10:02:11Z and 2026-12-07T21:36:33Z. No
  log of this run says whose those logins were.
- **logins by a password since the key was added:** 4, from 3 addresses, the last 2026-12-16T18:39:33Z. None since the
  change at 18:39:54 on 2026-12-19.
- **root by the Boss's key:** 4 logins before the run, from 2026-12-16T18:41:41Z to 2026-12-19T18:31:31Z, and one after
  the change, at 18:43:08.
- **other accounts as root:** `linuxuser` is in groups `lxd` and `sudo`, both a way to root, with 1 sudo rule by its
  password. Its password is locked (`L`) and it has no key. `ai_developer` has no group that is a way to root and no sudo,
  a password (`P`), one ED25519 key `SHA256:nASn+RFU…` (keys file changed 2026-07-10T14:17:44Z), and no login in the
  journal. Its password is now refused by sshd (K3).
- `btmp` 256,213 → 256,218 failed records during the run; `btmp.1` 533,117.

## 5. Validation

| V | what | count / line | asserted |
|---|---|---|---|
| V1 | §0.1's script | 2 lines, each path, lines, bytes and SHA-256 equal to §0.1's table | yes (the script's asserts) |
| V2 | `I0 selftest` | `[2026-12-19T18:35:47Z] SELFTEST PASS: 144 checks, 144 passed; refused by the hook: 0` / `[2026-12-19T18:36:20Z] SELFTEST PASS: 80 checks, 80 passed; refused by the hooks: 0` | yes |
| V3 | `I0 fingerprint` | `[2026-12-19T18:36:26Z] FINGERPRINT PASS: revision 2026-12-19-f; anchors 6 of 6, 4 re-derived; rows 99: frozen 96 of 96 equal, tracked 2, reported 1; literals 2 of 2 equal` | yes |
| V4 | §0.3 | H1–H6, memory, disk: 8 of 8 | yes — read against the TZ's thresholds by the Executor; a failure would have been BLOCKED |
| V5 | `I0 number`, `I0 refs` | `[2026-12-19T18:36:26Z] NUMBER PASS - 2 of 2` / `[2026-12-19T18:36:27Z] REFS 392 lines; refs/heads/tz-70a-capture-host-ssh absent` | yes |
| V6 | §3.1 | both hashes equal §0.1's; `--numstat` `979 0 research/tz70a-capture-host-ssh.py`; PR #74 opened | yes |
| V7 | `ssh before` | `[2026-12-19T18:39:34Z] G-PRE OPEN` / `[2026-12-19T18:39:34Z] G-KEY PROVEN: logins of root by the Boss's key since 2026-12-16T17:28:49Z: 4, the last 2026-12-19T18:31:31Z` / `ssh before exit=0` | read |
| V8 | B-AWAIT | not run (G-KEY `PROVEN`) | — |
| V9 | B-HARDEN, `ssh after` | `[2026-12-19T18:39:55Z] B-HARDEN HARDENED exit=0` / `[2026-12-19T18:39:59Z] G-SSH PASS: 6 of 6` | read |
| V10 | `await after` | `[2026-12-19T18:43:09Z] AWAIT KEY exit=0` | recorded |
| V11 | `I scratch`, B-RECLAIM-SCRATCH | 2 earlier directories named, `[2026-12-19T18:40:20Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3770 -> 3770 files`, each `test -e` `exit=1` | yes |
| V12 | §3.7 | §0.3's reads again; G-PRINT three `exit=1` | G-PRINT, yes |
| V13 | every mode | `refused by the hooks 0` and `PEAK` < `50,000,000` in every row of §2.10 | recorded |
| V14 | §9 | `[2026-12-19T18:45:42Z] RECLAIM PASS: 24 files considered, 24 copied, 0 already held; the forensic store 3770 -> 3794 files`; `tz70a-work exit=1`; the worktree list | yes |

## 6. What could not be implemented as written

1. **The map's upload commit.** The TZ header says revision `2026-12-19-f` ships "in one upload onto `main` at
   `b98f53c`". On `origin/main` the map came as `c7564e4` ("Update SYSTEM-MAP.md") and the TZ as `f4bb3fc` ("Add files via
   upload"), `c7564e4`'s parent `b98f53c`, `f4bb3fc`'s `c7564e4`. The revision string, the
   anchors and all 96 `frozen` rows match, so the fingerprint gate passed.
2. **§0.0's own log.** `mkdir` prints nothing on success, so `logs/00-worktree.log` holds the command and `exit=0`, written
   by `echo` after the command ran.
3. **Waiting.** The self-test, `ssh before`, B-HARDEN with `ssh after`, and `await after` ran as background commands,
   with the harness's `7,200,000` ms limit. The Executor waited on them with Claude Code's `Monitor` tool, which polls the
   log with `until grep …; do sleep …; done`. No foreground `sleep` was used. `fingerprint`, `number`, `refs`, `scratch`
   and `reclaim` ran in the foreground, because the TZ requires no background run for them and each took seconds.
4. **G-PRINT's own log.** §3.7's command writes `logs/37-print.log` by redirection, so that file was empty while its
   `grep`s ran and G-PRINT did not read its final text. Its three lines hold no match by construction.
5. **The implementation commit and the pull request** carry §3.1's commit message verbatim and `gh pr create --fill`'s
   body. Neither has any other text.
6. **The journal's start moved.** `ssh before` read the journal from 2026-10-08 16:48:44. TZ-70 read it from
   2026-10-06, so root's password logins read 235 here against TZ-70's 244. This is a measurement, not a deviation of
   the run.
7. Nothing else.
