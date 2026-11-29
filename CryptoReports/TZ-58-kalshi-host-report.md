# TZ-58 report — K1, the Kalshi host

**EXECUTED — K1 READY.** KH, G-SPEC, G-PLACE, G-KALSHI, G-CLOCK, G-SSH, G-SWAP, G-LOG, G-KEYGEN, G-AUTH, G-RT and G-STOP
each read PASS; G-SPORT read `ACCEPTED`. The Vultr host in Stockholm is reached from the capture host by the Executor's
key under the alias `kalshi-host`. Its first label is `vultr`, and its pinned ED25519 host key is
`SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`. Polymarket reads it in `SE`. Root logs in by key alone. Its journal
is bounded and its own swap adopted. An Ed25519 key born on it, `9238c066...`, scopes `read` and `write::trade`, is
registered in the Boss's Kalshi account. Three one-contract `0.01` bids were placed from it, read back, cancelled and
read gone, two by id and one by the cancel of every order. The balance stayed `5.50` USD throughout, with no fill and no
position. Branch `tz-58-kalshi-host` at `8286c56`, PR #57. No Release.

Executor model: Claude Opus 5.5, the model the TZ names. Run from 2026-11-28 23:38:04 UTC (§0.0) to 2026-11-29 00:03 UTC
(§3.7), on the capture host as root; the Kalshi host reached over SSH.

## 0. Fingerprint

Revision `2026-11-28-e`, required and read. Anchors, required and read: `A1` `229a944f2d51`, `A2` `6c5089330629`,
`A3` `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5`
`0f6c90451cbd`, `A6` `729f0bcdbee3`. `A2`, `A4`, `A5` and `A6` were re-derived by `fingerprint` as the first 12 hex
characters of their files' SHA-256, all equal.

`logs/02-fingerprint.log`, its last lines (the whole log is in the forensic store):

```
[2026-11-28T23:38:17Z] SYSTEM-MAP.md 1156 lines 238470 bytes sha256 33a606a21a7bb6a53e8aa5a8387c1f40231869f853a99fa18d34e144c3dbddfa
[2026-11-28T23:38:17Z] FINGERPRINT PASS: revision 2026-11-28-e; anchors 6 of 6, 4 re-derived; rows 76: frozen 73 of 73 equal, tracked 2, reported 1
[2026-11-28T23:38:17Z] PEAK 28372992 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

`logs/12-fingerprint.log`, its last lines (the whole log is in the forensic store):

```
[2026-11-28T23:42:34Z] SYSTEM-MAP.md 1156 lines 238470 bytes sha256 33a606a21a7bb6a53e8aa5a8387c1f40231869f853a99fa18d34e144c3dbddfa
[2026-11-28T23:42:34Z] FINGERPRINT PASS: revision 2026-11-28-e; anchors 6 of 6, 4 re-derived; rows 76: frozen 73 of 73 equal, tracked 2, reported 1
[2026-11-28T23:42:34Z] PEAK 28504064 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

Every row of map §0's table, as `I fingerprint` read it from the primary checkout at `c910760` on 2026-11-28 23:42:34 UTC:

| path | lines | bytes | state | SHA-256 |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1156 | 238470 | reported | `33a606a21a7bb6a53e8aa5a8387c1f40231869f853a99fa18d34e144c3dbddfa` |
| `BTC-EXECUTOR-INSTRUCTIONS.md` | 235 | 11255 | frozen equal | `6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617` |
| `research/twap-divergence.py` | 1135 | 50928 | frozen equal | `6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473` |
| `research/selftest-twap-divergence.py` | 376 | 16736 | frozen equal | `ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a` |
| `research/tz02-distribution.py` | 334 | 14511 | tracked | `f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4` |
| `research/pfair.py` | 441 | 19357 | frozen equal | `729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68` |
| `research/selftest-pfair.py` | 619 | 32559 | frozen equal | `b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa` |
| `research/tz06-calibration.py` | 577 | 27138 | frozen equal | `715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f` |
| `research/tz07a-variance-time.py` | 623 | 28414 | frozen equal | `513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771` |
| `research/tz07b-settlement-dispersion.py` | 515 | 24926 | frozen equal | `424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc` |
| `research/tz08a-out-of-sample.py` | 745 | 38822 | frozen equal | `37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c` |
| `research/tz09-disk-inventory.py` | 894 | 41004 | frozen equal | `b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6` |
| `research/tz10b-sigma-or-link.py` | 1224 | 61018 | frozen equal | `406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088` |
| `research/tz11a-student-link.py` | 1231 | 64732 | frozen equal | `0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839` |
| `research/tz12-sized-gate.py` | 1157 | 61637 | frozen equal | `d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999` |
| `research/tz13-sized-gate-test3.py` | 1074 | 53901 | frozen equal | `a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd` |
| `research/tz14-quote-inventory.py` | 2124 | 109972 | frozen equal | `978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02` |
| `research/tz15-phase2-gate.py` | 1517 | 73799 | frozen equal | `66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3` |
| `research/tz16a-phase2-decisive-gate.py` | 2198 | 111192 | frozen equal | `3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125` |
| `research/tz17-settlement-chain.py` | 1102 | 38622 | frozen equal | `e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92` |
| `research/tz18a-chainbook-capture.py` | 1683 | 69517 | frozen equal | `e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae` |
| `research/tz20-capture-under-systemd.py` | 771 | 36528 | frozen equal | `104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7` |
| `research/tz21-recorder-memory.py` | 1284 | 59009 | frozen equal | `d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f` |
| `research/tz23-maker-m0.py` | 1184 | 54885 | frozen equal | `6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f` |
| `research/tz24-nesting-b2.py` | 1535 | 76142 | frozen equal | `4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b` |
| `research/tz26-nesting-b3-capture.py` | 2492 | 118466 | frozen equal | `caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec` |
| `research/tz27-pairbook-archive.py` | 2078 | 106284 | frozen equal | `2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673` |
| `research/tz28-pairbook-archive-timer.py` | 1438 | 74576 | frozen equal | `46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4` |
| `research/tz29-maker-m0-second-look.py` | 1225 | 68959 | frozen equal | `18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905` |
| `research/tz30-nesting-b3-measure.py` | 2518 | 131119 | frozen equal | `93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab` |
| `research/tz31-who-earns.py` | 1523 | 84775 | frozen equal | `7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765` |
| `research/tz32-our-quoting.py` | 2576 | 138209 | frozen equal | `6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61` |
| `research/tz33-reward-book-capture.py` | 3542 | 175160 | frozen equal | `a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670` |
| `research/tz34-rewardbook-archive-timer.py` | 1791 | 99388 | frozen equal | `1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72` |
| `research/tz35-advisor-deploy.py` | 802 | 42049 | frozen equal | `d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5` |
| `research/tz36-advisor-trust.py` | 582 | 32925 | frozen equal | `a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5` |
| `research/tz37-capital-allocation.py` | 808 | 51269 | frozen equal | `eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb` |
| `research/tz38-adv3-pit-validation.py` | 1782 | 90181 | frozen equal | `579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b` |
| `research/tz39-advisor-checks.py` | 1139 | 73892 | frozen equal | `18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3` |
| `research/tz40-advisor-strong.py` | 1436 | 95474 | frozen equal | `4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b` |
| `research/tz42-advisor-registry.py` | 2088 | 134077 | frozen equal | `b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f` |
| `research/tz43-l0-our-quote.py` | 3056 | 152905 | frozen equal | `48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf` |
| `research/tz44-l0-inputs-release.py` | 1616 | 90703 | frozen equal | `0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190` |
| `research/tz45-l0-rule-w.py` | 4299 | 233655 | frozen equal | `4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4` |
| `research/tz46-capture-room.py` | 1644 | 88254 | frozen equal | `363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6` |
| `research/tz49-live-host.py` | 2127 | 113254 | frozen equal | `efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b` |
| `research/tz53-l1-account.py` | 3324 | 188378 | frozen equal | `e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94` |
| `research/tz54-liq-guard.py` | 3323 | 188349 | frozen equal | `fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf` |
| `research/tz55-liq-guard-v2.py` | 3323 | 188383 | frozen equal | `1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35` |
| `research/tz56-k0-favourite.py` | 2269 | 116543 | frozen equal | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `research/tz57-k0-poly-second-look.py` | 751 | 40826 | frozen equal | `8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942` |
| `docs/l1-sign.html` | 218 | 11846 | frozen equal | `f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528` |
| `research/recorder/recorder.py` | 651 | 27821 | frozen equal | `0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7` |
| `research/recorder/config.py` | 112 | 4773 | frozen equal | `8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d` |
| `research/recorder/manifest.py` | 254 | 10002 | frozen equal | `79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045` |
| `research/recorder/analyze.py` | 813 | 34705 | frozen equal | `eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d` |
| `research/recorder/probe.py` | 227 | 9324 | frozen equal | `50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2` |
| `research/recorder/selftest.py` | 573 | 30591 | frozen equal | `c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90` |
| `deploy/systemd/btc-recorder.service` | 23 | 707 | frozen equal | `3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1` |
| `deploy/systemd/btc-chainbook.service` | 22 | 724 | frozen equal | `a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2` |
| `deploy/systemd/btc-pairbook.service` | 22 | 761 | frozen equal | `ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8` |
| `deploy/systemd/btc-pairbook-archive.service` | 17 | 794 | frozen equal | `2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7` |
| `deploy/systemd/btc-pairbook-archive.timer` | 13 | 417 | frozen equal | `07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913` |
| `deploy/systemd/btc-rewardbook.service` | 23 | 817 | frozen equal | `7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec` |
| `deploy/systemd/btc-rewardbook-archive.service` | 17 | 810 | frozen equal | `a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f` |
| `deploy/systemd/btc-rewardbook-archive.timer` | 12 | 435 | frozen equal | `7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824` |
| `deploy/systemd/adv3-bot.service` | 27 | 863 | frozen equal | `82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66` |
| `deploy/systemd/l1-bot.service` | 29 | 1014 | frozen equal | `a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266` |
| `engine/l1-bot.py` | 3656 | 188968 | frozen equal | `98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214` |
| `deploy/systemd/liq-guard.service` | 30 | 1086 | frozen equal | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` |
| `guard/liq-guard.py` | 2772 | 148628 | frozen equal | `6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a` |
| `advisor/RULE-ADV-3.txt` | 33 | 3203 | frozen equal | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` |
| `advisor/adv3.py` | 895 | 51834 | frozen equal | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
| `advisor/adv3-bot.py` | 2548 | 157438 | frozen equal | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` |
| `advisor/selftest-adv3.py` | 256 | 19111 | frozen equal | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` |
| `.gitignore` | 5 | 252 | tracked | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` |

## 1. Input

- `CryptoTZ/TZ-58-kalshi-host.md` and `SYSTEM-MAP.md` revision `2026-11-28-e`, from `main` at `c910760` after contract
  §1's pull. Of the map: §0, §1, §3, §6's 21 rows, §7's 35 items and §9's O1, O2 and O4, as the header names them.
- Appendix A, extracted by §0.1's script: one file, `created`, at 2,359 lines, 118,906 bytes and SHA-256
  `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07`.
- Kalshi's and Polymarket's answers, read live from the Kalshi host over IPv4 alone (§2). Nothing was re-collected from
  any capture, and no store of the capture host was opened.

`logs/00-ready.log`:

```
ready=1: second 85094 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 9525968896 bytes free on /var/lib, 7795535636 needed; MemAvailable 302903296, 115104000 needed; at 1795909094 2026-11-28T23:38:14Z
```

`logs/01-stage.log`:

```
/root/tz58-work/stage/research/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 created
```

## 2. Measurements

### 2.1 The capture host — §0.3 and §3.7

**H1 to H4, the memory gate and the disk gate: 7 of 7.** H1: one `manifest.json` path. H2: `/dev/vda2`,
`31612203008`, `grep -c` `5`. H3: `3.12.3`. H4: five paths. Memory: `MemAvailable` `279,428 kB` =
`286,134,272` ≥ `115,104,000`. Disk: `9,525,587,968` ≥ `7,795,535,636`.

**The margin.** Available plus the reward book's stream files, less `7,300,000,000` and `445,535,636`:

- at §0.3: `9,525,587,968 + 86,630,353 − 7,745,535,636 = 1,866,682,685` bytes;
- at §3.7: `9,544,368,128 + 109,929,968 − 7,745,535,636 = 1,908,762,460` bytes.

`telemetry-watch.service` is `disabled`, exit 1, at both reads. The six units are identical at both reads: MainPID,
`NRestarts` `0` and `ActiveEnterTimestamp` 2026-11-27 06:26:20 to 06:26:22 UTC (the package manager's restart before
this run). The archive's service is `inactive`.

`logs/03-host-gate.log`:

```
2026-11-28T23:38:24.283114069Z
Sat Nov 28 11:38:24 PM UTC 2026
1795909104
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     279428 kB
SwapTotal:       3174396 kB
SwapFree:        2282064 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 9525587968
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
5
3.12.3
/usr/bin/ssh
/usr/bin/ssh-keygen
/usr/bin/ssh-copy-id
/usr/bin/scp
/usr/bin/openssl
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
570815088	/var/lib/btc-rewardbook
747970457	/root/btc-forensics
86630353
2975
/root/.ssh/kalshi-host exit=1
0
/root/btc-5m-twap       c910760 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/c04f9fb5-9317-56a7-9dae-9fe2e5374ebf/scratchpad
total 28
drwx------  7 root root 4096 Nov 28 23:37 .
drwx------ 49 root root 4096 Nov 28 23:37 ..
drwx------  4 root root 4096 Nov 28 12:23 1ae443dd-8a73-5db4-8811-0d61fcca5e37
drwx------  3 root root 4096 Nov 28 23:37 2138dced-be6f-48ad-9e5f-50c7352b519d
drwx------  3 root root 4096 Nov 28 11:31 a73535a8-aa89-47b2-bd39-b0152cc9c5a2
drwx------  4 root root 4096 Nov 28 23:37 c04f9fb5-9317-56a7-9dae-9fe2e5374ebf
drwx------  3 root root 4096 Nov 28 12:23 eed3d0a8-2f0d-4fc4-8c45-99171f66a67e
```

`logs/90-closing.log`:

```
2026-11-29T00:03:02.029786933Z
inactive
inactive
inactive
total 20
drwx------   2 root root 4096 Nov 29 00:02 .
drwxr-xr-x 115 root root 4096 Nov 28 23:43 ..
-rw-------   1 root root  119 Nov 28 23:43 ed25519.key
-rw-------   1 root root  113 Nov 28 23:43 ed25519.pub
-rw-------   1 root root   37 Nov 29 00:02 key-id
600 root 119 /etc/kalshi-bot/ed25519.key
600 root 113 /etc/kalshi-bot/ed25519.pub
600 root 37 /etc/kalshi-bot/key-id
permitrootlogin without-password
pubkeyauthentication yes
passwordauthentication no
kbdinteractiveauthentication no
               total        used        free      shared  buff/cache   available
