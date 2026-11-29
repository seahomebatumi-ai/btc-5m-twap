# TZ-59b report — K2's unit: G-DEPLOY PASS — G-LOGINS 5 of 5 with the Boss's own login admitted and the image's 159 sessions dated before the boot; installed on the Kalshi host, G-READY 6 of 6, G-PROVE PASS on its first position, the Boss's «Стоп» in 51.2 s, G-HOLD, G-UNIT and G-LIVE PASS; the unit runs

**Status: G-DEPLOY PASS.** Executor model: Claude Opus 5.5, as the TZ names. Run begun 2026-11-29T11:41:20Z
(`ready=1`, second 42080 of a Sunday); B-DEPLOY ended `exit=0` at 2026-11-29T12:07:31Z; closing reads to 12:09 UTC.
`k2-bot.service` is enabled and active on the Kalshi host and buys K2's favourites under the 50 USD ceiling.

## 0. Fingerprint

Required System Map revision `2026-11-29-d`; `SYSTEM-MAP.md` §0 reads `2026-11-29-d`. The anchors in map §0 equal the
ones the TZ header requires: `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3`
`0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5`
`0f6c90451cbd`, `A6` `729f0bcdbee3`. `I0 fingerprint` re-derived `A2`, `A4`, `A5` and `A6` as the first 12 hex
characters of their files' SHA-256. Primary checkout at `origin/main` `1015abcfbec3c9a1a584252c22df4d9982a404fe`
after contract §1's pull.

`I0 fingerprint` (`logs/02-fingerprint.log`, asserted) printed
`FINGERPRINT PASS: revision 2026-11-29-d; anchors 6 of 6, 4 re-derived; rows 77: frozen 74 of 74 equal, tracked 2, reported 1`;
`I fingerprint` from the branch worktree (`logs/12-fingerprint.log`) printed the same line at 11:43:09Z.

`SYSTEM-MAP.md` — 1,185 lines, 263,255 bytes, `a7bc0d157feb8d8bb237908594e4b2c188739b51fcea7430cf38b4534f2ffb32`
(the `reported` row).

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
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | frozen equal | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `research/tz57-k0-poly-second-look.py` | 751 | 40,826 | frozen equal | `8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942` |
| `research/tz58-kalshi-host.py` | 2,359 | 118,906 | frozen equal | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` |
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
| `guard/liq-guard.py` | 2,772 | 148,628 | frozen equal | `6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a` |
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | frozen equal | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` |
| `advisor/adv3.py` | 895 | 51,834 | frozen equal | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | frozen equal | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` |
| `advisor/selftest-adv3.py` | 256 | 19,111 | frozen equal | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` |
| `.gitignore` | 5 | 252 | tracked | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` |

76 rows

## 1. Input

- `CryptoTZ/TZ-59b-k2-unit.md`, 4,391 lines, 266,187 bytes, read in full, together with map §0 and the map items its
  header names that bear on this run (§7 items 212, 219 and 220, §6's rows for the Kalshi host, sandbox limits and
  harness).
- §0.1 extracted Appendices A to D and copied the two frozen files. Seven `created` lines are at §0.1's SHA-256
  (`logs/01-stage.log`):

```
2026-11-29T11:41:33.331652521Z
/root/tz59b-work/stage/b-deploy.sh 138 7044 c76582bab9e6656c233ad17217306152689aec670973d75636b2f1dc3b541dc0 created
/root/tz59b-work/stage/deploy/systemd/k2-bot.service 30 1082 d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222 created
/root/tz59b-work/stage/engine/k2-bot.py 2777 143294 128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c created
/root/tz59b-work/stage/engine/k2-bot.service 30 1082 d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222 created
/root/tz59b-work/stage/engine/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db created
/root/tz59b-work/stage/engine/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 created
/root/tz59b-work/stage/research/tz59-k2-unit.py 537 25600 e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4 created
exit=0
```

- Nothing was re-collected. No dataset was read. The venue was read only by the unit's own modes, which the header
  authorizes: `ready`, `prove`, `find-chat`, `clear-stop` and `serve`.

## 2. Measurements

### 2.1 §0.0 — the readiness read

```
2026-11-29T11:41:20.734096721Z
ready=1: second 42080 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 9200836608 bytes free on /var/lib, 7795535636 needed; MemAvailable 223784960, 115104000 needed; at 1795952480 2026-11-29T11:41:20Z
```

### 2.2 §0.3 — the capture host

```
2026-11-29T11:41:46.826748360Z
Sun Nov 29 11:41:46 AM UTC 2026
1795952506
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     230080 kB
SwapTotal:       3174396 kB
SwapFree:        2509180 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 9199878144
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
5
3.12.3
/usr/bin/ssh
/usr/bin/scp
/usr/bin/git
/usr/bin/gh
MainPID=3525462
NRestarts=0
Id=btc-recorder.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:20 UTC

MainPID=3525511
NRestarts=0
Id=btc-rewardbook.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:22 UTC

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

MainPID=3525469
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:20 UTC