Mem:      1002115072   331595776   151744512     1384448   681684992   670519296
Swap:     2516578304      274432  2516303872
  1B-blocks       Avail
24566575104 16940498944
R exit=0
--- the capture host, §0.3's reads again
Sun Nov 29 12:03:02 AM UTC 2026
1795910582
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     154612 kB
SwapTotal:       3174396 kB
SwapFree:        2201792 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 9544368128
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
5
3.12.3
/usr/bin/ssh
/usr/bin/ssh-keygen
/usr/bin/ssh-copy-id
/usr/bin/scp
/usr/bin/openssl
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
595236595	/var/lib/btc-rewardbook
747970457	/root/btc-forensics
109929968
2975
/root/.ssh/kalshi-host exit=0
1
/root/btc-5m-twap       c910760 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz58-work/wt      8286c56 [tz-58-kalshi-host]
/tmp/claude-0/-root-btc-5m-twap/c04f9fb5-9317-56a7-9dae-9fe2e5374ebf/scratchpad
total 20
drwx------  5 root root 4096 Nov 28 23:43 .
drwx------ 49 root root 4096 Nov 28 23:37 ..
drwx------  3 root root 4096 Nov 28 23:37 2138dced-be6f-48ad-9e5f-50c7352b519d
drwx------  3 root root 4096 Nov 28 11:31 a73535a8-aa89-47b2-bd39-b0152cc9c5a2
drwx------  4 root root 4096 Nov 28 23:37 c04f9fb5-9317-56a7-9dae-9fe2e5374ebf
```

### 2.2 The access — §0.6

The Executor's `R true` read `exit=255` (no alias yet), so the Executor made its own key with `ssh-keygen`; this was not
refused. B-ACCESS was handed to the Boss at 23:38:54 UTC. **The Boss ran B-ACCESS** in his terminal on the capture
host. It wrote the alias and pinned the host keys under `kalshi-host`, and the first `R true` `exit=0` came at
23:41:17.824 UTC, 2 min 23 s after the handover. B-ACCESS-KEY was not needed. The pinned keys hold exactly one `ED25519`
key, `FP` = `SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, beside one RSA and one ECDSA key. The remote read printed
`root` and `work tree exit=1`. The host's first label is `vultr`, and its locale is `LANG=en_US.UTF-8`
(map §7 item 185).

`logs/06-access.log`:

```
2026-11-28T23:38:33.725248957Z
exit=255
2026-11-28T23:38:39.133935475Z
keygen exit=0
256 SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II btc-5m-twap executor, capture host to kalshi host (ED25519)
2026-11-28T23:38:54.435115967Z B-ACCESS handed over
2026-11-28T23:38:57.303209717Z R true exit=255
2026-11-28T23:39:25.337261838Z R true exit=255
2026-11-28T23:39:53.363345379Z R true exit=255
2026-11-28T23:40:21.391367860Z R true exit=255
2026-11-28T23:40:49.422766349Z R true exit=255
2026-11-28T23:41:17.824123164Z R true exit=0
2026-11-28T23:41:27.609341309Z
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
LANG=en_US.UTF-8
LANGUAGE=
LC_CTYPE="en_US.UTF-8"
R exit=0
```

`logs/07-copy.log`:

```
2026-11-28T23:41:32.729269007Z
exit=0
scp exit=0
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  /root/tz58-work/tz58-kalshi-host.py
  2359 118906 /root/tz58-work/tz58-kalshi-host.py
```

### 2.3 The host — `host before` and `host after`

`KH PASS: 5 of 5` and `G-SPEC PASS: 2 of 2` at both reads. `MemTotal` is `1,002,115,072` bytes and the root file
system `24,566,575,104` bytes. Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, one processor, DMI `Vultr`/`VHP`/`QEMU`,
booted 2026-11-28 13:23:40 UTC. Swap is the image's own `/swapfile`, 2,516,582,400 bytes, `0600`, root's, from its own
`fstab` line. IPv6: 0 global addresses, 2 default routes, 0 usable. `ufw` is active. `Automatic-Reboot` is unset.

**Where they differ**, timestamps and the transient memory and inode counts aside:

| read | `host before` 23:41:38 UTC | `host after` 23:43:19 UTC |
|---|---|---|
| `SSHD permitrootlogin` | `yes` | `without-password` |
| `SSHD passwordauthentication` | `yes` | `no` |
| `SSHD_CONFIG_D` | `['50-cloud-init.conf']` | `['00-btc-5m-twap.conf', '50-cloud-init.conf']` |
| `vm.swappiness` | `60` | `10` |
| `JOURNALD Storage` | `auto`, `/etc/systemd/journald.conf` | `persistent`, `zz-btc-5m-twap-limits.conf` |
| `JOURNALD SystemMaxUse` / `SystemKeepFree` / `SystemMaxFileSize` / `RuntimeMaxUse` | default | `512M` / `2G` / `64M` / `64M`, from `zz-btc-5m-twap-limits.conf` |
| `JOURNALD ForwardToSyslog` | `yes`, `/usr/lib/systemd/journald.conf.d/syslog.conf` | `no`, `zz-btc-5m-twap-limits.conf` |
| `rsyslog.service` | `active/running`, `enabled` | `inactive/dead`, `disabled` |
| `syslog.socket` | `active/running` | `inactive/dead` |
| `available on /` | `16,940,699,648` | `16,940,564,480` |
| `MemAvailable` | `656,568,320` | `654,475,264` |

`kh/logs/40-host-before.log`:

```
2026-11-28T23:41:38.750007542Z
[2026-11-28T23:41:38Z] TZ-58 tz58-kalshi-host.py host, before SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, python 3.12.3
[2026-11-28T23:41:38Z] MemAvailable read 1: 656568320 bytes, floor 115104000
[2026-11-28T23:41:38Z] available on /: 16940699648 bytes, floor 3321225472
[2026-11-28T23:41:38Z] HOST before B-CONFIGURE: name vultr (first label); Ubuntu 24.04.5 LTS; kernel 6.8.0-149-generic x86_64; processors 1
[2026-11-28T23:41:38Z] DMI sys_vendor Vultr
[2026-11-28T23:41:38Z] DMI product_name VHP
[2026-11-28T23:41:38Z] DMI chassis_vendor QEMU
[2026-11-28T23:41:38Z] booted 2026-11-28T13:23:40Z
[2026-11-28T23:41:38Z] MEM MemTotal 1002115072
[2026-11-28T23:41:38Z] MEM MemAvailable 656568320
[2026-11-28T23:41:38Z] MEM MemFree 145408000
[2026-11-28T23:41:38Z] MEM Buffers 36184064
[2026-11-28T23:41:38Z] MEM Cached 590761984
[2026-11-28T23:41:38Z] MEM SwapTotal 2516578304
[2026-11-28T23:41:38Z] MEM SwapFree 2516303872
[2026-11-28T23:41:38Z] ROOTFS total 24566575104 avail 16940699648 inodes 6381760 free inodes 6276238
[2026-11-28T23:41:38Z] HOSTKEY ecdsa-sha2-nistp256 SHA256:SRLxTT3E4WSu/hoIbcjLo50SKEvxdcTMWyo4vGMxMr8
[2026-11-28T23:41:38Z] HOSTKEY ssh-ed25519 SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI
[2026-11-28T23:41:38Z] HOSTKEY ssh-rsa SHA256:WYqdFYGglAlX5Nqh2MiEQ+Q8Lc7q/JmgQpH6OZ2D5ek
[2026-11-28T23:41:38Z] AUTHORIZED ssh-ed25519 SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-28T23:41:38Z] SSHD port 22
[2026-11-28T23:41:38Z] SSHD permitrootlogin yes
[2026-11-28T23:41:38Z] SSHD passwordauthentication yes
[2026-11-28T23:41:38Z] SSHD kbdinteractiveauthentication no
[2026-11-28T23:41:38Z] SSHD pubkeyauthentication yes
[2026-11-28T23:41:38Z] SSHD_CONFIG_D ['50-cloud-init.conf']
[2026-11-28T23:41:38Z] SSHD_CONFIG line 12: Include /etc/ssh/sshd_config.d/*.conf
[2026-11-28T23:41:38Z] SSHD_CONFIG line 71: KbdInteractiveAuthentication no
[2026-11-28T23:41:38Z] SSHD_CONFIG line 132: PermitRootLogin yes
[2026-11-28T23:41:38Z] SWAP /swapfile type file size 2457596 KiB used 268 KiB; file (True, 2516582400, 384, 0)
[2026-11-28T23:41:38Z] FSTAB swap /swapfile swap swap defaults 0 0
[2026-11-28T23:41:38Z] vm.swappiness 60
[2026-11-28T23:41:38Z] JOURNALD Storage ('auto', '/etc/systemd/journald.conf')
[2026-11-28T23:41:38Z] JOURNALD SystemMaxUse ('default', None)
[2026-11-28T23:41:38Z] JOURNALD SystemKeepFree ('default', None)
[2026-11-28T23:41:38Z] JOURNALD SystemMaxFileSize ('default', None)
[2026-11-28T23:41:38Z] JOURNALD RuntimeMaxUse ('default', None)
[2026-11-28T23:41:38Z] JOURNALD ForwardToSyslog ('yes', '/usr/lib/systemd/journald.conf.d/syslog.conf')
[2026-11-28T23:41:38Z] UNIT systemd-journald.service load loaded active active/running file static
[2026-11-28T23:41:38Z] UNIT rsyslog.service load loaded active active/running file enabled
[2026-11-28T23:41:38Z] UNIT syslog.socket load loaded active active/running file static
[2026-11-28T23:41:38Z] UNIT systemd-timesyncd.service load loaded active active/running file enabled
[2026-11-28T23:41:38Z] UNIT chrony.service load not-found active inactive/dead file 
[2026-11-28T23:41:38Z] UNIT ssh.service load loaded active active/running file enabled
[2026-11-28T23:41:38Z] UNIT ssh.socket load loaded active inactive/dead file disabled
[2026-11-28T23:41:38Z] UNIT unattended-upgrades.service load loaded active active/running file enabled
[2026-11-28T23:41:38Z] UNIT ufw.service load loaded active active/exited file enabled
[2026-11-28T23:41:39Z] CLOCK NTP yes NTPSynchronized yes Timezone Etc/UTC
[2026-11-28T23:41:39Z] APT Unattended-Upgrade::Automatic-Reboot unset
[2026-11-28T23:41:39Z] LISTEN tcp any port 22 sshd
[2026-11-28T23:41:39Z] LISTEN tcp loopback port 53 systemd-resolve
[2026-11-28T23:41:39Z] LISTEN udp loopback port 53 systemd-resolve
[2026-11-28T23:41:39Z] LISTEN udp other port 68 systemd-network
[2026-11-28T23:41:39Z] UFW Status: active; 5 lines
[2026-11-28T23:41:39Z] IPV6 {'global addresses': 0, 'default routes': 2, 'usable': 0}
[2026-11-28T23:41:39Z] BTMP 531840
[2026-11-28T23:41:39Z] KH1 Ubuntu 24.04 PASS
[2026-11-28T23:41:39Z] KH2 Python 3.12 PASS
[2026-11-28T23:41:39Z] KH3 not the capture host PASS
[2026-11-28T23:41:39Z] KH4 not the live host in Sofia PASS
[2026-11-28T23:41:39Z] KH5 the key pinned under kalshi-host is this host's own PASS
[2026-11-28T23:41:39Z] KH PASS: 5 of 5
[2026-11-28T23:41:39Z] G-SPEC memory at least 900000000: PASS
[2026-11-28T23:41:39Z] G-SPEC root file system at least 20000000000: PASS
[2026-11-28T23:41:39Z] G-SPEC PASS: 2 of 2
[2026-11-28T23:41:39Z] RECORD host-before {"disk_total":24566575104,"keys":[["ecdsa-sha2-nistp256","SHA256:SRLxTT3E4WSu/hoIbcjLo50SKEvxdcTMWyo4vGMxMr8"],["ssh-ed25519","SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI"],["ssh-rsa","SHA256:WYqdFYGglAlX5Nqh2MiEQ+Q8Lc7q/JmgQpH6OZ2D5ek"]],"label":"vultr","mem_total":1002115072,"swaps":[["/swapfile","file",2457596,268]]}
[2026-11-28T23:41:39Z] PEAK 28160000 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

`kh/logs/62-host-after.log`:

```
2026-11-28T23:43:19.833010444Z
[2026-11-28T23:43:19Z] TZ-58 tz58-kalshi-host.py host, after SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, python 3.12.3
[2026-11-28T23:43:19Z] MemAvailable read 1: 654475264 bytes, floor 115104000
[2026-11-28T23:43:19Z] available on /: 16940564480 bytes, floor 3321225472
[2026-11-28T23:43:19Z] HOST after B-CONFIGURE: name vultr (first label); Ubuntu 24.04.5 LTS; kernel 6.8.0-149-generic x86_64; processors 1
[2026-11-28T23:43:19Z] DMI sys_vendor Vultr
[2026-11-28T23:43:19Z] DMI product_name VHP
[2026-11-28T23:43:19Z] DMI chassis_vendor QEMU
[2026-11-28T23:43:19Z] booted 2026-11-28T13:23:40Z
[2026-11-28T23:43:19Z] MEM MemTotal 1002115072
[2026-11-28T23:43:19Z] MEM MemAvailable 654475264
[2026-11-28T23:43:19Z] MEM MemFree 138641408
[2026-11-28T23:43:19Z] MEM Buffers 36769792
[2026-11-28T23:43:19Z] MEM Cached 594493440
[2026-11-28T23:43:19Z] MEM SwapTotal 2516578304
[2026-11-28T23:43:19Z] MEM SwapFree 2516303872
[2026-11-28T23:43:19Z] ROOTFS total 24566575104 avail 16940564480 inodes 6381760 free inodes 6276221
[2026-11-28T23:43:19Z] HOSTKEY ecdsa-sha2-nistp256 SHA256:SRLxTT3E4WSu/hoIbcjLo50SKEvxdcTMWyo4vGMxMr8
[2026-11-28T23:43:19Z] HOSTKEY ssh-ed25519 SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI
[2026-11-28T23:43:19Z] HOSTKEY ssh-rsa SHA256:WYqdFYGglAlX5Nqh2MiEQ+Q8Lc7q/JmgQpH6OZ2D5ek
[2026-11-28T23:43:19Z] AUTHORIZED ssh-ed25519 SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-28T23:43:19Z] SSHD port 22
[2026-11-28T23:43:19Z] SSHD permitrootlogin without-password
[2026-11-28T23:43:19Z] SSHD passwordauthentication no
[2026-11-28T23:43:19Z] SSHD kbdinteractiveauthentication no
[2026-11-28T23:43:19Z] SSHD pubkeyauthentication yes
[2026-11-28T23:43:19Z] SSHD_CONFIG_D ['00-btc-5m-twap.conf', '50-cloud-init.conf']
[2026-11-28T23:43:19Z] SSHD_CONFIG line 12: Include /etc/ssh/sshd_config.d/*.conf
[2026-11-28T23:43:19Z] SSHD_CONFIG line 71: KbdInteractiveAuthentication no
[2026-11-28T23:43:19Z] SSHD_CONFIG line 132: PermitRootLogin yes
[2026-11-28T23:43:19Z] SWAP /swapfile type file size 2457596 KiB used 268 KiB; file (True, 2516582400, 384, 0)
[2026-11-28T23:43:19Z] FSTAB swap /swapfile swap swap defaults 0 0
[2026-11-28T23:43:19Z] vm.swappiness 10
[2026-11-28T23:43:19Z] JOURNALD Storage ('persistent', '/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf')
[2026-11-28T23:43:19Z] JOURNALD SystemMaxUse ('512M', '/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf')
[2026-11-28T23:43:19Z] JOURNALD SystemKeepFree ('2G', '/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf')
[2026-11-28T23:43:19Z] JOURNALD SystemMaxFileSize ('64M', '/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf')
[2026-11-28T23:43:19Z] JOURNALD RuntimeMaxUse ('64M', '/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf')
[2026-11-28T23:43:19Z] JOURNALD ForwardToSyslog ('no', '/etc/systemd/journald.conf.d/zz-btc-5m-twap-limits.conf')
[2026-11-28T23:43:19Z] UNIT systemd-journald.service load loaded active active/running file static
[2026-11-28T23:43:19Z] UNIT rsyslog.service load loaded active inactive/dead file disabled
[2026-11-28T23:43:19Z] UNIT syslog.socket load loaded active inactive/dead file static
[2026-11-28T23:43:20Z] UNIT systemd-timesyncd.service load loaded active active/running file enabled
[2026-11-28T23:43:20Z] UNIT chrony.service load not-found active inactive/dead file 
[2026-11-28T23:43:20Z] UNIT ssh.service load loaded active active/running file enabled
[2026-11-28T23:43:20Z] UNIT ssh.socket load loaded active inactive/dead file disabled
[2026-11-28T23:43:20Z] UNIT unattended-upgrades.service load loaded active active/running file enabled
[2026-11-28T23:43:20Z] UNIT ufw.service load loaded active active/exited file enabled
[2026-11-28T23:43:20Z] CLOCK NTP yes NTPSynchronized yes Timezone Etc/UTC
[2026-11-28T23:43:20Z] APT Unattended-Upgrade::Automatic-Reboot unset
[2026-11-28T23:43:20Z] LISTEN tcp any port 22 sshd
[2026-11-28T23:43:20Z] LISTEN tcp loopback port 53 systemd-resolve
[2026-11-28T23:43:20Z] LISTEN udp loopback port 53 systemd-resolve
[2026-11-28T23:43:20Z] LISTEN udp other port 68 systemd-network
[2026-11-28T23:43:20Z] UFW Status: active; 5 lines
[2026-11-28T23:43:20Z] IPV6 {'global addresses': 0, 'default routes': 2, 'usable': 0}
[2026-11-28T23:43:20Z] BTMP 531840
[2026-11-28T23:43:20Z] KH1 Ubuntu 24.04 PASS
[2026-11-28T23:43:20Z] KH2 Python 3.12 PASS
[2026-11-28T23:43:20Z] KH3 not the capture host PASS
[2026-11-28T23:43:20Z] KH4 not the live host in Sofia PASS
[2026-11-28T23:43:20Z] KH5 the key pinned under kalshi-host is this host's own PASS
[2026-11-28T23:43:20Z] KH PASS: 5 of 5
[2026-11-28T23:43:20Z] G-SPEC memory at least 900000000: PASS
[2026-11-28T23:43:20Z] G-SPEC root file system at least 20000000000: PASS
[2026-11-28T23:43:20Z] G-SPEC PASS: 2 of 2
[2026-11-28T23:43:20Z] RECORD host-after {"disk_total":24566575104,"keys":[["ecdsa-sha2-nistp256","SHA256:SRLxTT3E4WSu/hoIbcjLo50SKEvxdcTMWyo4vGMxMr8"],["ssh-ed25519","SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI"],["ssh-rsa","SHA256:WYqdFYGglAlX5Nqh2MiEQ+Q8Lc7q/JmgQpH6OZ2D5ek"]],"label":"vultr","mem_total":1002115072,"swaps":[["/swapfile","file",2457596,268]]}
[2026-11-28T23:43:20Z] PEAK 28160000 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

### 2.4 Both venues' answers — `41-venues.log` whole

**`VENUES PASS: 3 of 3`.**

- **G-PLACE:** status `200`, `blocked` `False`, `country` `SE`, `region` `AB`, and the address the venue saw is the
  connection's own. The address is not printed.
- **G-KALSHI:** `/exchange/status` and `/markets` both `200` on the first read.
- **G-CLOCK:** `NTPSynchronized` `yes`; skews `0.146`, `0.620` and `0.101` s.

`kh/logs/41-venues.log`:

```
2026-11-28T23:41:42.827585084Z
[2026-11-28T23:41:42Z] TZ-58 tz58-kalshi-host.py venues, , python 3.12.3
[2026-11-28T23:41:42Z] MemAvailable read 1: 653561856 bytes, floor 115104000
[2026-11-28T23:41:42Z] available on /: 16940666880 bytes, floor 3321225472
[2026-11-28T23:41:42Z] IPV6 {'global addresses': 0, 'default routes': 2, 'usable': 0}
[2026-11-28T23:41:43Z] GEO read 1: status 200, {'blocked': False, 'country': 'SE', 'region': 'AB', 'keys': ['blocked', 'country', 'ip', 'region'], 'own address': True}, 190 ms, the reading PASS
[2026-11-28T23:41:43Z] G-PLACE PASS: the country Polymarket reads this address in, against SE, decided for K's bot
[2026-11-28T23:41:44Z] KALSHI read 1: exchange/status 200 450 ms {'exchange_active': True, 'exchange_index_statuses': [{'description': 'Default', 'exchange_active': True, 'exchange_index': 0, 'intra_exchange_transfers_active': True, 'trading_active': True}, {'description': 'Combos', 'exchange_active': True, 'exchange_index': 1, 'intra_exchange_transfers_active': True, 'trading_active': True}, {'description': 'Crypto & Commodities', 'exchange_active': True, 'exchange_index': 2, 'intra_exchange_transfers_active': True, 'trading_active': True}, {'description': 'Tennis, Baseball, Basketball', 'exchange_active': True, 'exchange_index': 3, 'intra_exchange_transfers_active': True, 'trading_active': True}], 'intra_exchange_transfers_active': True, 'trading_active': True}; markets 200 458 ms, 1 market(s); {'exchange status 200, exchange_active and trading_active booleans': 'PASS', 'markets 200, a list of markets': 'PASS'}
[2026-11-28T23:41:44Z] G-KALSHI PASS: Kalshi's public API answers this address
[2026-11-28T23:41:44Z] CLOCK NTPSynchronized yes; skews against the venues' Date headers ['0.146', '0.620', '0.101'] s
[2026-11-28T23:41:44Z] G-CLOCK PASS: {'NTPSynchronized yes': 'PASS', 'every skew read, each at most 3 s': 'PASS'}
[2026-11-28T23:41:44Z] RECORD venues {"clock":true,"kalshi":true,"ntp":"yes","place":"PASS"}
[2026-11-28T23:41:44Z] VENUES PASS: 3 of 3
[2026-11-28T23:41:44Z] PEAK 30781440 bytes; refused by the hook 0; lookups 3; requests 3; exit 0
exit=0
```

### 2.5 Root by key alone — §0.7

**The Executor ran B-SSH** at 23:42:00 UTC. The guard was armed, the drop-in installed, `sshd -t` passed, sshd reloaded,
and the script ended `B-SSH exit=0`. **C-SSH**, the Executor's, read `CONFIRMED` on its first read at once after that:
the guard stopped, exit 0, and the drop-in present. **B-SSH kept.** The methods offered root from outside were
`publickey,password` before B-SSH and `publickey` alone after it. G-SSH reads 5 of 5 on the host, and K6 reads PASS from
outside.

`logs/08-methods.log`:

```
2026-11-28T23:41:48.512606870Z
[2026-11-28T23:41:48Z] TZ-58 tz58-kalshi-host.py methods, before, python 3.12.3
[2026-11-28T23:41:49Z] METHODS before B-SSH: the methods the Kalshi host's sshd offers root, from outside: ['publickey,password']; ssh exit 255
[2026-11-28T23:41:49Z] RECORD methods-before {"exit":255,"methods":["publickey,password"]}
[2026-11-28T23:41:49Z] PEAK 27328512 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
2026-11-28T23:42:14.286636314Z
[2026-11-28T23:42:14Z] TZ-58 tz58-kalshi-host.py methods, after, python 3.12.3
[2026-11-28T23:42:14Z] METHODS after B-SSH: the methods the Kalshi host's sshd offers root, from outside: ['publickey']; ssh exit 255
[2026-11-28T23:42:14Z] RECORD methods-after {"exit":255,"methods":["publickey"]}
[2026-11-28T23:42:14Z] G-SSH K6 publickey alone, from outside: PASS
[2026-11-28T23:42:14Z] PEAK 27328512 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

`kh/logs/42-files.log`:

```
2026-11-28T23:41:49.640376209Z
[2026-11-28T23:41:49Z] TZ-58 tz58-kalshi-host.py files, , python 3.12.3
[2026-11-28T23:41:49Z] MemAvailable read 1: 655794176 bytes, floor 115104000
[2026-11-28T23:41:49Z] available on /: 16940662784 bytes, floor 3321225472
[2026-11-28T23:41:49Z] FILE /root/tz58-work/files/sshd.conf 6 lines 361 bytes sha256 2a64489000c6bb2312ec6a411cfd525eb855c3a310422592dc2124d1020539d9
[2026-11-28T23:41:49Z] FILE /root/tz58-work/files/journald.conf 10 lines 402 bytes sha256 ccae2a48e81ec55a6ae243a32eb0fc01e997cf5d5f5d5c23cf99462d1ab0ef97
[2026-11-28T23:41:49Z] FILE /root/tz58-work/files/sysctl.conf 3 lines 214 bytes sha256 fbe33baa8ec9919d83fb3231414f67aa2867169636608d3665e3ac3a4eb9cd37
[2026-11-28T23:41:49Z] FILE /root/tz58-work/files/b-ssh.sh 35 lines 1769 bytes sha256 1fd890f1b1fd1043379dcae85825e639c8f8cd9526dc4d32b6d23b985c6907fb
[2026-11-28T23:41:49Z] FILE /root/tz58-work/files/b-configure.sh 58 lines 2317 bytes sha256 ccf95200cab74590ef95a50abaffe734c294ae27d7148ccf377c73d5e0446c12
[2026-11-28T23:41:49Z] PEAK 28028928 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

`kh/logs/43-B-SSH.log`:

```
2026-11-28T23:42:00.980531638Z
total 12
drwxr-xr-x 2 root root 4096 Nov 16 19:19 .
drwxr-xr-x 4 root root 4096 Nov 28 13:24 ..
-rw------- 1 root root   27 Nov 16 19:19 50-cloud-init.conf
12:Include /etc/ssh/sshd_config.d/*.conf
71:KbdInteractiveAuthentication no
132:PermitRootLogin yes
files/sshd.conf: OK
guard armed: 300 s from now the drop-in is removed and sshd reloaded, unless a new connection stops it
port 22
permitrootlogin without-password
pubkeyauthentication yes
passwordauthentication no
kbdinteractiveauthentication no
B-SSH exit=0
```

`logs/09-B-SSH-confirm.log`:

```
2026-11-28T23:42:08.624134007Z
CONFIRMED: a new connection by the key reached the host after the reload; the guard stopped, exit=0; the drop-in present
R exit=0
```

`kh/logs/44-sshd.log`:

```
2026-11-28T23:42:14.141046104Z
[2026-11-28T23:42:14Z] TZ-58 tz58-kalshi-host.py sshd, , python 3.12.3
[2026-11-28T23:42:14Z] K1 the sshd drop-in PASS
[2026-11-28T23:42:14Z] K2 passwordauthentication no PASS
[2026-11-28T23:42:14Z] K3 kbdinteractiveauthentication no PASS
[2026-11-28T23:42:14Z] K4 permitrootlogin without-password PASS
[2026-11-28T23:42:14Z] K5 pubkeyauthentication yes PASS
[2026-11-28T23:42:14Z] G-SSH on the Kalshi host PASS: 5 of 5
[2026-11-28T23:42:14Z] PEAK 28020736 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

### 2.6 B-CONFIGURE and `verify` — §3.4

**The Executor ran B-CONFIGURE** at 23:43:09 UTC. It printed `files exit=0`, `rsyslog exit=0` and `swap exit=0` (the
active swap `/swapfile` adopted, already `0600` and root's; no swap file made), then `B-CONFIGURE exit=0`. `verify`
read `G-SWAP PASS: 6 of 6` and `G-LOG PASS: 5 of 5`.

`kh/logs/60-B-CONFIGURE.log`:

```
2026-11-28T23:43:09.133504427Z
ls: cannot access '/etc/systemd/journald.conf.d': No such file or directory
/etc/sysctl.d:
total 52
drwxr-xr-x   2 root root 4096 Nov 16 19:21 .
drwxr-xr-x 114 root root 4096 Nov 28 13:24 ..
-rw-r--r--   1 root root  481 Jul 13 14:43 10-bufferbloat.conf
-rw-r--r--   1 root root   77 Mar 31  2024 10-console-messages.conf
-rw-r--r--   1 root root  490 Mar 31  2024 10-ipv6-privacy.conf
-rw-r--r--   1 root root 1229 Mar 31  2024 10-kernel-hardening.conf
-rw-r--r--   1 root root 1184 Mar 31  2024 10-magic-sysrq.conf
-rw-r--r--   1 root root  164 Mar 31  2024 10-map-count.conf
-rw-r--r--   1 root root  158 Mar 31  2024 10-network-security.conf
-rw-r--r--   1 root root 1292 Mar 31  2024 10-ptrace.conf
-rw-r--r--   1 root root  506 Mar 31  2024 10-zeropage.conf
lrwxrwxrwx   1 root root   14 Oct 12 07:36 99-sysctl.conf -> ../sysctl.conf
-rw-r--r--   1 root root   74 Nov 16 19:21 99-vultr-ipv6-privacy.conf
-rw-r--r--   1 root root  798 Mar 24  2024 README.sysctl
Filename				Type		Size		Used		Priority
/swapfile                               file		2457596		268		-2
12:/swapfile swap swap defaults 0 0
files/journald.conf: OK
files/sysctl.conf: OK
vm.swappiness = 10
files exit=0
Removed "/etc/systemd/system/multi-user.target.wants/rsyslog.service".
Removed "/etc/systemd/system/syslog.service".
rsyslog exit=0
-rw------- 1 root root 2516582400 Nov 28 13:24 /swapfile
-rw------- 1 root root 2516582400 Nov 28 13:24 /swapfile
swap adopted: 1 active
Filename				Type		Size		Used		Priority
/swapfile                               file		2457596		268		-2
swap exit=0
B-CONFIGURE exit=0
```

`kh/logs/61-verify.log`:

```
2026-11-28T23:43:14.972041580Z
[2026-11-28T23:43:15Z] TZ-58 tz58-kalshi-host.py verify, , python 3.12.3
[2026-11-28T23:43:15Z] SWAP /swapfile type file size 2457596 KiB; file (True, 2516582400, 384, 0)
[2026-11-28T23:43:15Z] S1 at least one active swap PASS
[2026-11-28T23:43:15Z] S2 every swap file regular, 0600, root's PASS
[2026-11-28T23:43:15Z] S3 every swap file one fstab line of swap PASS
[2026-11-28T23:43:15Z] S4 SwapTotal their sum PASS
[2026-11-28T23:43:15Z] S5 vm.swappiness 10 PASS
[2026-11-28T23:43:15Z] S6 the sysctl file PASS
[2026-11-28T23:43:15Z] G-SWAP PASS: 6 of 6
[2026-11-28T23:43:15Z] JOURNALD usage of pid 5148: {'realtime_us': 1795909389194902, 'max_use': 536870912, 'keep_free': 2147483648}
[2026-11-28T23:43:15Z] G1 the journald file PASS
[2026-11-28T23:43:15Z] G2 the running journald started after it PASS
[2026-11-28T23:43:15Z] G3 journald's own MAX_USE 536870912 and DISK_KEEP_FREE 2147483648 PASS
[2026-11-28T23:43:15Z] G4 rsyslog and its socket off PASS
[2026-11-28T23:43:15Z] G5 every key of the journald file in force from it PASS
[2026-11-28T23:43:15Z] G-LOG PASS: 5 of 5
[2026-11-28T23:43:15Z] PEAK 28024832 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

### 2.7 The key — §3.5

`G-KEYGEN PASS: 4 of 4`. The public key in full:

```
-----BEGIN PUBLIC KEY-----
MCowBQYDK2VwAyEAndbfQLiyvpmdIYaeF40X2cm/QaOxxEB0MOEKEXWxPyk=
-----END PUBLIC KEY-----
```

Its DER's SHA-256 is `784ed8f2ac5dd18fe4eb61c06b5ef1cc60b8c36150a4af4aa7057bcb8547c1ae`. B-KEY was handed over at
23:43:30.142 UTC. The Boss's reply, one UUID, came at 00:02:06.984 UTC, 18 min 37 s later and inside the 24-hour bound.
The Key ID was written to `/etc/kalshi-bot/key-id`, `0600`. The private key was never printed, hashed or copied; §3.7
read it by mode, owner and size alone (`600 root 119`).

`kh/logs/70-keygen.log`:

```
2026-11-28T23:43:26.973058210Z
[2026-11-28T23:43:27Z] TZ-58 tz58-kalshi-host.py keygen, , python 3.12.3
[2026-11-28T23:43:27Z] MemAvailable read 1: 648343552 bytes, floor 115104000
[2026-11-28T23:43:27Z] available on /: 16940539904 bytes, floor 3321225472
[2026-11-28T23:43:27Z] a the directory 0700 and both files 0600, root's PASS
[2026-11-28T23:43:27Z] b OpenSSL derives the same public key from the private file PASS
[2026-11-28T23:43:27Z] c OpenSSL verifies this file's signature under the public file PASS
[2026-11-28T23:43:27Z] d this file verifies its own signature and refuses one bit changed PASS
[2026-11-28T23:43:27Z] OPENSSL (0, '', 0, 'Signature Verified Successfully')
[2026-11-28T23:43:27Z] PUBLIC KEY, to register in the Boss's Kalshi account - its private half stays in /etc/kalshi-bot/ed25519.key:
[2026-11-28T23:43:27Z]   -----BEGIN PUBLIC KEY-----
[2026-11-28T23:43:27Z]   MCowBQYDK2VwAyEAndbfQLiyvpmdIYaeF40X2cm/QaOxxEB0MOEKEXWxPyk=
[2026-11-28T23:43:27Z]   -----END PUBLIC KEY-----
[2026-11-28T23:43:27Z] the public key's SHA-256, of its DER: 784ed8f2ac5dd18fe4eb61c06b5ef1cc60b8c36150a4af4aa7057bcb8547c1ae
[2026-11-28T23:43:27Z] G-KEYGEN PASS: 4 of 4
[2026-11-28T23:43:27Z] PEAK 28160000 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

`logs/35-key-handover.log`:

```
2026-11-28T23:43:30.142298466Z
2026-11-29T00:02:06.984421814Z reply received: one UUID
```

`kh/logs/71-keyid.log`:

```
2026-11-29T00:02:08.187749970Z
[2026-11-29T00:02:08Z] TZ-58 tz58-kalshi-host.py keyid, 9238c066..., python 3.12.3
[2026-11-29T00:02:08Z] KEY-ID 9238c066... written to /etc/kalshi-bot/key-id, 0o600
[2026-11-29T00:02:08Z] PEAK 28020736 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

### 2.8 Kalshi's answers — `72-auth.log` whole

`G-AUTH PASS: 4 of 4`.

- **The key:** `k1-stockholm`, `ed25519`, scopes `read` and `write::trade` (no transfer), the account's only key.
- **The location attestation:** expires 2026-12-05T23:46:51Z, `future`.
- **The tier:** `basic`; the read bucket 600 at 200 a second, the write bucket 100 at 100 a second.
- **The balance:** `550` cents, `5.5000` USD, all on shard `0` (`1`, `2` and `3` at `0.0000`); portfolio value `0`.
- **The account:** no resting order and no position.

`kh/logs/72-auth.log`:

```
2026-11-29T00:02:13.493240373Z
[2026-11-29T00:02:13Z] TZ-58 tz58-kalshi-host.py auth, , python 3.12.3
[2026-11-29T00:02:13Z] MemAvailable read 1: 643559424 bytes, floor 115104000
[2026-11-29T00:02:13Z] available on /: 16940519424 bytes, floor 3321225472
[2026-11-29T00:02:13Z] KEY 9238c066..., Ed25519, its public half's SHA-256 784ed8f2ac5dd18fe4eb61c06b5ef1cc60b8c36150a4af4aa7057bcb8547c1ae
[2026-11-29T00:02:14Z] EXCHANGE read 1: 200 {'exchange_active': True, 'exchange_index_statuses': [{'description': 'Default', 'exchange_active': True, 'exchange_index': 0, 'intra_exchange_transfers_active': True, 'trading_active': True}, {'description': 'Combos', 'exchange_active': True, 'exchange_index': 1, 'intra_exchange_transfers_active': True, 'trading_active': True}, {'description': 'Crypto & Commodities', 'exchange_active': True, 'exchange_index': 2, 'intra_exchange_transfers_active': True, 'trading_active': True}, {'description': 'Tennis, Baseball, Basketball', 'exchange_active': True, 'exchange_index': 3, 'intra_exchange_transfers_active': True, 'trading_active': True}], 'intra_exchange_transfers_active': True, 'trading_active': True}
[2026-11-29T00:02:14Z] API_KEYS 200: 1 key(s); this key [{'name': 'k1-stockholm', 'key_type': 'ed25519', 'scopes': ['read', 'write::trade'], 'subaccount': None}]; location attestation 2026-12-05T23:46:51Z, future
[2026-11-29T00:02:15Z] LIMITS 200 {'usage_tier': 'basic', 'read': {'bucket_capacity': 600, 'refill_rate': 200}, 'write': {'bucket_capacity': 100, 'refill_rate': 100}}
[2026-11-29T00:02:15Z] BALANCE 200 {'balance': 550, 'balance_dollars': '5.5000', 'portfolio_value': 0, 'breakdown': {0: '5.5000', 1: '0.0000', 2: '0.0000', 3: '0.0000'}}
[2026-11-29T00:02:16Z] RESTING 200 0 order(s)
[2026-11-29T00:02:16Z] POSITIONS 200 0 market position(s)
[2026-11-29T00:02:16Z] A1 the exchange trading PASS
[2026-11-29T00:02:16Z] A2 the API keys read, this key listed once, Ed25519 PASS
[2026-11-29T00:02:16Z] A3 the balance read, at least 0.01 on exchange index 0 PASS
[2026-11-29T00:02:16Z] A4 no resting order of the account's own PASS
[2026-11-29T00:02:16Z] G-AUTH PASS: 4 of 4
[2026-11-29T00:02:16Z] RECORD auth {"attestation":"2026-12-05T23:46:51Z, future","balance":{"balance":550,"balance_dollars":"5.5000","breakdown":{"0":"5.5000","1":"0.0000","2":"0.0000","3":"0.0000"},"portfolio_value":0},"keys":1,"this key":[{"key_type":"ed25519","name":"k1-stockholm","scopes":["read","write::trade"],"subaccount":null}]}
[2026-11-29T00:02:16Z] PEAK 30916608 bytes; refused by the hook 0; lookups 6; requests 6; exit 0
exit=0
```

### 2.9 The round trip — `73-roundtrip.log` whole and `rt/record.json` whole

`G-RT PASS: 8 of 8`, `G-STOP PASS: 4 of 4` and `G-SPORT ACCEPTED`.

The markets, selected anonymously:

- **W**, `KXHIGHLAX-26NOV29-B72.5`: Climate and Weather, `quadratic`, shard `0`, bid `0.46` and ask `0.50`, closing
  2026-11-30T09:00:00Z, tick `0.01`. Selection: the first category's first ranked series of 547.
- **S**, `KXLALIGATEAMTOTAL-26NOV29RCCVIL-VIL3`: Sports, `quadratic`, shard `0`, bid `0.15` and ask `0.19`, closing
  2026-12-01T23:30:00Z. Selection: the listing's first page, 37 markets, 1 candidate, 1 series read.

The `auth` after the round trip read `A4 no resting order of the account's own PASS` and exited `0`.

`kh/logs/73-roundtrip.log`:

```
2026-11-29T00:02:23.715664071Z
[2026-11-29T00:02:23Z] TZ-58 tz58-kalshi-host.py roundtrip, , python 3.12.3
[2026-11-29T00:02:23Z] MemAvailable read 1: 650829824 bytes, floor 115104000
[2026-11-29T00:02:23Z] available on /: 16940515328 bytes, floor 3321225472
[2026-11-29T00:02:24Z] EXCHANGE read 1: 200 {'exchange_active': True, 'exchange_index_statuses': [{'description': 'Default', 'exchange_active': True, 'exchange_index': 0, 'intra_exchange_transfers_active': True, 'trading_active': True}, {'description': 'Combos', 'exchange_active': True, 'exchange_index': 1, 'intra_exchange_transfers_active': True, 'trading_active': True}, {'description': 'Crypto & Commodities', 'exchange_active': True, 'exchange_index': 2, 'intra_exchange_transfers_active': True, 'trading_active': True}, {'description': 'Tennis, Baseball, Basketball', 'exchange_active': True, 'exchange_index': 3, 'intra_exchange_transfers_active': True, 'trading_active': True}], 'intra_exchange_transfers_active': True, 'trading_active': True}
[2026-11-29T00:02:26Z] SELECT W {'categories': 1, 'series': 547, 'read': 1, 'markets': 5}
[2026-11-29T00:02:27Z] SELECT S {'pages': 1, 'markets': 37, 'candidates': 1, 'series': 1}
[2026-11-29T00:02:27Z] MARKET W {'ticker': 'KXHIGHLAX-26NOV29-B72.5', 'series': 'KXHIGHLAX', 'category': 'Climate and Weather', 'fee_type': 'quadratic', 'exchange_index': 0, 'yes_bid': '0.4600', 'yes_ask': '0.5000', 'close_time': '2026-11-30T09:00:00Z', 'price_ranges': [{'end': '1.0000', 'start': '0.0000', 'step': '0.0100'}]}
[2026-11-29T00:02:27Z] MARKET S {'ticker': 'KXLALIGATEAMTOTAL-26NOV29RCCVIL-VIL3', 'series': 'KXLALIGATEAMTOTAL', 'category': 'Sports', 'fee_type': 'quadratic', 'exchange_index': 0, 'yes_bid': '0.1500', 'yes_ask': '0.1900', 'close_time': '2026-12-01T23:30:00Z', 'price_ranges': [{'end': '1.0000', 'start': '0.0000', 'step': '0.0100'}]}
[2026-11-29T00:02:28Z] ORDER one KXHIGHLAX-26NOV29-B72.5: create 201 in 463 ms, {'order_id': '01a2249c...', 'fill': '0', 'remaining': '1'}
[2026-11-29T00:02:30Z] LISTED after 2 read(s): {'status': 'resting', 'book_side': 'bid', 'outcome_side': 'yes', 'yes_price_dollars': '0.0100', 'remaining_count_fp': '1.00', 'fill_count_fp': '0.00'}
[2026-11-29T00:02:33Z] CANCEL one KXHIGHLAX-26NOV29-B72.5: 200 in 462 ms, reduced 1; gone after 2 read(s)
[2026-11-29T00:02:33Z] ORDER one KXLALIGATEAMTOTAL-26NOV29RCCVIL-VIL3: create 201 in 466 ms, {'order_id': '01a2249c...', 'fill': '0', 'remaining': '1'}
[2026-11-29T00:02:35Z] LISTED after 2 read(s): {'status': 'resting', 'book_side': 'bid', 'outcome_side': 'yes', 'yes_price_dollars': '0.0100', 'remaining_count_fp': '1.00', 'fill_count_fp': '0.00'}
[2026-11-29T00:02:38Z] CANCEL one KXLALIGATEAMTOTAL-26NOV29RCCVIL-VIL3: 200 in 482 ms, reduced 1; gone after 2 read(s)
[2026-11-29T00:02:38Z] ORDER all KXHIGHLAX-26NOV29-B72.5: create 201 in 456 ms, {'order_id': '01a2249c...', 'fill': '0', 'remaining': '1'}
[2026-11-29T00:02:40Z] LISTED after 2 read(s): {'status': 'resting', 'book_side': 'bid', 'outcome_side': 'yes', 'yes_price_dollars': '0.0100', 'remaining_count_fp': '1.00', 'fill_count_fp': '0.00'}
[2026-11-29T00:02:43Z] CANCEL all KXHIGHLAX-26NOV29-B72.5: 204 in 608 ms, reduced None; gone after 2 read(s)
[2026-11-29T00:02:45Z] ACCOUNT balance before 550, while resting 550, after 550 (1 read(s)); fills 0; positions 0
[2026-11-29T00:02:45Z] RECORD FILE /root/tz58-work/rt/record.json 2076 bytes sha256 b206c36015b4f10864688cc6d7037662e7e34ab0363a5310b4c45349757a74de
[2026-11-29T00:02:45Z] G-RT P placed: 201, filled 0, remaining 1 PASS
[2026-11-29T00:02:45Z] G-RT L read back resting within 30 reads PASS
[2026-11-29T00:02:45Z] G-RT C cancelled by its id: 200, reduced by 1 PASS
[2026-11-29T00:02:45Z] G-RT G read gone within 30 reads PASS
[2026-11-29T00:02:45Z] G-RT the leg's four checks PASS
[2026-11-29T00:02:45Z] G-RT B the balance back to 550 PASS
[2026-11-29T00:02:45Z] G-RT F no fill PASS
[2026-11-29T00:02:45Z] G-RT Q no position PASS
[2026-11-29T00:02:45Z] G-RT PASS: 8 of 8
[2026-11-29T00:02:45Z] G-STOP P placed: 201, filled 0, remaining 1 PASS
[2026-11-29T00:02:45Z] G-STOP L read back resting within 30 reads PASS
[2026-11-29T00:02:45Z] G-STOP C cancelled with every order: 204 PASS
[2026-11-29T00:02:45Z] G-STOP G read gone within 30 reads PASS
[2026-11-29T00:02:45Z] G-STOP PASS: 4 of 4
[2026-11-29T00:02:45Z] G-SPORT ACCEPTED: create 201 
[2026-11-29T00:02:45Z] RECORD roundtrip {"G-RT":true,"G-SPORT":"ACCEPTED","G-STOP":true}
[2026-11-29T00:02:45Z] PEAK 38629376 bytes; refused by the hook 0; lookups 29; requests 29; exit 0
exit=0
```

`kh/rt/record.json`:

```
{
 "balance_after": 550,
 "balance_before": 550,
 "balance_reads": 1,
 "balance_resting": 550,
 "fills": 0,
 "left": [],
 "market_S": {
  "category": "Sports",
  "close_time": "2026-12-01T23:30:00Z",
  "exchange_index": 0,
  "fee_type": "quadratic",
  "price_ranges": [
   {
    "end": "1.0000",
    "start": "0.0000",
    "step": "0.0100"
   }
  ],
  "series": "KXLALIGATEAMTOTAL",
  "ticker": "KXLALIGATEAMTOTAL-26NOV29RCCVIL-VIL3",
  "yes_ask": "0.1900",
  "yes_bid": "0.1500"
 },
 "market_W": {
  "category": "Climate and Weather",
  "close_time": "2026-11-30T09:00:00Z",
  "exchange_index": 0,
  "fee_type": "quadratic",
  "price_ranges": [
   {
    "end": "1.0000",
    "start": "0.0000",
    "step": "0.0100"
   }
  ],
  "series": "KXHIGHLAX",
  "ticker": "KXHIGHLAX-26NOV29-B72.5",
  "yes_ask": "0.5000",
  "yes_bid": "0.4600"
 },
 "positions": 0,
 "rt": {
  "cancel_ms": 462,
  "cancel_status": 200,
  "client_order_id": "tz58-c61a3d741c4e0d4d",
  "create_ms": 463,
  "create_status": 201,
  "fill": "0",
  "gone_after": 2,
  "how": "one",
  "listed_after": 2,
  "listed_ok": true,
  "order_id": "01a2249c...",
  "reduced": "1",
  "remaining": "1",
  "ticker": "KXHIGHLAX-26NOV29-B72.5"
 },
 "select_S": {
  "candidates": 1,
  "markets": 37,
  "pages": 1,
  "series": 1
 },
 "select_W": {
  "categories": 1,
  "markets": 5,
  "read": 1,
  "series": 547
 },
 "sport": {
  "cancel_ms": 482,
  "cancel_status": 200,
  "client_order_id": "tz58-57a74d3baca2a41a",
  "create_ms": 466,
  "create_status": 201,
  "fill": "0",
  "gone_after": 2,
  "how": "one",
  "listed_after": 2,
  "listed_ok": true,
  "order_id": "01a2249c...",
  "reduced": "1",
  "remaining": "1",
  "ticker": "KXLALIGATEAMTOTAL-26NOV29RCCVIL-VIL3"
 },
 "start": 1795910543,
 "stop": {
  "cancel_ms": 608,
  "cancel_status": 204,
  "client_order_id": "tz58-43db90aefd9b42a9",
  "create_ms": 456,
  "create_status": 201,
  "fill": "0",
  "gone_after": 2,
  "how": "all",
  "listed_after": 2,
  "listed_ok": true,
  "order_id": "01a2249c...",
  "remaining": "1",
  "ticker": "KXHIGHLAX-26NOV29-B72.5"
 }
}
```

`rt/record.json`: 2,076 bytes, SHA-256 `b206c36015b4f10864688cc6d7037662e7e34ab0363a5310b4c45349757a74de`. It equals the `RECORD FILE` line above.

| leg | market | create | its ms | listed after | cancel | its ms | reduced | gone after | client id |
|---|---|---|---|---|---|---|---|---|---|
| W (G-RT) | `KXHIGHLAX-26NOV29-B72.5` | `201`, fill `0`, remaining `1` | 463 | 2 reads | by id `200` | 462 | `1` | 2 reads | `tz58-c61a3d741c4e0d4d` |
| S (G-SPORT) | `KXLALIGATEAMTOTAL-26NOV29RCCVIL-VIL3` | `201`, fill `0`, remaining `1` | 466 | 2 reads | by id `200` | 482 | `1` | 2 reads | `tz58-57a74d3baca2a41a` |
| stop (G-STOP) | `KXHIGHLAX-26NOV29-B72.5` | `201`, fill `0`, remaining `1` | 456 | 2 reads | every order `204` | 608 | — | 2 reads | `tz58-43db90aefd9b42a9` |

The balance was `550` before, `550` while resting, and `550` after on the first read. Fills `0`, positions `0`. The
`finally`'s list of orders left was empty (`"left": []`), so it cancelled nothing.

`kh/logs/74-auth-after.log`:

```
2026-11-29T00:02:49.870394478Z
[2026-11-29T00:02:49Z] TZ-58 tz58-kalshi-host.py auth, , python 3.12.3
[2026-11-29T00:02:49Z] MemAvailable read 1: 655552512 bytes, floor 115104000
[2026-11-29T00:02:49Z] available on /: 16940498944 bytes, floor 3321225472
[2026-11-29T00:02:49Z] KEY 9238c066..., Ed25519, its public half's SHA-256 784ed8f2ac5dd18fe4eb61c06b5ef1cc60b8c36150a4af4aa7057bcb8547c1ae
[2026-11-29T00:02:50Z] EXCHANGE read 1: 200 {'exchange_active': True, 'exchange_index_statuses': [{'description': 'Default', 'exchange_active': True, 'exchange_index': 0, 'intra_exchange_transfers_active': True, 'trading_active': True}, {'description': 'Combos', 'exchange_active': True, 'exchange_index': 1, 'intra_exchange_transfers_active': True, 'trading_active': True}, {'description': 'Crypto & Commodities', 'exchange_active': True, 'exchange_index': 2, 'intra_exchange_transfers_active': True, 'trading_active': True}, {'description': 'Tennis, Baseball, Basketball', 'exchange_active': True, 'exchange_index': 3, 'intra_exchange_transfers_active': True, 'trading_active': True}], 'intra_exchange_transfers_active': True, 'trading_active': True}
[2026-11-29T00:02:51Z] API_KEYS 200: 1 key(s); this key [{'name': 'k1-stockholm', 'key_type': 'ed25519', 'scopes': ['read', 'write::trade'], 'subaccount': None}]; location attestation 2026-12-05T23:46:51Z, future
[2026-11-29T00:02:51Z] LIMITS 200 {'usage_tier': 'basic', 'read': {'bucket_capacity': 600, 'refill_rate': 200}, 'write': {'bucket_capacity': 100, 'refill_rate': 100}}
[2026-11-29T00:02:51Z] BALANCE 200 {'balance': 550, 'balance_dollars': '5.5000', 'portfolio_value': 0, 'breakdown': {0: '5.5000', 1: '0.0000', 2: '0.0000', 3: '0.0000'}}
[2026-11-29T00:02:52Z] RESTING 200 0 order(s)
[2026-11-29T00:02:53Z] POSITIONS 200 0 market position(s)
[2026-11-29T00:02:53Z] A1 the exchange trading PASS
[2026-11-29T00:02:53Z] A2 the API keys read, this key listed once, Ed25519 PASS
[2026-11-29T00:02:53Z] A3 the balance read, at least 0.01 on exchange index 0 PASS
[2026-11-29T00:02:53Z] A4 no resting order of the account's own PASS
[2026-11-29T00:02:53Z] G-AUTH PASS: 4 of 4
[2026-11-29T00:02:53Z] RECORD auth {"attestation":"2026-12-05T23:46:51Z, future","balance":{"balance":550,"balance_dollars":"5.5000","breakdown":{"0":"5.5000","1":"0.0000","2":"0.0000","3":"0.0000"},"portfolio_value":0},"keys":1,"this key":[{"key_type":"ed25519","name":"k1-stockholm","scopes":["read","write::trade"],"subaccount":null}]}
[2026-11-29T00:02:53Z] PEAK 30777344 bytes; refused by the hook 0; lookups 6; requests 6; exit 0
exit=0
```

### 2.10 What K2 needs (TZ-58 §1.7)

| fact | read |
|---|---|
| the location attestation's expiry | `2026-12-05T23:46:51Z`, `future` at 00:02:14 and 00:02:51 UTC on 2026-11-29: about 7 days after the run |
| G-SPORT | `ACCEPTED`: Kalshi took a sports market's order, `201`, listed, cancelled `200` and gone. No refusal, so no words of Kalshi's to quote |
| the key's scopes | `read`, `write::trade` |
| the balance by shard | `0`: `5.5000`; `1`: `0.0000`; `2`: `0.0000`; `3`: `0.0000` USD |
| the usage tier | `basic`: read 600 at 200 a second, write 100 at 100 a second |
| the lags | every order listed after 2 reads 1 s apart and gone after 2 reads; the balance back on its first read; create 456 to 466 ms; cancel by id 462 and 482 ms; cancel of every order 608 ms |

### 2.11 Every free-space and `MemAvailable` read, and every peak

The capture host's §0.0, §0.3 and §3.7 reads are quoted above: `MemAvailable` `230,858,752` (§0.0, session),
`302,903,296` (`00-ready.log`), `286,134,272` (§0.3) and `158,322,688` (§3.7, `154,612 kB`); free on `/var/lib`
`9,526,185,984`, `9,525,968,896`, `9,525,587,968` and `9,544,368,128`. The Kalshi host's mode reads:

| log | read |
|---|---|
| `kh/logs/40-host-before.log` | [2026-11-28T23:41:38Z] MemAvailable read 1: 656568320 bytes, floor 115104000 |
| `kh/logs/40-host-before.log` | [2026-11-28T23:41:38Z] available on /: 16940699648 bytes, floor 3321225472 |
| `kh/logs/41-venues.log` | [2026-11-28T23:41:42Z] MemAvailable read 1: 653561856 bytes, floor 115104000 |
| `kh/logs/41-venues.log` | [2026-11-28T23:41:42Z] available on /: 16940666880 bytes, floor 3321225472 |
| `kh/logs/42-files.log` | [2026-11-28T23:41:49Z] MemAvailable read 1: 655794176 bytes, floor 115104000 |
| `kh/logs/42-files.log` | [2026-11-28T23:41:49Z] available on /: 16940662784 bytes, floor 3321225472 |
| `kh/logs/62-host-after.log` | [2026-11-28T23:43:19Z] MemAvailable read 1: 654475264 bytes, floor 115104000 |
| `kh/logs/62-host-after.log` | [2026-11-28T23:43:19Z] available on /: 16940564480 bytes, floor 3321225472 |
| `kh/logs/70-keygen.log` | [2026-11-28T23:43:27Z] MemAvailable read 1: 648343552 bytes, floor 115104000 |
| `kh/logs/70-keygen.log` | [2026-11-28T23:43:27Z] available on /: 16940539904 bytes, floor 3321225472 |
| `kh/logs/72-auth.log` | [2026-11-29T00:02:13Z] MemAvailable read 1: 643559424 bytes, floor 115104000 |
| `kh/logs/72-auth.log` | [2026-11-29T00:02:13Z] available on /: 16940519424 bytes, floor 3321225472 |
| `kh/logs/73-roundtrip.log` | [2026-11-29T00:02:23Z] MemAvailable read 1: 650829824 bytes, floor 115104000 |
| `kh/logs/73-roundtrip.log` | [2026-11-29T00:02:23Z] available on /: 16940515328 bytes, floor 3321225472 |
| `kh/logs/74-auth-after.log` | [2026-11-29T00:02:49Z] MemAvailable read 1: 655552512 bytes, floor 115104000 |
| `kh/logs/74-auth-after.log` | [2026-11-29T00:02:49Z] available on /: 16940498944 bytes, floor 3321225472 |

Every peak, each under `48,000,000`, recorded and not asserted (V18):

| log | last line |
|---|---|
| `logs/02-fingerprint.log` | PEAK 28372992 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `logs/05-number.log` | PEAK 27328512 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `logs/05-refs.log` | PEAK 27328512 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `logs/08-methods.log` | PEAK 27328512 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `logs/08-methods.log` | PEAK 27328512 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `logs/10-number.log` | PEAK 27328512 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `logs/10-refs.log` | PEAK 27459584 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `logs/12-fingerprint.log` | PEAK 28504064 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `logs/20-selftest.log` | PEAK 27717632 bytes; refused by the hook 6; lookups 2; requests 0; exit 0 |
| `logs/30-scratch.log` | PEAK 27459584 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `logs/32-reclaim-scratch.log` | PEAK 27721728 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `kh/logs/40-host-before.log` | PEAK 28160000 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `kh/logs/41-venues.log` | PEAK 30781440 bytes; refused by the hook 0; lookups 3; requests 3; exit 0 |
| `kh/logs/42-files.log` | PEAK 28028928 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `kh/logs/44-sshd.log` | PEAK 28020736 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `kh/logs/50-selftest.log` | PEAK 28553216 bytes; refused by the hook 6; lookups 2; requests 0; exit 0 |
| `kh/logs/61-verify.log` | PEAK 28024832 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `kh/logs/62-host-after.log` | PEAK 28160000 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `kh/logs/70-keygen.log` | PEAK 28160000 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `kh/logs/71-keyid.log` | PEAK 28020736 bytes; refused by the hook 0; lookups 0; requests 0; exit 0 |
| `kh/logs/72-auth.log` | PEAK 30916608 bytes; refused by the hook 0; lookups 6; requests 6; exit 0 |
| `kh/logs/73-roundtrip.log` | PEAK 38629376 bytes; refused by the hook 0; lookups 29; requests 29; exit 0 |
| `kh/logs/74-auth-after.log` | PEAK 30777344 bytes; refused by the hook 0; lookups 6; requests 6; exit 0 |

### 2.12 The directories beside this session — §3.3

`scratch` named two directories `earlier`: `1ae443dd-…` and `eed3d0a8-…`. It named two `live`: `2138dced-…` and
`a73535a8-…`. The session's own `c04f9fb5-…` is excluded. **The Executor ran B-RECLAIM-SCRATCH, and it was not
refused**: `RECLAIM PASS`, and each `test -e` printed `exit=1`.

`logs/30-scratch.log`:

```
2026-11-28T23:42:52.173605147Z
[2026-11-28T23:42:52Z] TZ-58 tz58-kalshi-host.py scratch, /tmp/claude-0/-root-btc-5m-twap/c04f9fb5-9317-56a7-9dae-9fe2e5374ebf, python 3.12.3
[2026-11-28T23:42:52Z] running 3711724 started 2026-11-28T11:31:10Z claude
[2026-11-28T23:42:52Z] running 3711734 started 2026-11-28T11:31:12Z claude
[2026-11-28T23:42:52Z] running 3711743 started 2026-11-28T11:31:12Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-28T23:42:52Z] running 3711764 started 2026-11-28T11:31:14Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-28T23:42:52Z] running 3735217 started 2026-11-28T14:41:56Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-28T23:42:52Z] running 3790925 started 2026-11-28T23:37:11Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-28T23:42:52Z] 1ae443dd-8a73-5db4-8811-0d61fcca5e37 born 2026-11-28T12:23:16Z: earlier
[2026-11-28T23:42:52Z] 2138dced-be6f-48ad-9e5f-50c7352b519d born 2026-11-28T23:37:12Z: live, process [3790925]
[2026-11-28T23:42:52Z] a73535a8-aa89-47b2-bd39-b0152cc9c5a2 born 2026-11-28T11:31:15Z: live, process [3711724, 3711734, 3711743, 3711764]
[2026-11-28T23:42:52Z] eed3d0a8-2f0d-4fc4-8c45-99171f66a67e born 2026-11-28T12:23:15Z: earlier
[2026-11-28T23:42:52Z] PEAK 27459584 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

`logs/32-reclaim-scratch.log`:

```
[2026-11-28T23:43:00Z] TZ-58 tz58-kalshi-host.py reclaim, /tmp/claude-0/-root-btc-5m-twap/1ae443dd-8a73-5db4-8811-0d61fcca5e37 /tmp/claude-0/-root-btc-5m-twap/eed3d0a8-2f0d-4fc4-8c45-99171f66a67e, python 3.12.3
[2026-11-28T23:43:00Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/1ae443dd-8a73-5db4-8811-0d61fcca5e37, an earlier session's directory of 7 files: nothing of it is kept
[2026-11-28T23:43:00Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/eed3d0a8-2f0d-4fc4-8c45-99171f66a67e, an earlier session's directory of 0 files: nothing of it is kept
[2026-11-28T23:43:00Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 2975 -> 2975 files
[2026-11-28T23:43:00Z] PEAK 27721728 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
/tmp/claude-0/-root-btc-5m-twap/1ae443dd-8a73-5db4-8811-0d61fcca5e37 exit=1
/tmp/claude-0/-root-btc-5m-twap/eed3d0a8-2f0d-4fc4-8c45-99171f66a67e exit=1
```

## 3. Publication

- **Branch** `tz-58-kalshi-host`, commit `8286c562a1ef5ffd58c4fa5dbfe3d9b93d021250`, "TZ-58: K1, the Kalshi host -
  research/tz58-kalshi-host.py", on `origin/main` at `c910760`. `--numstat` printed `2359 0`, and `ls-remote` printed
  the worktree's `HEAD`. **PR #57**, https://github.com/seahomebatumi-ai/btc-5m-twap/pull/57, open, not merged by the
  Executor.
- **No Release** (TZ-58 §2). The run's records are the logs above, kept in `/root/btc-forensics/` (§9).
- **The report** goes to `main` alone, in one commit.

`logs/10-number.log`:

```
2026-11-28T23:42:20.479149941Z
[2026-11-28T23:42:20Z] TZ-58 tz58-kalshi-host.py number, , python 3.12.3
[2026-11-28T23:42:20Z] origin/main c91076018c174af81c95bbcfccc275ed9ff4f92e: 137 paths under CryptoTZ/ and CryptoReports/; of the number TZ-58-: ['CryptoTZ/TZ-58-kalshi-host.md'] and []
[2026-11-28T23:42:20Z] NUMBER PASS - 2 of 2
[2026-11-28T23:42:20Z] PEAK 27328512 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

`logs/10-refs.log`:

```
2026-11-28T23:42:20.562358742Z
[2026-11-28T23:42:20Z] TZ-58 tz58-kalshi-host.py refs, , python 3.12.3
[2026-11-28T23:42:21Z] REF c91076018c174af81c95bbcfccc275ed9ff4f92e	HEAD
[2026-11-28T23:42:21Z] REF c91076018c174af81c95bbcfccc275ed9ff4f92e	refs/heads/main
[2026-11-28T23:42:21Z] REFS HEAD                                     1
[2026-11-28T23:42:21Z] REFS refs/heads/main                          1
[2026-11-28T23:42:21Z] REFS refs/heads/tz-*                          32
[2026-11-28T23:42:21Z] REFS refs/pull/*/head                         55
[2026-11-28T23:42:21Z] REFS refs/tags/pairbook-streams-*             59
[2026-11-28T23:42:21Z] REFS refs/tags/rewardbook-streams-*           123
[2026-11-28T23:42:21Z] REFS refs/tags/tz-01a-dataset                 1
[2026-11-28T23:42:21Z] REFS refs/tags/tz-01a-dataset^{}              1
[2026-11-28T23:42:21Z] REFS refs/tags/tz-27-pairbook-streams         1
[2026-11-28T23:42:21Z] REFS refs/tags/tz-27-pairbook-streams^{}      1
[2026-11-28T23:42:21Z] REFS refs/tags/tz-44-l0-inputs                1
[2026-11-28T23:42:21Z] REFS refs/tags/tz-45-l0-rule-w-inputs         1
[2026-11-28T23:42:21Z] REFS refs/tags/tz-56a-k0-inputs               1
[2026-11-28T23:42:21Z] REFS refs/tags/tz-57-k0-poly-inputs           1
[2026-11-28T23:42:21Z] REFS 279 lines; refs/heads/tz-58-kalshi-host absent
[2026-11-28T23:42:21Z] PEAK 27459584 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
exit=0
```

`logs/11-worktree.log`:

```
2026-11-28T23:42:21.109192496Z
Preparing worktree (new branch 'tz-58-kalshi-host')
branch 'tz-58-kalshi-host' set up to track 'origin/main'.
HEAD is now at c910760 Add files via upload
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  /root/tz58-work/wt/research/tz58-kalshi-host.py
2359	0	research/tz58-kalshi-host.py
[tz-58-kalshi-host 8286c56] TZ-58: K1, the Kalshi host - research/tz58-kalshi-host.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 1 file changed, 2359 insertions(+)
 create mode 100644 research/tz58-kalshi-host.py