MainPID=3525503
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:22 UTC
disabled
exit=1
607131531	/var/lib/btc-rewardbook
749088211	/root/btc-forensics
115616151
3057
/root/.ssh/kalshi-host exit=0
1
/root/tz59-work exit=1
/root/tz59a-work exit=1
/root/btc-5m-twap       1015abc [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/835a46dc-7dc3-5c90-b49b-a2ae9b3c9657/scratchpad
total 72
drwx------ 18 root root 4096 Nov 29 11:40 .
drwx------ 49 root root 4096 Nov 29 11:40 ..
drwx------  3 root root 4096 Nov 29 09:14 00293517-2920-4442-89d2-87ac609e3d7d
drwx------  3 root root 4096 Nov 29 09:57 1d468f06-ba97-5f4c-a235-c6798a408ef6
drwx------  3 root root 4096 Nov 28 23:37 2138dced-be6f-48ad-9e5f-50c7352b519d
drwx------  3 root root 4096 Nov 29 10:08 22f5b129-4fd4-4b97-914e-df553e7a906d
drwx------  3 root root 4096 Nov 29 11:40 26cc5127-bd86-4b40-a748-1faeaefc1c14
drwx------  3 root root 4096 Nov 29 08:27 42bd26f7-c8af-4658-9586-da1fca752ca9
drwx------  5 root root 4096 Nov 29 10:08 53d350dd-275d-5c3a-a3ff-ab48228bc8f3
drwx------  3 root root 4096 Nov 29 08:26 82c0188e-b50b-4cbe-954d-fc47f3515ed9
drwx------  5 root root 4096 Nov 29 11:40 835a46dc-7dc3-5c90-b49b-a2ae9b3c9657
drwx------  3 root root 4096 Nov 29 11:08 99317e59-bb81-410b-94c4-a783e0c928ed
drwx------  3 root root 4096 Nov 28 11:31 a73535a8-aa89-47b2-bd39-b0152cc9c5a2
drwx------  5 root root 4096 Nov 29 11:08 c038a30f-033a-5cf4-9102-ab372fdfa575
drwx------  4 root root 4096 Nov 28 23:37 c04f9fb5-9317-56a7-9dae-9fe2e5374ebf
drwx------  3 root root 4096 Nov 29 09:57 d5790b82-94a6-43ed-83f0-8f02c1555750
drwx------  3 root root 4096 Nov 29 08:01 e49bd329-0ff3-4697-8564-5000600a33ad
drwx------  3 root root 4096 Nov 29 08:01 edfd5742-e105-564d-b1bc-16a84a7355a9
```

H1 found one manifest. H2: `/dev/vda2`, `31612203008`, and `grep -c` printed `5`. H3 `3.12.3`. H4 printed four
paths. H5: `exit=0` and `1`. Memory: `MemAvailable` `230080 kB` = 235,601,920 bytes, against a floor of 115,104,000.
Disk: `avail` 9,199,878,144 bytes, against a floor of 7,795,535,636. **Eight of eight PASS.**

**The room and its margin:** `avail` 9,199,878,144 plus the reward book's stream files 115,616,151, less
`7,300,000,000` and `445,535,636`, gives **1,569,958,659 bytes**. `telemetry-watch.service`: `disabled`. TZ-59's and
TZ-59a's trees were both absent (`exit=1`).

### 2.3 §0.5 — number and refs

```
2026-11-29T11:41:54.184798826Z
[2026-11-29T11:41:54Z] TZ-59b tz59-k2-unit.py number, , python 3.12.3
[2026-11-29T11:41:54Z] origin/main 1015abcfbec3c9a1a584252c22df4d9982a404fe: 143 paths under CryptoTZ/ and CryptoReports/; of the number TZ-59b-: ['CryptoTZ/TZ-59b-k2-unit.md'] and []
[2026-11-29T11:41:54Z] NUMBER PASS - 2 of 2
[2026-11-29T11:41:54Z] PEAK 18087936 bytes; refused by the hook 0; exit 0
exit=0
2026-11-29T11:41:54.237249598Z
[2026-11-29T11:41:54Z] TZ-59b tz59-k2-unit.py refs, , python 3.12.3
[2026-11-29T11:41:54Z] REF 1015abcfbec3c9a1a584252c22df4d9982a404fe	HEAD
[2026-11-29T11:41:54Z] REF 1015abcfbec3c9a1a584252c22df4d9982a404fe	refs/heads/main
[2026-11-29T11:41:54Z] REFS HEAD                                     1
[2026-11-29T11:41:54Z] REFS refs/heads/main                          1
[2026-11-29T11:41:54Z] REFS refs/heads/tz-*                          33
[2026-11-29T11:41:54Z] REFS refs/pull/*/head                         56
[2026-11-29T11:41:54Z] REFS refs/tags/pairbook-streams-*             59
[2026-11-29T11:41:54Z] REFS refs/tags/rewardbook-streams-*           127
[2026-11-29T11:41:54Z] REFS refs/tags/tz-01a-dataset                 1
[2026-11-29T11:41:54Z] REFS refs/tags/tz-01a-dataset^{}              1
[2026-11-29T11:41:54Z] REFS refs/tags/tz-27-pairbook-streams         1
[2026-11-29T11:41:54Z] REFS refs/tags/tz-27-pairbook-streams^{}      1
[2026-11-29T11:41:54Z] REFS refs/tags/tz-44-l0-inputs                1
[2026-11-29T11:41:54Z] REFS refs/tags/tz-45-l0-rule-w-inputs         1
[2026-11-29T11:41:54Z] REFS refs/tags/tz-56a-k0-inputs               1
[2026-11-29T11:41:54Z] REFS refs/tags/tz-57-k0-poly-inputs           1
[2026-11-29T11:41:54Z] REFS 285 lines; refs/heads/tz-59b-k2-unit absent
[2026-11-29T11:41:54Z] PEAK 17956864 bytes; refused by the hook 0; exit 0
exit=0
```

### 2.4 §0.6 — access, copy, KH, G-LOGINS and G-SSH

```
2026-11-29T11:42:05.567778137Z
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
service tree exit=1
record exit=1
TZ-59 tree exit=1
TZ-59a tree exit=1
token exit=1
chat exit=1
not-found
unit exit=4
```

```
2026-11-29T11:42:15.246737927Z
exit=0
scp exit=0
scp exit=0
128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c  engine/k2-bot.py
d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222  engine/k2-bot.service
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  engine/tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  engine/tz58-kalshi-host.py
c76582bab9e6656c233ad17217306152689aec670973d75636b2f1dc3b541dc0  b-deploy.sh
  2777 143294 engine/k2-bot.py
   138   7044 b-deploy.sh
  2915 150338 total
```

`40-host.log`, whole:

```
2026-11-29T11:42:28.280534736Z
[2026-11-29T11:42:28Z] K2 k2-bot.py host, python 3.12.3
[2026-11-29T11:42:28Z] KH1 Ubuntu 24.04 PASS
[2026-11-29T11:42:28Z] KH2 Python 3.12 PASS
[2026-11-29T11:42:28Z] KH3 not the capture host PASS
[2026-11-29T11:42:28Z] KH4 not the live host in Sofia PASS
[2026-11-29T11:42:28Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-29T11:42:28Z] KH PASS: 5 of 5
[2026-11-29T11:42:28Z] END host; peak 45043712 bytes; refused 0; lookups 0, requests 0
exit=0
```

`41-logins.log`, whole. It holds 60 acceptances: one is the Boss's own at 15:07:03Z, one is B-ACCESS's password at
23:41:01Z, and the rest are the Executor's key from the capture host. Its 160 wtmp sessions are 159 `linuxuser`
sessions of 2026-11-16, before this boot, and the Boss's root session at 15:07:04Z. No line reads `ANOTHER ADDRESS`.

```
2026-11-29T11:42:35.194443123Z
[2026-11-29T11:42:35Z] K2 k2-bot.py logins, python 3.12.3
[2026-11-29T11:42:35Z] LOGINS booted 2026-11-28T13:23:40Z; the journal's first entry 2026-11-28T13:23:46Z; 13362 lines
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T15:07:03Z password for root from the Boss's own login's address
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:41:01Z password for root from the capture host
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:41:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:41:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:41:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:41:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:41:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:41:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:42:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:42:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:42:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:42:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:43:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:43:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:43:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:43:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-28T23:43:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T00:02:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T00:02:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T00:02:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T00:02:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T00:03:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T00:03:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T00:03:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T00:03:11Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T00:03:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T10:10:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T10:10:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T10:10:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T10:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T10:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T10:10:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T10:10:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T10:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T10:11:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T10:11:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T10:11:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:10:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:10:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:10:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:10:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:11:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:11:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:11:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:42:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:42:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:42:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:42:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:42:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:42:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:42:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] ACCEPTED 2026-11-29T11:42:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:42:35Z] BOSS LOGIN at 2026-11-28T15:07:03Z: one, from an address not the capture host's
[2026-11-29T11:42:35Z] SESSION root on pts/0 at 2026-11-28T15:07:04Z: the Boss's own login
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:47Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:36Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:35Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:30Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:29Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:23Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:14Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:13Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:51Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:49Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:48Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:17Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-11-29T11:42:35Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:10Z: before this boot
[2026-11-29T11:42:35Z] ACCOUNT linuxuser can log in; authorized keys none
[2026-11-29T11:42:35Z] ACCOUNT root can log in; authorized keys ['SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II']
[2026-11-29T11:42:35Z] L1 the journal holds this boot from its first minute PASS
[2026-11-29T11:42:35Z] L2 every acceptance root's from the capture host, by the Executor's key or B-ACCESS's password, or the Boss's own at 15:07:03 PASS
[2026-11-29T11:42:35Z] L3 wtmp read, every network session of this boot from the capture host or the Boss's own login PASS
[2026-11-29T11:42:35Z] L4 root's one authorized key the Executor's PASS
[2026-11-29T11:42:35Z] L5 no other account holds a key PASS
[2026-11-29T11:42:35Z] G-LOGINS PASS: 5 of 5; acceptances 60, foreign 0; sessions 160
[2026-11-29T11:42:35Z] END logins; peak 45060096 bytes; refused 0; lookups 0, requests 0
exit=0
```

`08-methods.log`:

```
2026-11-29T11:42:46.792260482Z
[2026-11-29T11:42:46Z] TZ-59b tz59-k2-unit.py methods, after, python 3.12.3
[2026-11-29T11:42:47Z] METHODS after: the methods the Kalshi host's sshd offers root, from outside: ['publickey']; ssh exit 255
[2026-11-29T11:42:47Z] G-SSH publickey alone, from outside: PASS
[2026-11-29T11:42:47Z] PEAK 17956864 bytes; refused by the hook 0; exit 0
exit=0
```

### 2.5 §3.1 — the branch

```
2026-11-29T11:42:55.736631634Z
[2026-11-29T11:42:55Z] TZ-59b tz59-k2-unit.py number, , python 3.12.3
[2026-11-29T11:42:55Z] origin/main 1015abcfbec3c9a1a584252c22df4d9982a404fe: 143 paths under CryptoTZ/ and CryptoReports/; of the number TZ-59b-: ['CryptoTZ/TZ-59b-k2-unit.md'] and []
[2026-11-29T11:42:55Z] NUMBER PASS - 2 of 2
[2026-11-29T11:42:55Z] PEAK 17956864 bytes; refused by the hook 0; exit 0
exit=0
2026-11-29T11:42:56.274265478Z
fetch exit=0
Preparing worktree (new branch 'tz-59b-k2-unit')
branch 'tz-59b-k2-unit' set up to track 'origin/main'.
HEAD is now at 1015abc Add files via upload
worktree exit=0
e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4  /root/tz59b-work/wt/research/tz59-k2-unit.py
128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c  /root/tz59b-work/wt/engine/k2-bot.py
d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222  /root/tz59b-work/wt/deploy/systemd/k2-bot.service
2026-11-29T11:43:09.802800965Z
remote: 
remote: Create a pull request for 'tz-59b-k2-unit' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-59b-k2-unit        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-59b-k2-unit -> tz-59b-k2-unit
branch 'tz-59b-k2-unit' set up to track 'origin/tz-59b-k2-unit'.
push exit=0
2026-11-29T11:43:17.710673214Z
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/58
exit=0
9bfb511a53c7b38eb46da7c040f99935413b8724	refs/heads/tz-59b-k2-unit
```

### 2.6 §3.2 — the self-tests

`20-selftest.log`, last lines:

```
[2026-11-29T11:43:26Z] R held   87428fc522803d31065e7bce3cf03fe475096631e5e07bbd7a0fde60c4cf25c7 /root/tz59b-work/selftest-tmp/store/tree--logs--a.log
[2026-11-29T11:43:26Z] SELFTEST PASS: 16 checks, 16 passed; refused by the hook: 0
[2026-11-29T11:43:26Z] PEAK 17956864 bytes; refused by the hook 0; exit 0
exit=0
```

`21-unit-selftest.log` (capture host, from the stage), last lines:

```
[2026-11-29T11:46:39Z] L5 no other account holds a key PASS
[2026-11-29T11:46:39Z] G-LOGINS FAIL: 4 of 5; acceptances 1, foreign 0; sessions 2
[2026-11-29T11:46:39Z] UNIT selftest LoadState=not-found ActiveState=inactive
[2026-11-29T11:46:39Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: False
[2026-11-29T11:46:39Z] SELFTEST PASS: 94 checks; peak 44752896 bytes; refused 0; lookups 0, requests 0
[2026-11-29T11:46:39Z] END selftest; peak 44752896 bytes; refused 0; lookups 0, requests 0
exit=0
```

`50-unit-selftest.log` (Kalshi host), last lines:

```
[2026-11-29T11:46:41Z] L5 no other account holds a key PASS
[2026-11-29T11:46:41Z] G-LOGINS FAIL: 4 of 5; acceptances 1, foreign 0; sessions 2
[2026-11-29T11:46:41Z] UNIT selftest LoadState=not-found ActiveState=inactive
[2026-11-29T11:46:41Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: False
[2026-11-29T11:46:41Z] SELFTEST PASS: 94 checks; peak 45240320 bytes; refused 0; lookups 0, requests 0
[2026-11-29T11:46:41Z] END selftest; peak 45240320 bytes; refused 0; lookups 0, requests 0
exit=0
```

Each unit self-test log shows `G-LOGINS FAIL: 4 of 5` and other `FAIL` lines. These are the self-test's own stand-in
readings, which §1.2 (b) says will read `4 of 5`, and its negative literals. The self-test asserts them, and each run
ends `SELFTEST PASS: 94 checks`, `exit=0`.

### 2.7 §3.3 — scratch and the earlier trees

```
2026-11-29T11:46:53.937739113Z
[2026-11-29T11:46:53Z] TZ-59b tz59-k2-unit.py scratch, /tmp/claude-0/-root-btc-5m-twap/835a46dc-7dc3-5c90-b49b-a2ae9b3c9657/scratchpad, python 3.12.3
[2026-11-29T11:46:53Z] running 3861052 started 2026-11-29T09:36:57Z claude
[2026-11-29T11:46:53Z] running 3861062 started 2026-11-29T09:36:59Z claude
[2026-11-29T11:46:53Z] running 3863059 started 2026-11-29T09:57:48Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-29T11:46:53Z] running 3863121 started 2026-11-29T09:58:03Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-29T11:46:53Z] running 3873576 started 2026-11-29T11:40:05Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-29T11:46:53Z] PEAK 18087936 bytes; refused by the hook 0; exit 0
exit=0
2026-11-29T11:47:16.519309979Z
B-RECLAIM-SCRATCH: 30-scratch.log names no directory earlier; nothing reclaimed, nothing removed
2026-11-29T11:47:16.521669235Z
section 0.3 printed /root/tz59-work exit=1 and /root/tz59a-work exit=1: neither tree stands; nothing runs
```

### 2.8 §3.4 — the Boss's part

`35-start-handover.log`, whole:

```
2026-11-29T11:47:29.137803853Z B-START handed to the Boss, in Russian, once:
1. B-TOKEN - one line in a terminal on the capture host:
ssh -t -o LogLevel=QUIET kalshi-host 'umask 077; f=/etc/kalshi-bot/telegram-token; { date -u +%FT%T.%NZ; } >> /root/tz59b-work/logs/55-token.log; if test -e "$f"; then echo "TOKEN present already" | tee -a /root/tz59b-work/logs/55-token.log; exit 0; fi; IFS= read -r -s -p "Токен бота K2 от BotFather: " T; echo; case "$T" in [0-9]*:?*) printf "%s\n" "$T" > "$f.new" && chmod 0600 "$f.new" && mv -n "$f.new" "$f" && test ! -e "$f.new" && echo "TOKEN written" | tee -a /root/tz59b-work/logs/55-token.log;; *) rm -f "$f.new"; echo "TOKEN not a bot token, nothing written" | tee -a /root/tz59b-work/logs/55-token.log; exit 1;; esac'
2. /start to the Kalshi bot in Telegram, from the chat he will read it in.
3. The rule: no deposit - his is made - and no other deposit, withdrawal or trade on the account while K2 runs.
```

`55-token.log`, whole. The token's bytes were never printed; the Executor's poll at 11:49:40Z read `600 root 47`:

```
2026-11-29T11:49:15.816840652Z
TOKEN written
```

`56-find-chat.log`, whole:

```
2026-11-29T11:49:52.200417951Z
[2026-11-29T11:49:52Z] K2 k2-bot.py find-chat, python 3.12.3
[2026-11-29T11:49:56Z] BOT is_bot True
[2026-11-29T11:50:26Z] CHAT pinned: one private chat sent /start; file mode 0600 uid 0 bytes 10
[2026-11-29T11:50:26Z] END find-chat; peak 32456704 bytes; refused 0; lookups 1, requests 4
exit=0
```

### 2.9 §3.5 — the deploy

`36-deploy-start.log`:

```
2026-11-29T11:50:44.488285559Z
Running as unit: tz59b-deploy.service; invocation ID: f0fcfa7fa9884e24b2c08a566dbf10e4
exit=0
```

`61-ready-1.log`, whole. This was G-READY's first and only read: R3 passed the first time, so no relay to the Boss was
needed.

```
[2026-11-29T11:50:46Z] K2 k2-bot.py ready, python 3.12.3
[2026-11-29T11:50:46Z] MemAvailable read 1: 633958400 bytes, floor 230208000
[2026-11-29T11:50:46Z] available on /: 16679567360 bytes, floor 2247483648
[2026-11-29T11:50:48Z] ACCOUNT {'trading': True, 'scopes': ['read', 'write::trade'], 'attest_exp': 1796556033, 'breakdown': {0: '51.0000', 1: '0.0000', 2: '0.0000', 3: '0.0000'}, 'shard0': '51', 'resting': 0, 'positions': 0, 'bot': True}
[2026-11-29T11:50:48Z] R1 the exchange trading PASS
[2026-11-29T11:50:48Z] R2 this key listed, read and write::trade PASS
[2026-11-29T11:50:48Z] R3 the balance on shard 0 at least 50 USD PASS
[2026-11-29T11:50:48Z] R4 no resting order PASS
[2026-11-29T11:50:48Z] R5 no open position PASS
[2026-11-29T11:50:48Z] R6 the bot answers, its chat pinned PASS
[2026-11-29T11:50:48Z] G-READY PASS: 6 of 6
[2026-11-29T11:50:48Z] END ready; peak 44957696 bytes; refused 0; lookups 2, requests 6
```

`60-deploy.log`, whole:

```
2026-11-29T11:50:45.717Z B-DEPLOY BEGIN pid 17818
[2026-11-29T11:50:45Z] K2 k2-bot.py host, python 3.12.3
[2026-11-29T11:50:45Z] KH1 Ubuntu 24.04 PASS
[2026-11-29T11:50:45Z] KH2 Python 3.12 PASS
[2026-11-29T11:50:45Z] KH3 not the capture host PASS
[2026-11-29T11:50:45Z] KH4 not the live host in Sofia PASS
[2026-11-29T11:50:45Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-29T11:50:45Z] KH PASS: 5 of 5
[2026-11-29T11:50:45Z] END host; peak 45072384 bytes; refused 0; lookups 0, requests 0
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
k2-bot.service: OK
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
k2-bot.service: OK
-rw-r--r-- 1 root root 1082 Nov 29 11:50 /etc/systemd/system/k2-bot.service

/root/k2-bot-svc:
total 388
drwx------ 2 root root   4096 Nov 29 11:50 .
drwx------ 6 root root   4096 Nov 29 11:50 ..
-rw------- 1 root root 143294 Nov 29 11:50 k2-bot.py
-rw------- 1 root root   1082 Nov 29 11:50 k2-bot.service
-rw------- 1 root root 116543 Nov 29 11:50 tz56-k0-favourite.py
-rw------- 1 root root 118906 Nov 29 11:50 tz58-kalshi-host.py
2026-11-29T11:50:46.528Z B-DEPLOY installed: MainPID=0 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=inactive SubState=dead UnitFileState=disabled 
[2026-11-29T11:50:46Z] K2 k2-bot.py ready, python 3.12.3
[2026-11-29T11:50:46Z] MemAvailable read 1: 633958400 bytes, floor 230208000
[2026-11-29T11:50:46Z] available on /: 16679567360 bytes, floor 2247483648
[2026-11-29T11:50:48Z] ACCOUNT {'trading': True, 'scopes': ['read', 'write::trade'], 'attest_exp': 1796556033, 'breakdown': {0: '51.0000', 1: '0.0000', 2: '0.0000', 3: '0.0000'}, 'shard0': '51', 'resting': 0, 'positions': 0, 'bot': True}
[2026-11-29T11:50:48Z] R1 the exchange trading PASS
[2026-11-29T11:50:48Z] R2 this key listed, read and write::trade PASS
[2026-11-29T11:50:48Z] R3 the balance on shard 0 at least 50 USD PASS
[2026-11-29T11:50:48Z] R4 no resting order PASS
[2026-11-29T11:50:48Z] R5 no open position PASS
[2026-11-29T11:50:48Z] R6 the bot answers, its chat pinned PASS
[2026-11-29T11:50:48Z] G-READY PASS: 6 of 6
[2026-11-29T11:50:48Z] END ready; peak 44957696 bytes; refused 0; lookups 2, requests 6
2026-11-29T11:50:48.551Z B-DEPLOY G-PROVE: its first position bought; the bot asks the Boss in Telegram to press «Стоп»
[2026-11-29T11:50:49Z] K2 k2-bot.py prove, python 3.12.3
[2026-11-29T11:50:49Z] MemAvailable read 1: 602157056 bytes, floor 230208000
[2026-11-29T11:50:49Z] available on /: 16658993152 bytes, floor 2247483648
[2026-11-29T11:50:50Z] R1 the exchange trading PASS
[2026-11-29T11:50:50Z] R2 this key listed, read and write::trade PASS
[2026-11-29T11:50:50Z] R3 the balance on shard 0 at least 50 USD PASS
[2026-11-29T11:50:50Z] R4 no resting order PASS
[2026-11-29T11:50:50Z] R5 no open position PASS
[2026-11-29T11:50:50Z] R6 the bot answers, its chat pinned PASS
[2026-11-29T11:50:50Z] G-READY PASS: 6 of 6
[2026-11-29T11:50:53Z] PROVE order on KXF1FASTPIT-QATA26-FER no at 91/100: filled
[2026-11-29T11:51:45Z] G-BUY PASS
[2026-11-29T11:51:45Z] G-FILL PASS
[2026-11-29T11:51:45Z] G-FEE PASS
[2026-11-29T11:51:45Z] G-LEDGER PASS
[2026-11-29T11:51:45Z] G-STOP PASS
[2026-11-29T11:51:45Z] PROVE record prove-1.json: {'market': {'ticker': 'KXF1FASTPIT-QATA26-FER', 'side': 'no', 'price': '91/100', 'series': 'KXF1FASTPIT', 'category': 'Sports'}, 'fill': [{'count': '1/10', 'price': '91/100', 'fee': '3/5000', 'model': '287/500000'}]}; fill reads 1, balance reads 1, drill 51.2 s
[2026-11-29T11:51:45Z] G-PROVE PASS
[2026-11-29T11:51:45Z] END prove; peak 60133376 bytes; refused 0; lookups 2, requests 31
2026-11-29T11:51:45.699Z B-DEPLOY started with the stop record standing, exit=0; read in 45 s
2026-11-29T11:52:30.725Z B-DEPLOY G-HOLD read: MainPID=0 Result=exit-code NRestarts=0 ExecMainStatus=3 ActiveState=failed SubState=failed UnitFileState=disabled 
[2026-11-29T11:52:30Z] K2 k2-bot.py unit hold, python 3.12.3
[2026-11-29T11:52:30Z] UNIT hold MainPID=0 Result=exit-code NRestarts=0 ExecMainStatus=3 MemoryPeak=[not set] LoadState=loaded ActiveState=failed SubState=failed UnitFileState=disabled ActiveEnterTimestamp=Sun 2026-11-29 11:51:45 UTC
[2026-11-29T11:52:30Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: True
[2026-11-29T11:52:30Z] END unit; peak 29851648 bytes; refused 0; lookups 0, requests 0
[2026-11-29T11:51:45Z] K2 k2-bot.py serve, python 3.12.3
[2026-11-29T11:51:45Z] SERVE the stop record stands: drill at 2026-11-29T11:51:45Z; peak 29798400 bytes; refused 0; lookups 0, requests 0
[2026-11-29T11:51:45Z] END serve; peak 29798400 bytes; refused 0; lookups 0, requests 0
2026-11-29T11:52:30.944Z B-DEPLOY G-HOLD PASS
[2026-11-29T11:52:31Z] K2 k2-bot.py clear-stop, python 3.12.3
[2026-11-29T11:52:31Z] CLEARED the stop record drill into /var/lib/k2-bot/stops/1-drill.json; the chat read past 1 update(s)
[2026-11-29T11:52:31Z] END clear-stop; peak 32342016 bytes; refused 0; lookups 1, requests 2
Created symlink /etc/systemd/system/multi-user.target.wants/k2-bot.service → /etc/systemd/system/k2-bot.service.
2026-11-29T11:52:31.789Z B-DEPLOY enabled and started; read in 60 s
2026-11-29T11:53:31.810Z B-DEPLOY G-UNIT read: MainPID=18679 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-11-29T11:53:31Z] K2 k2-bot.py unit start, python 3.12.3
[2026-11-29T11:53:31Z] UNIT start MainPID=18679 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=53387264 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Sun 2026-11-29 11:52:31 UTC
[2026-11-29T11:53:31Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: True
[2026-11-29T11:53:31Z] END unit; peak 29851648 bytes; refused 0; lookups 0, requests 0
[2026-11-29T11:53:32Z] K2 k2-bot.py status, python 3.12.3
[2026-11-29T11:53:32Z] STATUS started 2026-11-29T11:50:50Z; b0 51; keys 116; orders {'filled': 116, 'none': 2}; refused 0; skipped 0; scans None; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; stop None
[2026-11-29T11:53:32Z] END status; peak 30244864 bytes; refused 0; lookups 0, requests 0
2026-11-29T11:53:32.171Z B-DEPLOY G-UNIT PASS
2026-11-29T11:53:32.194Z B-DEPLOY G-LIVE read in 839 s
2026-11-29T12:07:31.212Z B-DEPLOY G-LIVE read: MainPID=18679 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-11-29T12:07:31Z] K2 k2-bot.py unit live, python 3.12.3
[2026-11-29T12:07:31Z] UNIT live MainPID=18679 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=60952576 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Sun 2026-11-29 11:52:31 UTC
[2026-11-29T12:07:31Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: True
[2026-11-29T12:07:31Z] END unit; peak 29851648 bytes; refused 0; lookups 0, requests 0
[2026-11-29T12:07:31Z] K2 k2-bot.py status, python 3.12.3
[2026-11-29T12:07:31Z] STATUS started 2026-11-29T11:50:50Z; b0 51; keys 394; orders {'filled': 394, 'none': 3}; refused 0; skipped 0; scans 3; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; stop None
[2026-11-29T12:07:31Z] END status; peak 31559680 bytes; refused 0; lookups 0, requests 0
2026-11-29T12:07:31.547Z B-DEPLOY G-LIVE the unit's passes of the scan: 3
2026-11-29T12:07:31.576Z B-DEPLOY G-LIVE PASS
2026-11-29T12:07:31.578Z B-DEPLOY END exit=0
```

**The prove, field by field** (from `prove-1.json` as `60-deploy.log` printed it):

| field | value |
|---|---|
| market | `KXF1FASTPIT-QATA26-FER` |
| side | `no` |
| price | `91/100` = 0.91 |
| series | `KXF1FASTPIT` |
| category | `Sports` |
| fill count | `1/10` = 0.10 contract |
| fill price | `91/100` |
| fee | `3/5000` = 0.0006 USD |
| fee model | `287/500000` = 0.000574 USD (G-FEE: at or under the model plus a centicent) |
| fill reads | 1 |
| balance reads | 1 |
| drill | 51.2 s, from the ask to the stop record |
| balance before (`B0`) | 51 USD on shard 0, breakdown `{0: '51.0000', 1: '0.0000', 2: '0.0000', 3: '0.0000'}` (G-READY's `ACCOUNT` line) |
| order sent | 11:50:53Z; G-PROVE PASS at 11:51:45Z |

The Boss pressed «Стоп» in Telegram at 15:51 on his phone's clock (UTC+4), which is 11:51 UTC. His screenshot shows
the bot's reply «K2 остановлен: проверка кнопки «Стоп» пройдена» and, after it, «K2 запущен».

`70-status.log` and `71-unit.log`, whole:

```
2026-11-29T12:08:34.679051815Z
[2026-11-29T12:08:34Z] K2 k2-bot.py status, python 3.12.3
[2026-11-29T12:08:34Z] STATUS started 2026-11-29T11:50:50Z; b0 51; keys 395; orders {'filled': 395, 'none': 3}; refused 0; skipped 0; scans 3; reading {'n': 0, 'verdict': 'UNDECIDABLE'}; stop None
[2026-11-29T12:08:34Z] END status; peak 31539200 bytes; refused 0; lookups 0, requests 0
exit=0
2026-11-29T12:08:35.426956410Z
[2026-11-29T12:08:35Z] K2 k2-bot.py unit closing, python 3.12.3
[2026-11-29T12:08:35Z] UNIT closing MainPID=18679 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=61026304 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Sun 2026-11-29 11:52:31 UTC
[2026-11-29T12:08:35Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: True
[2026-11-29T12:08:35Z] END unit; peak 29835264 bytes; refused 0; lookups 0, requests 0
exit=0
```

At 12:08:34Z the unit's state counted 395 keys and 395 filled orders, with 3 records of no order, 0 refused,
3 passes of the scan, K2's reading `n 0`, `UNDECIDABLE`, and no stop. Each order is 0.10 contract at an ask in
[0.80, 0.95). The money out is the unit's own ceiling's concern, and `status` prints counts only (§2 item 6).

### 2.10 §3.6 — the closing reads

`72-host-after.log`, whole:

```
2026-11-29T12:08:36.215501051Z
[2026-11-29T12:08:36Z] K2 k2-bot.py host, python 3.12.3
[2026-11-29T12:08:36Z] KH1 Ubuntu 24.04 PASS
[2026-11-29T12:08:36Z] KH2 Python 3.12 PASS
[2026-11-29T12:08:36Z] KH3 not the capture host PASS
[2026-11-29T12:08:36Z] KH4 not the live host in Sofia PASS
[2026-11-29T12:08:36Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-29T12:08:36Z] KH PASS: 5 of 5
[2026-11-29T12:08:36Z] END host; peak 45191168 bytes; refused 0; lookups 0, requests 0
exit=0
```

`90-closing.log`:

```
2026-11-29T12:08:53.231295743Z
Sun Nov 29 12:08:53 PM UTC 2026
MemTotal:         978640 kB
MemAvailable:     234372 kB
SwapTotal:       3174396 kB
SwapFree:        2399184 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 9144373248
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
5
MainPID=3525462
NRestarts=0
Id=btc-recorder.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:20 UTC

MainPID=3525511
NRestarts=0
Id=btc-rewardbook.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:22 UTC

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

MainPID=3525469
NRestarts=0
Id=adv3-bot.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:20 UTC

MainPID=3525503
NRestarts=0
Id=liq-guard.service
ActiveState=active
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-11-27 06:26:22 UTC
disabled
exit=1
638022186	/var/lib/btc-rewardbook
749088211	/root/btc-forensics
21985470	/root/tz59b-work
146236710
3057
--- separation self-check, implementation commit 9bfb511a53c7b38eb46da7c040f99935413b8724
0
deploy/systemd/k2-bot.service
engine/k2-bot.py
research/tz59-k2-unit.py
ls-tree grep exit=1
```

The six units of the capture host have the same `MainPID`, `NRestarts` 0 and the same states as at §0.3.
**Margin at closing:** 9,144,373,248 + 146,236,710 − 7,300,000,000 − 445,535,636 = **1,545,074,322 bytes**.

### 2.11 Every free-space and `MemAvailable` read

| instant (UTC) | host | read | value | bound |
|---|---|---|---|---|
| 11:41:15 | capture | §0.0, `/var/lib` free | 9,200,975,872 | 7,795,535,636 |
| 11:41:15 | capture | §0.0, `MemAvailable` | 225,386,496 | 115,104,000 |
| 11:41:20 | capture | §0.0 into `00-ready.log`, free | 9,200,836,608 | 7,795,535,636 |
| 11:41:20 | capture | §0.0 into `00-ready.log`, `MemAvailable` | 223,784,960 | 115,104,000 |
| 11:41:46 | capture | §0.3 `avail` | 9,199,878,144 | 7,795,535,636 |
| 11:41:46 | capture | §0.3 `MemAvailable` | 235,601,920 | 115,104,000 |
| 11:50:46 | Kalshi | `ready`, `MemAvailable` | 633,958,400 | 230,208,000 |
| 11:50:46 | Kalshi | `ready`, `/` available | 16,679,567,360 | 2,247,483,648 |
| 11:50:49 | Kalshi | `prove`, `MemAvailable` | 602,157,056 | 230,208,000 |
| 11:50:49 | Kalshi | `prove`, `/` available | 16,658,993,152 | 2,247,483,648 |
| 12:08:53 | capture | §3.6 `avail` | 9,144,373,248 | — |
| 12:08:53 | capture | §3.6 `MemAvailable` | 239,996,928 | — |

`serve`'s own floor reads go to `/var/lib/k2-bot/service.log`, the unit's, which this run does not copy (§3.6).

## 3. Publication

- Branch `tz-59b-k2-unit`, commit `9bfb511a53c7b38eb46da7c040f99935413b8724`, on `origin` (`git ls-remote` in
  `14-pr.log`). Its three files are at §0.1's SHA-256 (`11-worktree.log`).
- Pull request: https://github.com/seahomebatumi-ai/btc-5m-twap/pull/58. Not merged.
- No Release. The TZ names none (§2).
- **Separation self-check** (contract §4.2), from `90-closing.log`:

```
--- separation self-check, implementation commit 9bfb511a53c7b38eb46da7c040f99935413b8724
0
deploy/systemd/k2-bot.service
engine/k2-bot.py
research/tz59-k2-unit.py
ls-tree grep exit=1
```

The first line prints `0`. The diff lists the three implementation files only. The `ls-tree` grep prints nothing.

## 4. Gate

**G-DEPLOY PASS.** Every gate of TZ-59b §4 passed except K2's reading, which is not this run's (TZ-59 §1.5). Every
other G-PRINT form read `0`; the UUID form read 18, all session directory names, which §5's G-PRINT entry names line
by line.

| gate | reading |
|---|---|
| FINGERPRINT, NUMBER, refs | PASS; `NUMBER PASS - 2 of 2`; `refs/heads/tz-59b-k2-unit absent` |
| H1 to H5, memory, disk | 8 of 8 PASS |
| access, the copy | PASS; five SHA-256 equal |
| KH | `KH PASS: 5 of 5` (11:42:28Z; again in B-DEPLOY at 11:50:45Z and at 12:08:36Z) |
| G-LOGINS | `G-LOGINS PASS: 5 of 5; acceptances 60, foreign 0; sessions 160` |
| G-SSH | `publickey` alone, from outside: PASS |
| SELFTEST | `16 checks, 16 passed`; `94 checks` on the capture host; `94 checks` on the Kalshi host |
| B-TOKEN, find-chat | `TOKEN written`, `600 root`; `CHAT pinned` |
| G-READY | `G-READY PASS: 6 of 6`, first read, shard 0 51 USD |
| G-PROVE | G-BUY, G-FILL, G-FEE, G-LEDGER, G-STOP PASS; `G-PROVE PASS` |
| G-HOLD | `ExecMainStatus=3`, `NRestarts=0`, `failed`, `SERVE the stop record stands`, `lookups 0, requests 0`; PASS |
| G-UNIT | active, `NRestarts=0`, enabled, `SERVE start:`; PASS |
| G-LIVE | at 12:07:31Z: active, `MainPID` 18679 as at the start, `NRestarts=0`, no stop record, 3 passes of the scan (at least 2 needed); PASS |
| G-PRINT | IPv4 `0`, token form `0`, `-----BEGIN` `0`; whole UUID `18`, named in §5 |
| K2's reading | not read by this run |

The deciding numbers: G-LIVE's passes of the scan, **3.000**, against at least 2; the G-FEE fee, **0.000600** USD,
against the model 0.000574 plus a centicent (0.0001), so at most 0.000674.

## 5. Validation

Each line below is asserted by the code that prints it, or is the shell's own exit.

- **V1** — `ready=1` (`00-ready.log`) and `mkdir … exit=0`; seven `created` lines at §0.1's SHA-256, asserted by
  §0.1's script.
- **V2** — `FINGERPRINT PASS: revision 2026-11-29-d; anchors 6 of 6, 4 re-derived; rows 77: frozen 74 of 74 equal,
  tracked 2, reported 1` at §0.2 and §3.1. Asserted by `mode_fingerprint`.
- **V3** — eight of eight host checks (§2.2). These were read and compared by the Executor against the TZ's
  expectations: shell outputs, **recorded, not asserted** by code. TZ-59's and TZ-59a's trees were printed, `exit=1`
  each.
- **V4** — `NUMBER PASS - 2 of 2`; `refs/heads/tz-59b-k2-unit absent`, at §0.5 and §3.1. Asserted.
- **V5** — `exit=0`; key `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`; pinned `ED25519`
  `SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`; `root`; the three trees `exit=1`; the copy's five SHA-256
  equal. These are shell outputs compared by the Executor.
- **V6** — `KH PASS: 5 of 5`; `G-LOGINS PASS: 5 of 5` with `BOSS LOGIN at 2026-11-28T15:07:03Z: one, from an address
  not the capture host's`. Every acceptance is printed with its instant, method, user and place, and every session
  with its start and place; there are 0 `ANOTHER ADDRESS` lines (`grep -c` printed `0`). `G-SSH publickey alone, from
  outside: PASS`. Asserted, each with `exit=0`.
- **V7** — `SELFTEST PASS: 16 checks, 16 passed`; `SELFTEST PASS: 94 checks` on each host. Asserted, `exit=0`.
- **V8** — the branch's three files at §0.1's SHA-256; push `exit=0`; PR #58.
- **V9** — the earlier trees: §0.3's `exit=1` for both, and nothing run; `TOKEN written`, `600 root`; `CHAT pinned`.
- **V10** — `G-READY PASS: 6 of 6` on read 1, with its `ACCOUNT` line. No read before it.
- **V11** — `G-PROVE PASS`: G-BUY, G-FILL (1 fill read), G-FEE (fee `3/5000`, model `287/500000`), G-LEDGER
  (1 balance read), G-STOP (drill 51.2 s). The prove record is `prove-1.json`.
- **V12** — `G-HOLD PASS`; `CLEARED the stop record drill`; `G-UNIT PASS`; `G-LIVE PASS` with 3 passes of the scan.
- **V13** — `B-DEPLOY END exit=0`.
- **V14** — the Kalshi host's ten logs copied, `sha256sum` equal line for line, `cmp` `exit=0` (`80-kh-copy.log`).
  G-PRINT, `99-selfcheck.log`:

```
2026-11-29T12:08:59.821056973Z
logs scanned: 34
ipv4 other than 0.0.0.0 and 127.0.0.1: 0
bot token form: 0
whole UUID: 18
BEGIN line: 0
whole UUID lines named: 17 in logs/03-host-gate.log lines 70 and 74-89 and 1 in logs/30-scratch.log line 2 - each a Claude Code session directory name printed by section 0.3's echo "$S"; ls -la and the instrument's scratch argument; no key, token, chat id, order id or Key ID
```

- **V15** — contract §4.2's separation self-check (§3 above).

`80-kh-copy.log`:

```
2026-11-29T12:08:42.806668256Z
tar exit=0
eb116b6b6766460a05912a8010f4ca495221b95085b9d2a74c9d8b59531d1db9  logs/40-host.log
42eb49f4bdd1b363378dcd219a8480be72f75ff8f0ca3b73bd642bf754d0940e  logs/41-logins.log
135a200525ba6da467ee555395ec2436d923d70fa7cc2a92270e4819569f48a9  logs/50-unit-selftest.log
49a4550233393e93fb7421cb7cdf8199c1479a46fb1610a16cd69a38ea57bc93  logs/55-token.log
db867391da24e8a38c7baaa9886d9cb53f3d8dac6310d2e67ef7de390ff6b257  logs/56-find-chat.log
dfb82ec6661357841067dcfc4c5a1b276ac794bbc54d87953abf82e67a537c0e  logs/60-deploy.log
20c7668d56c8bc81701a8ae22181a3295fc5a23091b72749f42591d63b2a74e8  logs/61-ready-1.log
f28fc0b6dcfacd67dbdd147c99ed5939e1989dcd226a6f32a8393e86025a8201  logs/70-status.log
eac2ed7890b46062371fc008225d40620fde8e77037be8a67be432497088f323  logs/71-unit.log
490c804551704c5edec5c3fc583af49c05521c8cb2fcdd55856318e1fa3d5cfd  logs/72-host-after.log
--- local
eb116b6b6766460a05912a8010f4ca495221b95085b9d2a74c9d8b59531d1db9  logs/40-host.log
42eb49f4bdd1b363378dcd219a8480be72f75ff8f0ca3b73bd642bf754d0940e  logs/41-logins.log
135a200525ba6da467ee555395ec2436d923d70fa7cc2a92270e4819569f48a9  logs/50-unit-selftest.log
49a4550233393e93fb7421cb7cdf8199c1479a46fb1610a16cd69a38ea57bc93  logs/55-token.log
db867391da24e8a38c7baaa9886d9cb53f3d8dac6310d2e67ef7de390ff6b257  logs/56-find-chat.log
dfb82ec6661357841067dcfc4c5a1b276ac794bbc54d87953abf82e67a537c0e  logs/60-deploy.log
20c7668d56c8bc81701a8ae22181a3295fc5a23091b72749f42591d63b2a74e8  logs/61-ready-1.log
f28fc0b6dcfacd67dbdd147c99ed5939e1989dcd226a6f32a8393e86025a8201  logs/70-status.log
eac2ed7890b46062371fc008225d40620fde8e77037be8a67be432497088f323  logs/71-unit.log
490c804551704c5edec5c3fc583af49c05521c8cb2fcdd55856318e1fa3d5cfd  logs/72-host-after.log
equal line for line exit=0
```

## 6. What could not be implemented as written

1. **§3.3's `I scratch "$S"`.** With `S` the scratchpad the system prompt names, `…/835a46dc-…/scratchpad`, the
   instrument's `mode_scratch` lists `os.path.dirname(S)`, the session's own directory. That directory holds
   `scratchpad`, `started` and `tasks` and no UUID-named directory, so `scratch` named no directory `earlier`, and
   B-RECLAIM-SCRATCH reclaimed and removed nothing. Map §7 item 150 has `scratch` list the directory that holds the
   session's own, `$(dirname "$(dirname "$S")")`, and TZ-58's run passed the session directory rather than its
   scratchpad. The Executor ran the line as written and substituted no argument. The 15 earlier session
   directories that §0.3's `ls -la` printed stand for the next TZ.
2. **G-PRINT's UUID form read 18, not 0.** All 18 are Claude Code session directory names:
   - 17 in `03-host-gate.log` (lines 70 and 74–89), printed by §0.3's own `echo "$S"; ls -la …`;
   - 1 in `30-scratch.log` line 2, the `scratch` argument.

   None is a key, a token, a chat id, an order id or a Key ID. The forensic copy keeps these logs as written.
3. **The «Стоп» relay.** The Executor relayed «Бот K2 просит нажать «Стоп» — нажмите в течение 30 минут» once, after
   the prove's fill line at 11:50:53Z, at about 11:51 UTC. The unit sends its ask to Telegram and does not print it
   to `60-deploy.log` until the prove ends, so the Executor relayed on the fill line, inferring that the ask would
   follow. The Boss pressed «Стоп» at 11:51 UTC, drill 51.2 s.
4. **The first readiness read ran from the scratchpad** (`…/scratchpad/ready.sh`), before the work tree existed, and
   the same script was run again into `00-ready.log`. That script is the only file this run wrote to the scratchpad
   besides B-RECLAIM-OWN's `reclaim.log`.
5. **Commits carry a `Co-Authored-By` trailer** after the TZ's fixed subject, as every earlier Executor commit on
   `main` does.
6. **The report draft's own parts** — `report/template.md` and `report/fp-table.md` under `/root/tz59b-work` — were
   written in the work tree to assemble this file from the logs, and B-RECLAIM-OWN copied them with the rest.
7. **The classifier refused nothing.** Every block ran in the session:
   - the work tree, the branch, the push and the PR;
   - `ssh` and `scp` to the Kalshi host;
   - `systemd-run` of B-DEPLOY;
   - `rm -rf` on the Kalshi host;
   - B-RECLAIM-OWN.

   **Blocks run by the Boss:**
   - B-TOKEN, written at 11:49:15Z;
   - `/start`, read at 11:50:26Z;
   - «Стоп», at 11:51 UTC.

**Left running, by design:**
- **On the Kalshi host:** `k2-bot.service`, enabled and active, `MainPID` 18679, holding `/root/k2-bot-svc`,
  `/var/lib/k2-bot`, `/etc/kalshi-bot/telegram-token` and `chat-id`, and `/etc/systemd/system/k2-bot.service`.
- **The Boss's stops:** «Стоп» in Telegram; `systemctl disable --now k2-bot.service` on the host; and deleting the
  key `k1-stockholm` in his Kalshi account.

### B-RECLAIM-OWN (§9)

`S/reclaim.log`, whole. 44 files of the work tree were copied into `/root/btc-forensics/` by exclusive create, each by its SHA-256, and 0 were already held. The worktree `wt/` was skipped, being at its upstream's HEAD. The forensic store went from 3,057 to 3,101 files. Then came `worktree remove`, `rm -rf`, and `test -e` `exit=1`.

```
forensic files before: 3057
2026-11-29T12:11:19.993828786Z
[2026-11-29T12:11:20Z] TZ-59b tz59-k2-unit.py reclaim, /root/tz59b-work, python 3.12.3
[2026-11-29T12:11:20Z] reclaim: /root/tz59b-work/wt skipped: no file but its HEAD's, and HEAD 9bfb511a53c7b38eb46da7c040f99935413b8724 is its upstream's
[2026-11-29T12:11:20Z] R copied eb116b6b6766460a05912a8010f4ca495221b95085b9d2a74c9d8b59531d1db9 /root/btc-forensics/tz59b-work--kh--logs--40-host.log
[2026-11-29T12:11:20Z] R copied 42eb49f4bdd1b363378dcd219a8480be72f75ff8f0ca3b73bd642bf754d0940e /root/btc-forensics/tz59b-work--kh--logs--41-logins.log
[2026-11-29T12:11:20Z] R copied 135a200525ba6da467ee555395ec2436d923d70fa7cc2a92270e4819569f48a9 /root/btc-forensics/tz59b-work--kh--logs--50-unit-selftest.log
[2026-11-29T12:11:20Z] R copied 49a4550233393e93fb7421cb7cdf8199c1479a46fb1610a16cd69a38ea57bc93 /root/btc-forensics/tz59b-work--kh--logs--55-token.log
[2026-11-29T12:11:20Z] R copied db867391da24e8a38c7baaa9886d9cb53f3d8dac6310d2e67ef7de390ff6b257 /root/btc-forensics/tz59b-work--kh--logs--56-find-chat.log
[2026-11-29T12:11:20Z] R copied dfb82ec6661357841067dcfc4c5a1b276ac794bbc54d87953abf82e67a537c0e /root/btc-forensics/tz59b-work--kh--logs--60-deploy.log
[2026-11-29T12:11:20Z] R copied 20c7668d56c8bc81701a8ae22181a3295fc5a23091b72749f42591d63b2a74e8 /root/btc-forensics/tz59b-work--kh--logs--61-ready-1.log
[2026-11-29T12:11:20Z] R copied f28fc0b6dcfacd67dbdd147c99ed5939e1989dcd226a6f32a8393e86025a8201 /root/btc-forensics/tz59b-work--kh--logs--70-status.log
[2026-11-29T12:11:20Z] R copied eac2ed7890b46062371fc008225d40620fde8e77037be8a67be432497088f323 /root/btc-forensics/tz59b-work--kh--logs--71-unit.log
[2026-11-29T12:11:20Z] R copied 490c804551704c5edec5c3fc583af49c05521c8cb2fcdd55856318e1fa3d5cfd /root/btc-forensics/tz59b-work--kh--logs--72-host-after.log
[2026-11-29T12:11:20Z] R copied fd638b51e8b1a95692e951e6bd75474541693ae6189b1f380ecea2fbe3dfc5cb /root/btc-forensics/tz59b-work--logs--00-ready.log
[2026-11-29T12:11:20Z] R copied b8167a55bb0579c7fecb766037f4a26f96784e96ab99283086996a7bbe77a4b3 /root/btc-forensics/tz59b-work--logs--01-stage.log
[2026-11-29T12:11:20Z] R copied 7ece2cd2cd2ce078244d7f087d46270b8c8a820c34efb262cbca31589d274975 /root/btc-forensics/tz59b-work--logs--02-fingerprint.log
[2026-11-29T12:11:20Z] R copied 3795ef7c272f8c76f927ac01acb1cd4b79fc12414e2854fd579ed9c826d8ec01 /root/btc-forensics/tz59b-work--logs--03-host-gate.log
[2026-11-29T12:11:20Z] R copied 9add577112097763e28ec9f15d3315dda97f04a4a14411b7034c1c5c47b5204e /root/btc-forensics/tz59b-work--logs--05-number.log
[2026-11-29T12:11:20Z] R copied f135f6b42c4cc2ce3d4257ea021141c2d5f19378dc94baf69c975115a7f53d64 /root/btc-forensics/tz59b-work--logs--05-refs.log
[2026-11-29T12:11:20Z] R copied 16a3189e1a8e2d3d5662aab137ffab2ab8c3936fef89aa3962dd3f47ad25ae25 /root/btc-forensics/tz59b-work--logs--06-access.log
[2026-11-29T12:11:20Z] R copied 06b965ab4d5454d08883b8c8545e1cae13a11f3e7a396b59183337bcd584e9a0 /root/btc-forensics/tz59b-work--logs--07-copy.log
[2026-11-29T12:11:20Z] R copied c3b1e73c3f1ca2d3708cd20020a1a27c253abbb1515dc1c094c7338ff415e76c /root/btc-forensics/tz59b-work--logs--08-methods.log
[2026-11-29T12:11:20Z] R copied 5f880d3f66ed0380f40cda76f344484b3d8a6417439322b71a5081cf2fdd4b07 /root/btc-forensics/tz59b-work--logs--10-number.log
[2026-11-29T12:11:20Z] R copied af9820e260e1f3d6dbc17fa774fe62f6f3be5025b62036785b222826ab706aa8 /root/btc-forensics/tz59b-work--logs--10-refs.log
[2026-11-29T12:11:20Z] R copied 862038f5587d52545e8591e526ce83a8da9e12b48e17b13cbaf314306c50ff4f /root/btc-forensics/tz59b-work--logs--11-worktree.log
[2026-11-29T12:11:20Z] R copied 6745fc463a9d91854d18f7e8052b52c2bb05a32f788b7534df55d0b5fc6174ee /root/btc-forensics/tz59b-work--logs--12-fingerprint.log
[2026-11-29T12:11:20Z] R copied d3e9e53c52c22d77f1b093b2c97a3a2caec34b2d8829b9f7eed50fddcf13477a /root/btc-forensics/tz59b-work--logs--13-push.log
[2026-11-29T12:11:20Z] R copied 31fb3b848ba0ab53cd99606568e531b9a5fdad6be7c06b8f3e66b96da74f0162 /root/btc-forensics/tz59b-work--logs--14-pr.log
[2026-11-29T12:11:20Z] R copied 078289a075f7dcd0ab8ac789ff0b276abe9f1597971039c09e087e5a19b2c549 /root/btc-forensics/tz59b-work--logs--20-selftest.log
[2026-11-29T12:11:20Z] R copied c9c6ebe628dbb45068fac8e6f2b5ab8eb44df5cffc253240f7ceedffa514c10b /root/btc-forensics/tz59b-work--logs--21-unit-selftest.log
[2026-11-29T12:11:20Z] R copied 30372118f2665fa2dc63ea44ea1ee284781ae8217dae015a2137c7705a1c6fa3 /root/btc-forensics/tz59b-work--logs--30-scratch.log
[2026-11-29T12:11:20Z] R copied 45a68fc8bafae59f65e15f1739b89fb6acb17cb70d65cefc2be294b204b55539 /root/btc-forensics/tz59b-work--logs--32-reclaim-scratch.log
[2026-11-29T12:11:20Z] R copied 52b965ef861149def48517fcd56e961e6f64aaf7b511aafdde75a01bcdd72e2a /root/btc-forensics/tz59b-work--logs--33-reclaim-earlier.log
[2026-11-29T12:11:20Z] R copied efb6d5e5948a4790069f55c11e3a98bf10436c49220e120d2fba0227815ee53c /root/btc-forensics/tz59b-work--logs--35-start-handover.log
[2026-11-29T12:11:20Z] R copied 171a3776a6088b9db671474c82eb9cca6c20072c90b7f87d1232b7620a569f1c /root/btc-forensics/tz59b-work--logs--36-deploy-start.log
[2026-11-29T12:11:20Z] R copied b6e3a10cb4576a8342320ece0d58880f7b94c5014ba1491dbf0a57b899b8dc02 /root/btc-forensics/tz59b-work--logs--80-kh-copy.log
[2026-11-29T12:11:20Z] R copied 743edd3dc9e4a0842c65076f4152b07b32916c84becb45b27f3646b5bb2e1959 /root/btc-forensics/tz59b-work--logs--90-closing.log
[2026-11-29T12:11:20Z] R copied 36d4e2962232b01301af410435f225247b936a4885be1fd1598b7540fb6c523a /root/btc-forensics/tz59b-work--logs--99-selfcheck.log
[2026-11-29T12:11:20Z] R copied 982dea7aef3c59e4e02be60b1a4c01b1f0056f7c91ef896430fe25e350741a8d /root/btc-forensics/tz59b-work--report--fp-table.md
[2026-11-29T12:11:20Z] R copied 22bb3ebb3042a2a1490fd5cc41a79a1e74fbf9ee74731c7869f3e70fa6740bf7 /root/btc-forensics/tz59b-work--report--template.md
[2026-11-29T12:11:20Z] R copied c76582bab9e6656c233ad17217306152689aec670973d75636b2f1dc3b541dc0 /root/btc-forensics/tz59b-work--stage--b-deploy.sh
[2026-11-29T12:11:20Z] R copied d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222 /root/btc-forensics/tz59b-work--stage--deploy--systemd--k2-bot.service
[2026-11-29T12:11:20Z] R copied 128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c /root/btc-forensics/tz59b-work--stage--engine--k2-bot.py
[2026-11-29T12:11:20Z] R copied d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222 /root/btc-forensics/tz59b-work--stage--engine--k2-bot.service
[2026-11-29T12:11:20Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz59b-work--stage--engine--tz56-k0-favourite.py
[2026-11-29T12:11:20Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz59b-work--stage--engine--tz58-kalshi-host.py
[2026-11-29T12:11:20Z] R copied e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4 /root/btc-forensics/tz59b-work--stage--research--tz59-k2-unit.py
[2026-11-29T12:11:20Z] RECLAIM PASS: 44 files considered, 44 copied, 0 already held; the forensic store 3057 -> 3101 files
[2026-11-29T12:11:20Z] PEAK 18481152 bytes; refused by the hook 0; exit 0
exit=0
forensic files after: 3101
worktree remove exit=0
exit=1
/root/btc-5m-twap       1015abc [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

`git worktree list` prints the primary checkout and `/root/btc-recorder-svc`, the recorder unit's own detached worktree. §0.3 printed that worktree before this run, and the run did not touch it. So the listing is not the primary checkout alone, as §9's wording expects; the recorder's tree was already there. The Kalshi host's work tree was removed after §3.6's copy (`exit=1`), and K2's files stay. The session's scratchpad holds `reclaim.log` alone, for the next TZ (map §7 item 150).