8286c562a1ef5ffd58c4fa5dbfe3d9b93d021250
```

`logs/13-push.log`:

```
2026-11-28T23:42:27.995408610Z
remote: 
remote: Create a pull request for 'tz-58-kalshi-host' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-58-kalshi-host        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-58-kalshi-host -> tz-58-kalshi-host
branch 'tz-58-kalshi-host' set up to track 'origin/tz-58-kalshi-host'.
push exit=0
8286c562a1ef5ffd58c4fa5dbfe3d9b93d021250	refs/heads/tz-58-kalshi-host
```

`logs/14-pr.log`:

```
2026-11-28T23:42:34.991945188Z
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/57
pr exit=0
```

Contract §4.2's self-check:

`logs/99-selfcheck.log`:

```
2026-11-29T00:03:19.638046224Z
0
research/tz58-kalshi-host.py
selfcheck done
```

The first line prints `0`, the diff names one path, and the `.parquet`/`.zip` grep prints nothing.

## 4. Gate

**K1 READY** — KH, G-SPEC, G-PLACE, G-KALSHI, G-CLOCK, G-SSH, G-SWAP, G-LOG, G-KEYGEN, G-AUTH, G-RT and G-STOP, 12 of
12 PASS; G-SPORT `ACCEPTED`, which decides nothing of K1.

| gate | PASS when | read | verdict |
|---|---|---|---|
| KH | KH1 to KH5, 5 of 5 | 5 of 5, `host before` and `host after` | PASS |
| G-SPEC | `MemTotal` ≥ `900,000,000` and root FS ≥ `20,000,000,000` | `1,002,115,072`; `24,566,575,104`; 2 of 2 at both reads | PASS |
| G-PLACE | 200, `blocked` boolean, `SE`, own address | 200, `False`, `SE`, own address, first read | PASS |
| G-KALSHI | both `200` of their shape | both on read 1 | PASS |
| G-CLOCK | `NTPSynchronized` `yes`, every skew ≤ 3 s | `yes`; `0.146`, `0.620`, `0.101` s | PASS |
| G-SSH | K1 to K6, 6 of 6 | 5 of 5 on the host; K6 `publickey` alone | PASS |
| G-SWAP | S1 to S6, 6 of 6 | 6 of 6 | PASS |
| G-LOG | G1 to G5, 5 of 5 | 5 of 5 | PASS |
| G-KEYGEN | a to d, 4 of 4 | 4 of 4 | PASS |
| G-AUTH | A1 to A4, 4 of 4 | 4 of 4 | PASS |
| G-RT | 8 of 8 | 8 of 8 | PASS |
| G-STOP | 4 of 4 | 4 of 4 | PASS |
| G-SPORT | recorded | `ACCEPTED` | recorded |

The deciding count: 12 of 12 gates, `1.000`.

## 5. Validation

Every check is an assert of the mode or command named, quoted in §2 and §3.

- **V1** `FINGERPRINT PASS: revision 2026-11-28-e; anchors 6 of 6, 4 re-derived; rows 76: frozen 73 of 73 equal,
  tracked 2, reported 1`, by `I0` and by `I`. Asserted.
- **V2** `NUMBER PASS - 2 of 2`, twice. Refs by kind, 279 lines; `refs/heads/tz-58-kalshi-host absent` before the push,
  twice. Asserted.
- **V3** One file `created` at 2,359 lines, 118,906 bytes and `8db15b71…`. The Kalshi host's copy has the same
  `sha256sum` and `wc -lc`. Asserted.
- **V4** `--numstat` `2359 0`; `ls-remote` `8286c56…`, the worktree's `HEAD`. Asserted.
- **V5** 7 of 7; the margin printed. Asserted.
- **V6** `R true` `exit=0`, every read with its instant; the key's fingerprint
  `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`; the alias's settings without its address; one `ED25519` key
  pinned, `FP`; `root`, `work tree exit=1`; `vultr`, `en_US.UTF-8`. Asserted.
- **V7** `KH PASS: 5 of 5` and `G-SPEC PASS: 2 of 2`, twice. Asserted.
- **V8** `G-PLACE PASS`, `G-KALSHI PASS`, `G-CLOCK PASS`, `VENUES PASS: 3 of 3`, and IPv6's state. Asserted.
- **V9** `SELFTEST PASS: 51 checks, 51 passed; refused by the hook: 6` on each host. Asserted.
- **V10** The listing; `RECLAIM PASS`; each `test -e` `exit=1`. Asserted.
- **V11** The methods before; five `FILE` lines at their SHA-256; `B-SSH exit=0`; `CONFIRMED`;
  `G-SSH on the Kalshi host PASS: 5 of 5`; `G-SSH K6 publickey alone, from outside: PASS`. Asserted.
- **V12** `files exit=0`, `rsyslog exit=0`, `swap exit=0`, `B-CONFIGURE exit=0`; `G-SWAP PASS: 6 of 6`;
  `G-LOG PASS: 5 of 5`. Asserted.
- **V13** Four `PASS` lines, the public key's three lines and its SHA-256, `G-KEYGEN PASS: 4 of 4`. Asserted.
- **V14** The handover at 23:43:30 UTC and the reply at 00:02:06 UTC; `KEY-ID 9238c066... written to
  /etc/kalshi-bot/key-id, 0o600`. Asserted.
- **V15** Four `PASS` lines and `G-AUTH PASS: 4 of 4`; the key's facts, the attestation, the tier, the balance by shard
  and the positions. Asserted.
- **V16** `SELECT W`, `SELECT S`, both `MARKET` lines, every `ORDER`, `LISTED`, `CANCEL` and `ACCOUNT` line;
  `G-RT PASS: 8 of 8`; `G-STOP PASS: 4 of 4`; `G-SPORT ACCEPTED`; `RECORD FILE` and its SHA-256; the `auth` after,
  `A4 … PASS`. Asserted.
- **V17** Three transient units `inactive`; `/etc/kalshi-bot` holds three files `600 root`; `scp exit=0` and
  `diff exit=0`; the capture host's units as at §0.3; the self-check `0`, one path, nothing. Asserted.
- **V18** Every mode's `PEAK` under `48,000,000`; the largest is `roundtrip`'s `38,629,376`. Recorded, not asserted.
- **V19** `RECLAIM PASS`; `/root/tz58-work` gone on both hosts, `exit=1` each; the worktrees; the forensic store's
  count, `3,015`. Quoted under B-RECLAIM-OWN below. Asserted.

`logs/20-selftest.log`, its last lines (the whole log is in the forensic store):

```
[2026-11-28T23:42:45Z] ok   the hook refuses the private key read in this mode
[2026-11-28T23:42:45Z] SELFTEST PASS: 51 checks, 51 passed; refused by the hook: 6
[2026-11-28T23:42:45Z] PEAK 27717632 bytes; refused by the hook 6; lookups 2; requests 0; exit 0
exit=0
```

`kh/logs/50-selftest.log`, its last lines (the whole log is in the forensic store):

```
[2026-11-28T23:42:48Z] ok   the hook refuses the private key read in this mode
[2026-11-28T23:42:48Z] SELFTEST PASS: 51 checks, 51 passed; refused by the hook: 6
[2026-11-28T23:42:48Z] PEAK 28553216 bytes; refused by the hook 6; lookups 2; requests 0; exit 0
exit=0
```

### The copy of the Kalshi host's logs, and its reclaim

`logs/80-kh-copy.log`:

```
2026-11-29T00:03:07.288779580Z
scp exit=0
logs/40-host-before.log: OK
logs/41-venues.log: OK
logs/42-files.log: OK
logs/43-B-SSH.log: OK
logs/44-sshd.log: OK
logs/50-selftest.log: OK
logs/60-B-CONFIGURE.log: OK
logs/61-verify.log: OK
logs/62-host-after.log: OK
logs/70-keygen.log: OK
logs/71-keyid.log: OK
logs/72-auth.log: OK
logs/73-roundtrip.log: OK
logs/74-auth-after.log: OK
rt/record.json: OK
diff exit=0
```

B-RECLAIM-KH, the Executor's, at 00:03 UTC on 2026-11-29, unrefused:

```
exit=1
-rw-------   1 root root  119 Nov 28 23:43 ed25519.key
-rw-------   1 root root  113 Nov 28 23:43 ed25519.pub
-rw-------   1 root root   37 Nov 29 00:02 key-id
R exit=0
```

### B-RECLAIM-OWN, quoted from the session

Run by the Executor at 00:05:43 UTC on 2026-11-29, after the report was drafted; nothing was refused. Its output, not
written to any file, verbatim:

```
[2026-11-29T00:05:43Z] TZ-58 tz58-kalshi-host.py reclaim, /root/tz58-work, python 3.12.3
[2026-11-29T00:05:43Z] reclaim: /root/tz58-work/wt skipped: no file but its HEAD's, and HEAD 8286c562a1ef5ffd58c4fa5dbfe3d9b93d021250 is its upstream's
[2026-11-29T00:05:43Z] R copied 5b4b7941e701d466819e06b3d5e420975ca435da246a4f8da1968a7d75c9d7a7 /root/btc-forensics/tz58-work--kh--remote.sha256
[2026-11-29T00:05:43Z] R copied 558dc15b0865bd9c7969628b2af5e8aacee0e37bdd7a54cba3957f9a306a584c /root/btc-forensics/tz58-work--kh--logs--40-host-before.log
[2026-11-29T00:05:43Z] R copied 514f363eb7cee38cbb53c0d58e91c46fc4c9a91b7351648fff885ae7884d4062 /root/btc-forensics/tz58-work--kh--logs--41-venues.log
[2026-11-29T00:05:43Z] R copied f017a99a2a6173f1f7d3b2a8cc380ee6b60223af1d90b3a88b159b4c6457f069 /root/btc-forensics/tz58-work--kh--logs--42-files.log
[2026-11-29T00:05:43Z] R copied 293c12366773321bc94ae0b4e7b263860727cadd611603e9ed55bb4bd718e147 /root/btc-forensics/tz58-work--kh--logs--43-B-SSH.log
[2026-11-29T00:05:43Z] R copied 3afab00e4c369413230d3cf0599aa9f736a6becc9899f177d3a61df59f3bafc9 /root/btc-forensics/tz58-work--kh--logs--44-sshd.log
[2026-11-29T00:05:43Z] R copied 6b46c254ff05b5279bf0ba3908520645977c9cb758f7d77269337aea883a5e1f /root/btc-forensics/tz58-work--kh--logs--50-selftest.log
[2026-11-29T00:05:43Z] R copied e16008f05c9541dc581a8013d857353312bf463c357bad206dc3db21712c2ec1 /root/btc-forensics/tz58-work--kh--logs--60-B-CONFIGURE.log
[2026-11-29T00:05:43Z] R copied 108d8ebe6dd35c076d25b2a35a11ad873d168726bc51efbfec22ab95a35ace7e /root/btc-forensics/tz58-work--kh--logs--61-verify.log
[2026-11-29T00:05:43Z] R copied 5a0b1ac83b5b2ef72d465d142e08ad42be46f1638add381666b6d451e24a31e4 /root/btc-forensics/tz58-work--kh--logs--62-host-after.log
[2026-11-29T00:05:43Z] R copied 9e1715fde41438ce71fea5570cea9125ad3b19297715c832a53ad410119eb1bd /root/btc-forensics/tz58-work--kh--logs--70-keygen.log
[2026-11-29T00:05:43Z] R copied 9f8061142526a618457d6db345f68c30b6f4ea5a78282aa2a68d6522d877c4c4 /root/btc-forensics/tz58-work--kh--logs--71-keyid.log
[2026-11-29T00:05:43Z] R copied e2286f88e45c9532fae3aeba152ee412f8c9c5474e19964ae394b9df07f81dbe /root/btc-forensics/tz58-work--kh--logs--72-auth.log
[2026-11-29T00:05:43Z] R copied 62f7b0e7c5e6d39f8c66a5256f08b427de82d6110e93814ab29e837680c4aa36 /root/btc-forensics/tz58-work--kh--logs--73-roundtrip.log
[2026-11-29T00:05:43Z] R copied d9f88770e7dc6df7fcc55e5f37f9042f937605eff1c472dddcf7e87751446ffd /root/btc-forensics/tz58-work--kh--logs--74-auth-after.log
[2026-11-29T00:05:43Z] R copied b206c36015b4f10864688cc6d7037662e7e34ab0363a5310b4c45349757a74de /root/btc-forensics/tz58-work--kh--rt--record.json
[2026-11-29T00:05:43Z] R copied 75ad0d27f9103a77dd32805512654ad3f2e297c0b008b2aa3e7405bef65a10a5 /root/btc-forensics/tz58-work--logs--00-ready.log
[2026-11-29T00:05:43Z] R copied f3d51f98a3eabb0472d0092a01588f1c12a2b9d45c4e96689b967187504ba6b7 /root/btc-forensics/tz58-work--logs--01-stage.log
[2026-11-29T00:05:43Z] R copied a256268dbf30352e7e3474a18edff0255e77bae2ef1f16f28f29a622ced8579b /root/btc-forensics/tz58-work--logs--02-fingerprint.log
[2026-11-29T00:05:43Z] R copied 55e9e11556713a05f96cb7679b20f8107caaedd1c120b5d54aac0524b30d6bee /root/btc-forensics/tz58-work--logs--03-host-gate.log
[2026-11-29T00:05:43Z] R copied 0db99e0939e816f94d3ae2426b8fe4e3412fa45498761862c4786a1d9d50a2e2 /root/btc-forensics/tz58-work--logs--05-number.log
[2026-11-29T00:05:43Z] R copied 2d74ec8b48dbaf4432d86d0a5f84141561751b4a2a8748421848ddba6a87b3b0 /root/btc-forensics/tz58-work--logs--05-refs.log
[2026-11-29T00:05:43Z] R copied dd836421d5b88edb23265da408c2eabbeb6f13d62fdae2b369a538ddda38d37a /root/btc-forensics/tz58-work--logs--06-access.log
[2026-11-29T00:05:43Z] R copied 24d77d863c8ec81c4edae899b124d193359cd98dbadb69fabf1bd3f37521cd3b /root/btc-forensics/tz58-work--logs--07-copy.log
[2026-11-29T00:05:43Z] R copied e748c7bddd8e34f88ca87918bc64d1269b8fb6e32a8363eb46fdcc8063c6dd50 /root/btc-forensics/tz58-work--logs--08-methods.log
[2026-11-29T00:05:43Z] R copied 76d8d42fadf473cd137441eb94cc971e73c43aa664e8633bbc8ad2c004130d5d /root/btc-forensics/tz58-work--logs--09-B-SSH-confirm.log
[2026-11-29T00:05:43Z] R copied be9fb9dfb1f22297447e0dae8eb08792cddaecbe3e288473bcdde4797ed8621a /root/btc-forensics/tz58-work--logs--10-number.log
[2026-11-29T00:05:43Z] R copied e85f9c1cb72083f27717c5ed54a64f3ecdf76007951d4b720d46ab7ff80e0ddc /root/btc-forensics/tz58-work--logs--10-refs.log
[2026-11-29T00:05:43Z] R copied 990751f801d345913b77866b6738ad2d119c10e597519204a7323ec7ed87911a /root/btc-forensics/tz58-work--logs--11-worktree.log
[2026-11-29T00:05:43Z] R copied 22989d5d13b4ffc2e224ea6acfd578979f73752178d4786b68e39269e7e6da37 /root/btc-forensics/tz58-work--logs--12-fingerprint.log
[2026-11-29T00:05:43Z] R copied bf1f57e7b259176976c9dc9da6bbb5a066a16272082987fd89d0e50a2058a1fa /root/btc-forensics/tz58-work--logs--13-push.log
[2026-11-29T00:05:43Z] R copied 4ce382bbe37961c6fd4a855c5f70a8d076f83e49af1ef388901c276e785c5f85 /root/btc-forensics/tz58-work--logs--14-pr.log
[2026-11-29T00:05:43Z] R copied 16bc008227410e7cdb921bfece86754bcdc6d1a20e6c2f285bf161ac811922cf /root/btc-forensics/tz58-work--logs--20-selftest.log
[2026-11-29T00:05:43Z] R copied 49fbc57a96b4fdf0a994179569e08690f724143eedab85f1ff35f6338c1dbb03 /root/btc-forensics/tz58-work--logs--30-scratch.log
[2026-11-29T00:05:43Z] R copied 9bacf34b40dde01a95f0121a4ab0aac3c333b1116b8388f80d537e6cf3863ea2 /root/btc-forensics/tz58-work--logs--32-reclaim-scratch.log
[2026-11-29T00:05:43Z] R copied 22beba57fb17e46dbbc00891c42454ec29ed239a1f1710623687ef760d6b7b27 /root/btc-forensics/tz58-work--logs--35-key-handover.log
[2026-11-29T00:05:43Z] R copied 4f116503cd2312e1d7558dfce0a35b42097978a4426095fdb9de6dbe6f800de1 /root/btc-forensics/tz58-work--logs--80-kh-copy.log
[2026-11-29T00:05:43Z] R copied 74a5607610f18ed5fa5289634deaee08f8497586e8d25017fa243ff300e2860a /root/btc-forensics/tz58-work--logs--90-closing.log
[2026-11-29T00:05:43Z] R copied 0e20c003ef8401e3d27b9e0b3cace0e653c0cc2f112b042147c38e1792847808 /root/btc-forensics/tz58-work--logs--99-selfcheck.log
[2026-11-29T00:05:43Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz58-work--stage--research--tz58-kalshi-host.py
[2026-11-29T00:05:43Z] RECLAIM PASS: 40 files considered, 40 copied, 0 already held; the forensic store 2975 -> 3015 files
[2026-11-29T00:05:43Z] PEAK 27721728 bytes; refused by the hook 0; lookups 0; requests 0; exit 0
reclaim exit=0
exit=0
exit=0
exit=1
/root/btc-5m-twap       c910760 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
3015
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 9562066944
```

`/root/tz58-work` is gone on both hosts, `exit=1` on each. The worktrees are the two map §3 names. The forensic store
holds `3,015` files. **Kept on the capture host:** the Executor's key `/root/.ssh/kalshi-host` and its `.pub`, the alias,
and the pinned host keys. **Kept on the Kalshi host:** the sshd drop-in, the journald and sysctl files, the swap's state,
root's one authorized key (the Executor's), and `/etc/kalshi-bot/` with its three files.

## 6. What could not be implemented as written

1. **The Key ID in full in one log line.** `keyid`'s header line, Appendix A's own, prints the mode's argument, so
   `71-keyid.log` line 2 on the Kalshi host carries the whole Key ID. That log is now in the forensic store as
   `tz58-work--kh--logs--71-keyid.log`. This report masks it to `9238c066...` wherever it quotes that log. A scan of
   every log and the record found the full Key ID in that one line alone, and the host's address in no file.
2. **Reads of the Executor's own outside the named commands.**
   - Before B-SSH, the Executor printed lines 159 to 196 of the staged instrument (`BSSH_TEXT`, Appendix A's text) with
     `grep -A` to see which log B-SSH writes. That is part of a work-tree file printed by a command the TZ does not name
     (prohibition 6, map §7 item 118). The text printed is Appendix A's, published in the TZ.
   - For the scan in item 1, the alias's `HostName` was read into a shell variable and only its length was printed (12
     characters). The address itself was not printed or written.
   - `cat /root/.ssh/kalshi-host.pub`, the Executor's SSH public key, was printed so that B-ACCESS-KEY's fallback line
     could be written in.
3. **The access wait's helper.** The 30-second `R true` reads ran as a background loop from a helper script in the
   session's scratchpad. Each read was written with its instant to `06-access.log`. The harness kept the loop's single
   output line, `ACCESS exit=0 at 2026-11-28T23:41:17.824123164Z`, under the session's `tasks/`. The loop's first call
   ended at the first `exit=0`, the 6th read.
4. **Order of the B-ACCESS handover.** The line `B-ACCESS handed over` (23:38:54 UTC) was written to the log, and the
   loop started, a few seconds before the Russian message reached the Boss. B-KEY's message went out after the line
   `35-key-handover.log` records, verbatim, with one English status sentence before it.
5. **The readiness read was run twice:** once in the session, `ready=1` at 23:38:04 UTC, before the work tree existed,
   and then into `00-ready.log` (23:38:14 UTC), as §0.0 says.
6. **Refs.** 279 lines against the map's 276: `rewardbook-streams-*` 123 against 119 (the archive's runs), and
   `refs/pull/56/merge` gone with PR #56's merge. These were named and not blocking, as §0.5 says.
7. **Order ids masked alike.** Kalshi's three order ids share their first eight characters, so each masks to
   `01a2249c...`. Each order is told apart by its client id (§2.9).
8. **The commit's identity** was set automatically, `root <root@vultr.guest>`, the capture host's own, as for earlier
   TZs' instrument commits. The commit message is the TZ's, verbatim, with no trailer. The pull request's body is the
   Executor's; the TZ fixes only its title.
9. **The classifier refused nothing.** Every block named B-… and every step on the Kalshi host ran in the session.
   **The Boss ran B-ACCESS** (§2.2) and answered B-KEY; no other block was run by him.
10. `host after`'s output in the session was filtered by `grep` for reading. The log was written whole and is quoted
    whole in §2.3.
