# TZ-57 — K0's second look on Polymarket: the favourite at a traded price in [0.80, 0.95), held to settlement, over TZ-56a's 5,000 members and 5,000 more — REPORT

**Status: EXECUTED. K0's second look on Polymarket: UNDECIDABLE.** Every gate passed: FINGERPRINT, NUMBER, SELFTEST 67
of 67 and 29 of 29, G-PROBE 2 of 2, FETCH56 3 of 3, G-REHEARSAL 10 of 10, G-FRAME, G-SET 5,000 members, DETERMINISM 2
of 2 and the second runs of `score` and `pack` byte for byte, G-UPLOAD 5 of 5, G-DOWNLOAD 5 of 5, G-TAG, G-STILL. The
EARN capital's log at the 10,000th member is `4.043837` against `ln 400` = `5.991465`. It stood at `5.544303` at
TZ-56a's 5,000th member, so the new members lowered it. Through §1's decisions, **no live step of the favourite opens
on Polymarket. The sequence stays open: a further look continues it only by a TZ of its own, on days no one has read.**
Kalshi's K1 goes on whatever this reads.

- Executor model: Claude Opus 5.5, the model the TZ names.
- Branch `tz-57-k0-poly-second-look` at `c4877a97f5ae818723d55838773376b4b3d99ea7`. Pull request #56 is open and not
  merged.
- Release `tz-57-k0-poly-inputs`, a lightweight tag at `c4877a97f5ae818723d55838773376b4b3d99ea7`. It holds 5 assets,
  `151,889,390` bytes, verified anonymously.
- The host: the capture host (H1, H2). The work tree `/root/tz57-work`, reclaimed by §9.
- Whole run from §0.0's `mkdir` at 12:23 UTC to `verify` at 12:52:33 UTC on 2026-11-28, about 29 minutes.
- Files named by SHA-256 (§8 of the TZ):
  - `state.json` `bda4ccd487940f956663027606a663d32a1e3fcb46601c1267b974840385cccb`
  - `release-set.json` `8ac65cd8c10869fd9c14c228dd1c0224ded41d7af0dcfd5134d5ddd6b6630e3a`
  - `verify.json` `3d282a84ea9b93be5464148a097570e4f49e7ad8542f5be4e9ca601373f0dd37`
  - `run/score.json` `6deaaec7881e3bf9cd0d07b9d7ed9a0f824fe98b20cf0fb629075a1529c9a63d`
  - `read-ledger.jsonl` `abaaf3867d070b663a57d8e912c013da4e56bc4f450b6a35324b42c57c9e0d60`
  - `release-notes.md` `56dcdb6769c5b0fb6425689dcaab17659481108acb60f751a97a519195948aff`
  - `run/frame-polymarket.jsonl` `ad868517b79a872f03f5e8d492bb3e980dc53f16a795aa2e31f90fd5d073908e`
  - `run/draws-polymarket.jsonl` `df3692dff0b2421b8d1a352f78f6fab3de52845f05283ffe24548c624c5cd3e3`

## 0. Fingerprint

`I0 fingerprint` (`logs/02-fingerprint.log`), contract §1 steps 3 and 4 asserted inside the instrument:

```
FINGERPRINT PASS: revision 2026-11-28-b; anchors 6 of 6, 4 re-derived; rows 75: frozen 72 of 72 equal, tracked 2, reported 1
```

Revision string read: `2026-11-28-b`. Anchors read from map §0, equal to the TZ header's six:

| anchor | map §0 | TZ header | re-derived |
|---|---|---|---|
| `A1` | `229a944f2d51` | `229a944f2d51` | — |
| `A2` | `6c5089330629` | `6c5089330629` | equal |
| `A3` | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` | — |
| `A4` | `6ac6e10aeabc` | `6ac6e10aeabc` | equal |
| `A5` | `0f6c90451cbd` | `0f6c90451cbd` | equal |
| `A6` | `729f0bcdbee3` | `729f0bcdbee3` | equal |

Every row of map §0's table at revision `2026-11-28-b`, as `fingerprint` printed it from the primary checkout at
`8825bd8`. Lines are `wc -l`'s count and bytes the file's size:

| path | lines | bytes | state | SHA-256 |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1124 | 222404 | reported | `86b7251d08b7d0524181288ad1644be5439df9bd267a12001a9e10a4e29c0b18` |
| `BTC-EXECUTOR-INSTRUCTIONS.md` | 235 | 11255 | frozen — equal | `6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617` |
| `research/twap-divergence.py` | 1135 | 50928 | frozen — equal | `6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473` |
| `research/selftest-twap-divergence.py` | 376 | 16736 | frozen — equal | `ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a` |
| `research/tz02-distribution.py` | 334 | 14511 | tracked | `f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4` |
| `research/pfair.py` | 441 | 19357 | frozen — equal | `729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68` |
| `research/selftest-pfair.py` | 619 | 32559 | frozen — equal | `b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa` |
| `research/tz06-calibration.py` | 577 | 27138 | frozen — equal | `715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f` |
| `research/tz07a-variance-time.py` | 623 | 28414 | frozen — equal | `513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771` |
| `research/tz07b-settlement-dispersion.py` | 515 | 24926 | frozen — equal | `424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc` |
| `research/tz08a-out-of-sample.py` | 745 | 38822 | frozen — equal | `37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c` |
| `research/tz09-disk-inventory.py` | 894 | 41004 | frozen — equal | `b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6` |
| `research/tz10b-sigma-or-link.py` | 1224 | 61018 | frozen — equal | `406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088` |
| `research/tz11a-student-link.py` | 1231 | 64732 | frozen — equal | `0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839` |
| `research/tz12-sized-gate.py` | 1157 | 61637 | frozen — equal | `d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999` |
| `research/tz13-sized-gate-test3.py` | 1074 | 53901 | frozen — equal | `a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd` |
| `research/tz14-quote-inventory.py` | 2124 | 109972 | frozen — equal | `978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02` |
| `research/tz15-phase2-gate.py` | 1517 | 73799 | frozen — equal | `66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3` |
| `research/tz16a-phase2-decisive-gate.py` | 2198 | 111192 | frozen — equal | `3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125` |
| `research/tz17-settlement-chain.py` | 1102 | 38622 | frozen — equal | `e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92` |
| `research/tz18a-chainbook-capture.py` | 1683 | 69517 | frozen — equal | `e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae` |
| `research/tz20-capture-under-systemd.py` | 771 | 36528 | frozen — equal | `104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7` |
| `research/tz21-recorder-memory.py` | 1284 | 59009 | frozen — equal | `d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f` |
| `research/tz23-maker-m0.py` | 1184 | 54885 | frozen — equal | `6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f` |
| `research/tz24-nesting-b2.py` | 1535 | 76142 | frozen — equal | `4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b` |
| `research/tz26-nesting-b3-capture.py` | 2492 | 118466 | frozen — equal | `caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec` |
| `research/tz27-pairbook-archive.py` | 2078 | 106284 | frozen — equal | `2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673` |
| `research/tz28-pairbook-archive-timer.py` | 1438 | 74576 | frozen — equal | `46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4` |
| `research/tz29-maker-m0-second-look.py` | 1225 | 68959 | frozen — equal | `18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905` |
| `research/tz30-nesting-b3-measure.py` | 2518 | 131119 | frozen — equal | `93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab` |
| `research/tz31-who-earns.py` | 1523 | 84775 | frozen — equal | `7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765` |
| `research/tz32-our-quoting.py` | 2576 | 138209 | frozen — equal | `6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61` |
| `research/tz33-reward-book-capture.py` | 3542 | 175160 | frozen — equal | `a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670` |
| `research/tz34-rewardbook-archive-timer.py` | 1791 | 99388 | frozen — equal | `1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72` |
| `research/tz35-advisor-deploy.py` | 802 | 42049 | frozen — equal | `d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5` |
| `research/tz36-advisor-trust.py` | 582 | 32925 | frozen — equal | `a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5` |
| `research/tz37-capital-allocation.py` | 808 | 51269 | frozen — equal | `eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb` |
| `research/tz38-adv3-pit-validation.py` | 1782 | 90181 | frozen — equal | `579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b` |
| `research/tz39-advisor-checks.py` | 1139 | 73892 | frozen — equal | `18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3` |
| `research/tz40-advisor-strong.py` | 1436 | 95474 | frozen — equal | `4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b` |
| `research/tz42-advisor-registry.py` | 2088 | 134077 | frozen — equal | `b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f` |
| `research/tz43-l0-our-quote.py` | 3056 | 152905 | frozen — equal | `48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf` |
| `research/tz44-l0-inputs-release.py` | 1616 | 90703 | frozen — equal | `0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190` |
| `research/tz45-l0-rule-w.py` | 4299 | 233655 | frozen — equal | `4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4` |
| `research/tz46-capture-room.py` | 1644 | 88254 | frozen — equal | `363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6` |
| `research/tz49-live-host.py` | 2127 | 113254 | frozen — equal | `efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b` |
| `research/tz53-l1-account.py` | 3324 | 188378 | frozen — equal | `e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94` |
| `research/tz54-liq-guard.py` | 3323 | 188349 | frozen — equal | `fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf` |
| `research/tz55-liq-guard-v2.py` | 3323 | 188383 | frozen — equal | `1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35` |
| `research/tz56-k0-favourite.py` | 2269 | 116543 | frozen — equal | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `docs/l1-sign.html` | 218 | 11846 | frozen — equal | `f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528` |
| `research/recorder/recorder.py` | 651 | 27821 | frozen — equal | `0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7` |
| `research/recorder/config.py` | 112 | 4773 | frozen — equal | `8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d` |
| `research/recorder/manifest.py` | 254 | 10002 | frozen — equal | `79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045` |
| `research/recorder/analyze.py` | 813 | 34705 | frozen — equal | `eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d` |
| `research/recorder/probe.py` | 227 | 9324 | frozen — equal | `50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2` |
| `research/recorder/selftest.py` | 573 | 30591 | frozen — equal | `c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90` |
| `deploy/systemd/btc-recorder.service` | 23 | 707 | frozen — equal | `3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1` |
| `deploy/systemd/btc-chainbook.service` | 22 | 724 | frozen — equal | `a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2` |
| `deploy/systemd/btc-pairbook.service` | 22 | 761 | frozen — equal | `ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8` |
| `deploy/systemd/btc-pairbook-archive.service` | 17 | 794 | frozen — equal | `2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7` |
| `deploy/systemd/btc-pairbook-archive.timer` | 13 | 417 | frozen — equal | `07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913` |
| `deploy/systemd/btc-rewardbook.service` | 23 | 817 | frozen — equal | `7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec` |
| `deploy/systemd/btc-rewardbook-archive.service` | 17 | 810 | frozen — equal | `a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f` |
| `deploy/systemd/btc-rewardbook-archive.timer` | 12 | 435 | frozen — equal | `7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824` |
| `deploy/systemd/adv3-bot.service` | 27 | 863 | frozen — equal | `82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66` |
| `deploy/systemd/l1-bot.service` | 29 | 1014 | frozen — equal | `a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266` |
| `engine/l1-bot.py` | 3656 | 188968 | frozen — equal | `98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214` |
| `deploy/systemd/liq-guard.service` | 30 | 1086 | frozen — equal | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` |
| `guard/liq-guard.py` | 2772 | 148628 | frozen — equal | `6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a` |
| `advisor/RULE-ADV-3.txt` | 33 | 3203 | frozen — equal | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` |
| `advisor/adv3.py` | 895 | 51834 | frozen — equal | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
| `advisor/adv3-bot.py` | 2548 | 157438 | frozen — equal | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` |
| `advisor/selftest-adv3.py` | 256 | 19111 | frozen — equal | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` |
| `.gitignore` | 5 | 252 | tracked | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` |

`NUMBER` (`logs/05-number.log`):

```
origin/main 8825bd8b645bbe348f3de5dd624491f0cf41152f: 135 paths under CryptoTZ/ and CryptoReports/; of the number TZ-57-: ['CryptoTZ/TZ-57-k0-poly-second-look.md'] and []
NUMBER PASS - 2 of 2
```

Refs on `origin` (`logs/05-refs.log`, `logs/05-refs-summary.log`): 272 lines — `HEAD`, 32 heads, 54 pull refs, 185
tags. Lines that differ from map §1's read (271 lines, 184 tags):

```
8825bd8b645bbe348f3de5dd624491f0cf41152f	HEAD
8825bd8b645bbe348f3de5dd624491f0cf41152f	refs/heads/main
6a615257277d3c94dafd4d39783499560a344648	refs/tags/rewardbook-streams-1795861820
```

`HEAD` and `main` stand at `8825bd8`, this TZ's upload, above `5bef827`, revision `2026-11-28-b`. The new tag is one
reward book archive run after the map's last, `1795851020` (map §1, "eight more a day"). Neither
`refs/heads/tz-57-k0-poly-second-look` nor `refs/tags/tz-57-k0-poly-inputs` existed. `main` carries revision
`2026-11-28-b`.

### 0.1 Staging (`logs/01-stage.log`)

§0.1's script, verbatim, `exit=0`:

```
/root/tz57-work/stage/research/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db
/root/tz57-work/stage/research/tz57-k0-poly-second-look.py 751 40826 8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942
```

### 0.2 Host gate (`logs/03-host-gate.log`, 2026-11-28 12:23:51 UTC)

| gate | read | threshold | result |
|---|---|---|---|
| H1 | `find` printed one path, `/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json` | exactly one | PASS |
| H2 | `df`: source `/dev/vda2`, size `31612203008`; `grep -c` `5` | `/dev/vda2`, `31612203008`, at least 1 | PASS |
| H3 | `3.12.3` | `3.12.` | PASS |
| H4 | `gh auth status` logins `1` | at least 1 | PASS |
| Memory | `MemAvailable` `236300 kB` = `241,971,200` bytes | at least `157,499,106` | PASS |
| Disk | `avail` `9,710,727,168` bytes | at least `8,700,000,000` | PASS |

Printed, with no threshold:
- One processor. `MemTotal` `978640 kB`, swap `3174396 kB` with `2643740 kB` free. Up since `2026-08-02 07:24:32`.
- The units (§2.10). `telemetry-watch.service` reads `disabled`, `exit=1`.
- `du -sb`: `/var/lib/btc-rewardbook` `620,106,045`, `/root/btc-forensics` `587,405,911`. The reward book's stream
  files total `141,986,943` bytes. The forensic store holds `2,931` files.
- The margin is `avail` + streams − `7,300,000,000` − `445,535,636` = `9,710,727,168 + 141,986,943 − 7,745,535,636` =
  `2,107,178,475` bytes.
- Worktrees: `/root/btc-5m-twap` at `8825bd8 [main]` and `/root/btc-recorder-svc` at `e3975b5 (detached HEAD)`.
- The listing beside the session's directory (§2.10).

## 1. Input

**Nothing was re-collected from an earlier run.**
- TZ-56a's three Polymarket inputs were downloaded anonymously from its Release `tz-56a-k0-inputs`. Each was asserted
  by its size and SHA-256 before use (`logs/35-fetch56.log`):

| asset of `tz-56a-k0-inputs` | bytes | SHA-256 | kept replies indexed |
|---|---|---|---|
| `tz56a-raw-frame-polymarket.jsonl.gz` | 91,082,077 | `ca123195f4a27821adbf445064ab1f1fd5b1dee99f1323608190a26468444602` | 1,881 |
| `tz56a-raw-draw-polymarket.jsonl.gz` | 57,035,038 | `b005ddd4c30682d6ef46a85392202c37c76bcf8ac5a00e4551c8fef9dd33a04c` | 8,956 |
| `tz56a-score.json` | 4,329 | `ae7e8ee6871060752b4540ed324db935c811ef2870a8a3a2f25a2de21656171e` | — |

  The three total `148,121,444` bytes, read in 8 s.
- The five days 2026-11-22 to 2026-11-26 were read from Polymarket for the first time by this run's `frame` (gamma,
  1,542 pages, 12:25:58 to 12:28:47 UTC) and `draw` (gamma and the Data API, 8,154 requests, 12:28:52 to 12:47:33
  UTC). Every reply was kept before use:

| kept-reply file | bytes | SHA-256 |
|---|---|---|
| `run/raw-frame-polymarket.jsonl.gz` | 73,922,482 | `7829909188d7bff00057a2011e4a7a019f5638fe49952266b8a25e5a7edb6b96` |
| `run/raw-draw-polymarket.jsonl.gz` | 60,464,131 | `8f7ab971dcf78cf0e316da2379fccad0b4cae1ee6a0a9e0c62212ae949ed89d0` |

- The frame `run/frame-polymarket.jsonl`: `46,026,397` bytes, 124,042 rows, `ad868517…3908e`.
- The draws `run/draws-polymarket.jsonl`: `5,316,078` bytes, 14,325 lines, `df3692df…5cd3e3`.
- The repository was read from `main` at `8825bd8`. `research/tz56-k0-favourite.py` was loaded at its frozen hash
  `7241a14a…b335db`.

## 2. Measurements

Every figure is quoted from a log line the instrument printed.

### 2.1 G-PROBE (`logs/34-probe.log`)

```
headers of every venue request: {"Accept": "application/json", "Accept-Encoding": "gzip", "User-Agent": "btc-5m-twap-tz57"}
gamma keyset GET https://gamma-api.polymarket.com/markets/keyset?limit=100&closed=true&end_date_min=2026-11-11T23%3A00%3A00Z&end_date_max=2026-11-13T01%3A00%3A00Z -> 200, 597441 bytes, sha256 ad4eed3b983bc21020520e73694b491044770fc61fd4c8e14d48e849be6df07a, keys ['markets', 'next_cursor']
data trades  GET https://data-api.polymarket.com/v2/trades?condition=0xbdc863ac40456c9cddb58e02610d985bfd08401b0d9a622ede786ed7a085e5bf&taker_only=true&limit=5 -> 200, 4124 bytes, sha256 da2eb14deb7d6afd8fb9f38f75c07b96aa1042baf03bc14da0fd1050e594a818, keys ['data', 'pagination']
retries {}
G-PROBE PASS: 2 of 2 endpoints served and parsed
```

### 2.2 G-REHEARSAL (`logs/35-fetch56.log`, `logs/35-rehearse.log`)

```
FETCH56 PASS: 3 of 3 assets of tz-56a-k0-inputs by size and SHA-256
G-REHEARSAL rows         140287, TZ-56a's 140287: equal
G-REHEARSAL keys         1972, TZ-56a's 1972: equal
G-REHEARSAL reasons      {'late': 458, 'outside': 6633, 'result': 485, 'version': 11894}, TZ-56a's {'late': 458, 'outside': 6633, 'result': 485, 'version': 11894}: equal
G-REHEARSAL draws        14707, TZ-56a's 14707: equal
G-REHEARSAL members      5000, TZ-56a's 5000: equal
G-REHEARSAL digest       da78edc99b5bfbbe6ca84491fccdde38f79b83f9174977528ee3805ea66d6596, TZ-56a's da78edc99b5bfbbe6ca84491fccdde38f79b83f9174977528ee3805ea66d6596: equal
G-REHEARSAL frame_sha256 158200993b78b61405f46ff8473c0f9c350c04e6a741ba1d784614dc01d25320, TZ-56a's 158200993b78b61405f46ff8473c0f9c350c04e6a741ba1d784614dc01d25320: equal
G-REHEARSAL draws_sha256 6723e6215af2eec7eb8b7db666249a92a48e6d25dacd16191fb38ba912a68fe8, TZ-56a's 6723e6215af2eec7eb8b7db666249a92a48e6d25dacd16191fb38ba912a68fe8: equal
G-REHEARSAL score        True, TZ-56a's True: equal
G-REHEARSAL start        True, TZ-56a's True: equal
TZ-56a's Polymarket capitals at its 5,000th member: EARN 5.544303, NO EARN -27.951808 (its score.json: 5.5443028754, -27.95180827)
G-REHEARSAL PASS: 10 of 10 figures equal to TZ-56a's published Polymarket reading
```

`rehearse` ran from 12:25:07 to 12:25:53 UTC, 46 s, with no request. `state.json` records the start at 60 digits:
EARN `5.54430287547598392510580928001624911563742273184289887072645`, NO EARN
`-27.9518082748635630268925456726463945856917942019906625396805`.

### 2.3 The frame — G-FRAME (`logs/36-frame.log`)

```
now 2026-11-28T12:25:58Z, at or after 2026-11-28T12:00:00Z
polymarket 2026-11-22T00:00:00Z: 448 pages, 44781 markets listed
polymarket 2026-11-23T00:00:00Z: 247 pages, 24659 markets listed
polymarket 2026-11-24T00:00:00Z: 300 pages, 29937 markets listed
polymarket 2026-11-25T00:00:00Z: 282 pages, 28133 markets listed
polymarket 2026-11-26T00:00:00Z: 265 pages, 26429 markets listed
polymarket frame: 124042 rows in 1452 groups; others {'outside': 2034, 'result': 669, 'version': 6749}; 1542 pages, 0 replayed, 1542 new, 168 s; retries {}
polymarket rows by day: {'2026-11-22T00:00:00Z': 40504, '2026-11-23T00:00:00Z': 16897, '2026-11-24T00:00:00Z': 23584, '2026-11-25T00:00:00Z': 20240, '2026-11-26T00:00:00Z': 22817}
G-FRAME PASS: every one of the five days holds rows
```

| day | pages | markets listed | rows |
|---|---|---|---|
| 2026-11-22 | 448 | 44,781 | 40,504 |
| 2026-11-23 | 247 | 24,659 | 16,897 |
| 2026-11-24 | 300 | 29,937 | 23,584 |
| 2026-11-25 | 282 | 28,133 | 20,240 |
| 2026-11-26 | 265 | 26,429 | 22,817 |
| **all** | **1,542** | — | **124,042 in 1,452 groups** |

Other rows by reason: `outside` 2,034, `result` 669, `version` 6,749. No `late`, `shape`, `close` or `event` row. The
largest day's 448 pages are far under `FRAME_PAGES_MAX` 3,000, and 1,452 groups are far under `GROUPS_MAX` 100,000. The
run made 1,542 requests, all new, with no retry, in 168 s.

### 2.4 The draws — G-SET (`logs/37-draw.log`)

```
polymarket: 300 draws, 104 members, 292 markets fetched in 42 s; 14423 draws projected, 2040 s
wrote /root/tz57-work/run/draws-polymarket.jsonl 5316078 bytes sha256 df3692dff0b2421b8d1a352f78f6fab3de52845f05283ffe24548c624c5cd3e3
polymarket draws: 14325 considered, 5000 members, 8066 markets fetched; {'None': 5000, 'no_trade': 9325}; 8154 requests, 0 replayed, 8154 new, 1122 s; retries {}
G-SET PASS: 5000 members
```

| considered | members | non-members `no_trade` | non-members `fee` | markets fetched | requests | retries | time |
|---|---|---|---|---|---|---|---|
| 14,325 | 5,000 | 9,325 | 0 | 8,066 | 8,154 | 0 | 1,122 s |

The fail-fast projected 2,040 s after the 300th draw, under its `10,800` s. 14,325 draws are under `DRAWS_MAX` 40,000.
`state.json` records the draws' label-free digest `a7483e1dd9833f1f2faeeb6d1b5c08dd7ad6a7f430aca7633c3bf88d0b3b27cb`.

### 2.5 DETERMINISM (`logs/38-redraw.log`)

```
frame-polymarket.jsonl ad868517b79a872f03f5e8d492bb3e980dc53f16a795aa2e31f90fd5d073908e and ad868517b79a872f03f5e8d492bb3e980dc53f16a795aa2e31f90fd5d073908e: equal
draws-polymarket.jsonl df3692dff0b2421b8d1a352f78f6fab3de52845f05283ffe24548c624c5cd3e3 and df3692dff0b2421b8d1a352f78f6fab3de52845f05283ffe24548c624c5cd3e3: equal
DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte
```

`redraw` made no request and ran from 12:47:40 to 12:48:19 UTC, 39 s.

### 2.6 The score (`logs/39-score-1.log`, `logs/39-score-2.log`)

§3.1's push reached `origin` by **12:24:14 UTC**: `push exit=0`, then `date -u`, then `ls-remote` printed `c4877a97…`
(`logs/31-branch.log`). `score`'s first run began at **12:48:23 UTC**.

```
label gate: frames and draws as recorded; HEAD c4877a97f5ae818723d55838773376b4b3d99ea7 on origin; this file 8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942, committed
the second look's 5000 new members of 14325 draws: mean money a share after the fee 0.010703242529 (before it 0.013509142333, the fee 0.002805899804)
TZ-56a's capitals at its 5,000th member: EARN 5.544303, NO EARN -27.951808
the sequence of 10000 members: mean money a share after the fee 0.013344078332; log capital EARN 4.043837, NO EARN -43.244642, threshold ln 400 = 5.991465: UNDECIDABLE
wrote /root/tz57-work/run/score.json 2968 bytes sha256 6deaaec7881e3bf9cd0d07b9d7ed9a0f824fe98b20cf0fb629075a1529c9a63d
K0, the second look on Polymarket: UNDECIDABLE
```

The second run (`logs/39-score-2.log`):

```
unchanged /root/tz57-work/run/score.json 2968 bytes sha256 6deaaec7881e3bf9cd0d07b9d7ed9a0f824fe98b20cf0fb629075a1529c9a63d
K0, the second look on Polymarket: UNDECIDABLE
```

#### 2.6.1 Barred — the new members alone; printed, deciding nothing

```
barred, the new members alone: log capital EARN -1.630138, NO EARN -14.758260, UNDECIDABLE; {"by_category": {"None": [98, "0.090622801228"], "crypto_btc_5m_15m_fees": [113, "0.016777697901"], "crypto_fees_v2": [1356, "0.022166935727"], "culture_fees": [216, "-0.011759361434"], "economics_fees": [37, "0.025532117280"], "finance_prices_fees": [690, "-0.008654999344"], "politics_fees": [44, "-0.031326034968"], "sports_fees_v3": [1271, "-0.002251731343"], "tech_fees": [54, "0.097965017106"], "weather_fees": [1102, "0.018034339771"]}, "by_day": {"2026-11-22T00:00:00Z": [909, "0.005303260871"], "2026-11-23T00:00:00Z": [1173, "0.027712491615"], "2026-11-24T00:00:00Z": [1039, "0.012330552033"], "2026-11-25T00:00:00Z": [1118, "-0.020620443101"], "2026-11-26T00:00:00Z": [761, "0.034731941756"]}, "mixed": [852, "-0.310117736792"], "single": [4148, "0.076599933557"], "slow": [4761, "0.004898493027"]}
```

Each cell is [new members, mean money a share after the fee]:

| cell | members | mean money after the fee |
|---|---|---|
| day 2026-11-22 | 909 | 0.005303260871 |
| day 2026-11-23 | 1,173 | 0.027712491615 |
| day 2026-11-24 | 1,039 | 0.012330552033 |
| day 2026-11-25 | 1,118 | −0.020620443101 |
| day 2026-11-26 | 761 | 0.034731941756 |
| slow — trades at least 300 s before the close | 4,761 | 0.004898493027 |
| mixed — bought both sides | 852 | −0.310117736792 |
| single — bought one side | 4,148 | 0.076599933557 |
| fee type `None` | 98 | 0.090622801228 |
| fee type `crypto_btc_5m_15m_fees` | 113 | 0.016777697901 |
| fee type `crypto_fees_v2` | 1,356 | 0.022166935727 |
| fee type `culture_fees` | 216 | −0.011759361434 |
| fee type `economics_fees` | 37 | 0.025532117280 |
| fee type `finance_prices_fees` | 690 | −0.008654999344 |
| fee type `politics_fees` | 44 | −0.031326034968 |
| fee type `sports_fees_v3` | 1,271 | −0.002251731343 |
| fee type `tech_fees` | 54 | 0.097965017106 |
| fee type `weather_fees` | 1,102 | 0.018034339771 |

**No cell is under 30 members.** The fee types are TZ-56a's `score_venue`'s, which prints only types of at least 30.
The fee types above sum to 4,981, so 19 new members are in types under 30, which are not printed.

### 2.7 The Release's assets (`logs/310-pack-1.log`, `logs/310-pack-2.log`)

| asset | bytes | SHA-256 |
|---|---|---|
| `tz57-frame-polymarket.jsonl.gz` | 16,453,204 | `12bee3c18b315866250e2c63585b90105007fc32c6bf7947aa63ef141084a221` |
| `tz57-draws-polymarket.jsonl.gz` | 1,046,605 | `84abc3ab686c67e5a51b53323833963c17e003f27e892fab12f5206c427122c9` |
| `tz57-raw-frame-polymarket.jsonl.gz` | 73,922,482 | `7829909188d7bff00057a2011e4a7a019f5638fe49952266b8a25e5a7edb6b96` |
| `tz57-raw-draw-polymarket.jsonl.gz` | 60,464,131 | `8f7ab971dcf78cf0e316da2379fccad0b4cae1ee6a0a9e0c62212ae949ed89d0` |
| `tz57-score.json` | 2,968 | `6deaaec7881e3bf9cd0d07b9d7ed9a0f824fe98b20cf0fb629075a1529c9a63d` |

```
PACK: 5 assets, 151889390 bytes, at commit c4877a97f5ae818723d55838773376b4b3d99ea7; set sha256 8ac65cd8c10869fd9c14c228dd1c0224ded41d7af0dcfd5134d5ddd6b6630e3a
```

The second run printed `unchanged` for both gzipped assets, `release-set.json` (`8ac65cd8…`) and `release-notes.md`
(`56dcdb67…`). TZ-56a's inputs are not re-published. The notes name its Release.

### 2.8 Memory, every mode (V15, recorded, not asserted)

Every mode printed `malloc tuned: True` and `opens, requests and processes refused: 0`.

| mode | log | peak bytes |
|---|---|---|
| `fingerprint` (I0) | `02-fingerprint.log` | 33,918,976 |
| `number` (I0) | `05-number.log` | 34,000,896 |
| `selftest` | `32-selftest.log` | 43,040,768 |
| `still` | `33-still.log` | 33,865,728 |
| `scratch` | `33-scratch.log` | 33,796,096 |
| `reclaim` (scratch) | `33-reclaim-scratch.log` | 33,820,672 |
| `probe` | `34-probe.log` | 35,045,376 |
| `fetch56` | `35-fetch56.log` | 36,487,168 |
| `rehearse` | `35-rehearse.log` | 48,549,888 |
| `frame` | `36-frame.log` | 42,692,608 |
| `draw` | `37-draw.log` | 37,867,520 |
| `redraw` | `38-redraw.log` | 48,164,864 |
| `score` 1 | `39-score-1.log` | 49,463,296 |
| `score` 2 | `39-score-2.log` | 49,479,680 |
| `pack` 1 | `310-pack-1.log` | 33,935,360 |
| `pack` 2 | `310-pack-2.log` | 33,931,264 |
| `verify` | `312-verify.log` | 35,176,448 |
| `still` (G-STILL) | `313-still.log` | 33,935,360 |
| `reclaim` (own tree) | `9-reclaim.log` | 33,927,168 |

The largest is `score`'s second run, `49,479,680`, under `PEAK_BOUND` `65,679,360`. At the network modes' starts,
`MemAvailable` read `288,673,792` (probe), `286,539,776` (fetch56), `265,621,504` (frame) and `202,108,928` (draw), each
above `MEM_FLOOR` `157,499,106`. Free space at those starts read `9,688,780,800`, `9,688,698,880`, `9,482,264,576` and
`9,359,192,064`, each above `DISK_GATE`.

### 2.9 The units, the closing reads and the directories beside this session

**G-STILL** (`logs/33-still.log` at 12:24:34, `logs/313-still.log` at 12:52:43):

| unit | MainPID | NRestarts | ActiveState |
|---|---|---|---|
| `btc-recorder.service` | 3525462 | 0 | active |
| `btc-rewardbook.service` | 3525511 | 0 | active |
| `btc-rewardbook-archive.timer` | — | — | active |
| `adv3-bot.service` | 3525469 | 0 | active |
| `liq-guard.service` | 3525503 | 0 | active |

```
G-STILL PASS: unchanged since 2026-11-28T12:24:34Z
```

Because nothing changed, `journalctl` and the package history were not read.

**§0.3's commands again** (`logs/313-host.log`, 12:52:43 UTC):
- `MemAvailable` `264964 kB`.
- `/dev/vda2` `avail` `9,199,153,152`.
- The reward book's stream files `171,044,166`. The forensic store holds `2,931` files.
- `gh` logins `1`. The worktrees: the primary checkout, `/root/btc-recorder-svc` and `/root/tz57-work/wt` at `c4877a9`.

**Refs again** (`logs/313-refs.log`): 276 lines — `HEAD`, 33 heads, 56 pull refs, 186 tags. Beyond §0.5's read:

```
c4877a97f5ae818723d55838773376b4b3d99ea7	refs/heads/tz-57-k0-poly-second-look
c4877a97f5ae818723d55838773376b4b3d99ea7	refs/pull/56/head
c52b7c8c6c3958c0a10ee421a0e3756345560425	refs/pull/56/merge
c4877a97f5ae818723d55838773376b4b3d99ea7	refs/tags/tz-57-k0-poly-inputs
```

`refs/pull/56/merge` is GitHub's test merge of the open pull request.

**The directories beside this session** (`logs/33-scratch.log`):
- Two are live, each with running processes: `a73535a8-…` and `eed3d0a8-…`.
- Seven are earlier: `2ad09470-…`, `2d86e605-…`, `393f6ee2-…`, `648858b7-…`, `b7fec5e8-…`, `bbdf9d6a-…` and
  `edfd5742-…`.

**B-RECLAIM-SCRATCH** was run by the Executor and was not refused (`logs/33-reclaim-scratch.log`):

```
RECLAIM PASS: 11 files considered, 0 named by a report, 0 kept by name, 0 copied, 0 already held, 0 left to the Release tz-57-k0-poly-inputs that holds them; forensic store 2931 -> 2931 files
```

Then `rm -rf` of the seven. Each `test -e` printed `exit=1`.

### 2.10 Reclaim (§9)

**1. The report's draft** was written to `CryptoReports/TZ-57-k0-poly-second-look-report.md` in the primary checkout,
uncommitted, before `reclaim`. It named by SHA-256 every file listed in the header.

**2. `I reclaim /root/tz57-work`** (`logs/9-reclaim.log`), quoted whole and unfiltered as the session printed it. Its
forensic copy holds the first 36 lines, because `reclaim` copied its own log while still writing it (§6 item 2).

```
[2026-11-28T12:55:29Z] reclaim: 4634 report tokens; forensic store holds 2931 files; the Release tz-57-k0-poly-inputs proved 8 assets
[2026-11-28T12:55:29Z] reclaim: /root/tz57-work/wt skipped: no file but its HEAD's, and HEAD c4877a97f5ae818723d55838773376b4b3d99ea7 is its upstream's
[2026-11-28T12:55:29Z] R copied abaaf3867d070b663a57d8e912c013da4e56bc4f450b6a35324b42c57c9e0d60 /root/btc-forensics/tz57-work--read-ledger.jsonl
[2026-11-28T12:55:29Z] R copied 56dcdb6769c5b0fb6425689dcaab17659481108acb60f751a97a519195948aff /root/btc-forensics/tz57-work--release-notes.md
[2026-11-28T12:55:29Z] R copied 8ac65cd8c10869fd9c14c228dd1c0224ded41d7af0dcfd5134d5ddd6b6630e3a /root/btc-forensics/tz57-work--release-set.json
[2026-11-28T12:55:29Z] R copied bda4ccd487940f956663027606a663d32a1e3fcb46601c1267b974840385cccb /root/btc-forensics/tz57-work--state.json
[2026-11-28T12:55:29Z] R copied 3d282a84ea9b93be5464148a097570e4f49e7ad8542f5be4e9ca601373f0dd37 /root/btc-forensics/tz57-work--verify.json
[2026-11-28T12:55:29Z] R copied 76fc7ee64a3fd15b36e149ccc20929ff2ab4830db8dd980ec9ba39e60e9e11de /root/btc-forensics/tz57-work--logs--00-worktree.log
[2026-11-28T12:55:29Z] R copied 5e03a7b2a3055f801934e5c350eed96856b4ff24a7a7732f62d913f0c4d1a119 /root/btc-forensics/tz57-work--logs--01-stage.log
[2026-11-28T12:55:29Z] R copied 5978a1dcff69a8c7d6318f0ff7c4824f714991aeb57929b2b199479852ee3305 /root/btc-forensics/tz57-work--logs--02-fingerprint.log
[2026-11-28T12:55:29Z] R copied 17bdeb8d586a7a7dc389d1e117eef404a824d349469a640d4d92b9971f5192ed /root/btc-forensics/tz57-work--logs--03-host-gate.log
[2026-11-28T12:55:29Z] R copied 7e62ee2a776355a9b1ef7584bbacce4a77194ca6c42cddc3be21271f29699cf0 /root/btc-forensics/tz57-work--logs--05-number.log
[2026-11-28T12:55:29Z] R copied 0a29680d05fa800a9bb50ba14b7522bf9ae7029726fc266875122ed3f357f512 /root/btc-forensics/tz57-work--logs--05-refs-summary.log
[2026-11-28T12:55:29Z] R copied 3a08da67984dd3bfc7ff304fca94c427b82be5bd135670c5516a8363fcbca0e2 /root/btc-forensics/tz57-work--logs--05-refs.log
[2026-11-28T12:55:29Z] R copied b18249a607f3f6cbae2e519065b44332a70016899fe58d75bf59b98ded5a96f1 /root/btc-forensics/tz57-work--logs--31-branch.log
[2026-11-28T12:55:29Z] R copied 931a0dec5a8081e06c853e553680766d5a8e884aa88d5aea1a4ae9b414d2853f /root/btc-forensics/tz57-work--logs--31-pr.log
[2026-11-28T12:55:29Z] R copied 66cfb01fa99b21fe989059710669ba6aa6ba50550105da53ec8f42d24484f17d /root/btc-forensics/tz57-work--logs--310-pack-1.log
[2026-11-28T12:55:29Z] R copied d2d3f739d10515ba7488e5b45c50adf1f43a9d30a3d60907d7feb6c3c047b693 /root/btc-forensics/tz57-work--logs--310-pack-2.log
[2026-11-28T12:55:29Z] R copied 615fec63d6c3286e9522360319ae4e2cfadcede7646408846095e6f25ac8a164 /root/btc-forensics/tz57-work--logs--311-upload.log
[2026-11-28T12:55:29Z] R copied 799506d0100377924495778f9d6b389f7914d72158749415ccb98a8867ca05f8 /root/btc-forensics/tz57-work--logs--312-verify.log
[2026-11-28T12:55:29Z] R copied 465de6b5e9163c1d617271178186d5de14011ed1e882bd5b590896f4f728165c /root/btc-forensics/tz57-work--logs--313-host.log
[2026-11-28T12:55:29Z] R copied c186375318e7a067513cabe20082397c154d710a515ebce3454e18ace185ba98 /root/btc-forensics/tz57-work--logs--313-refs.log
[2026-11-28T12:55:29Z] R copied 1784cc8ac086ca67265fa0657dfba3b86cdae078ae27b2a804a5906b6e9b797b /root/btc-forensics/tz57-work--logs--313-still.log
[2026-11-28T12:55:29Z] R copied da367f8eb07076d8debc7c3bb9517341cd446953037099418d04fe986727492e /root/btc-forensics/tz57-work--logs--32-selftest.log
[2026-11-28T12:55:29Z] R copied c706fae5afb26f9d1f596319dacd2c28eba573714bd6a95a1ba2e1f5ebccd4e6 /root/btc-forensics/tz57-work--logs--33-reclaim-scratch.log
[2026-11-28T12:55:29Z] R copied 594d2aa61f2916353d85da93a6bd89f0a37bf3a6d0ddebcd1edb0019faa20d7a /root/btc-forensics/tz57-work--logs--33-scratch.log
[2026-11-28T12:55:29Z] R copied 2d7069dbb6c00b82f28e628f56b3d014368e43d1e17fdce80b07ae481f8a4c96 /root/btc-forensics/tz57-work--logs--33-still.log
[2026-11-28T12:55:29Z] R copied a468fb9d3fc0a95de76bd7413bd015592b3562488fd2accfce0fdaac5e2e68b4 /root/btc-forensics/tz57-work--logs--34-probe.log
[2026-11-28T12:55:29Z] R copied 24094470b6e17dbf3ad234aca84188f50939939caba02616a4f28b45e0eb9943 /root/btc-forensics/tz57-work--logs--35-fetch56.log
[2026-11-28T12:55:29Z] R copied 5a8f99755b6478f67afba7bbf250777670373aa4282e44eb1315b57e54e80be7 /root/btc-forensics/tz57-work--logs--35-rehearse.log
[2026-11-28T12:55:29Z] R copied 8c5350cd4a4e0118d57c5a3f115fbccd53c9af6cd84df13a184e257afa401b2d /root/btc-forensics/tz57-work--logs--36-clock.log
[2026-11-28T12:55:29Z] R copied b1d4a0b85ae91b6ac62b0bb755c34ef275a8769c85e5cb3ef6c7fed6ac608603 /root/btc-forensics/tz57-work--logs--36-frame.log
[2026-11-28T12:55:29Z] R copied fc41f0396978113e56cf407c9fdd347fc379abb597f56526b7e3b33285543712 /root/btc-forensics/tz57-work--logs--37-draw.log
[2026-11-28T12:55:29Z] R copied 35cec6bbbeb5f70d6d8ad78abe7a87d1319f93a37fb1ee446aa42ced86362707 /root/btc-forensics/tz57-work--logs--38-redraw.log
[2026-11-28T12:55:29Z] R copied 8547caa9f7587a2bcb9b83b830843fc07ceed99bde8779a696532c6cad7caa80 /root/btc-forensics/tz57-work--logs--39-score-1.log
[2026-11-28T12:55:29Z] R copied 3dc9ea5ab69d57ae9150ef9f5a559b4eb06af9d241b61dcfa567e2950df634d6 /root/btc-forensics/tz57-work--logs--39-score-2.log
[2026-11-28T12:55:29Z] R copied c70375177b2ec177073d86e3c11ca3551b0324da187a07bcec5e6e4c95903be5 /root/btc-forensics/tz57-work--logs--9-reclaim.log
[2026-11-28T12:55:29Z] R copied 4838ac7b91d24fe12a892aa3391071ac0f0e7a6552d2f670aded20af275747b7 /root/btc-forensics/tz57-work--logs--90-fingerprint-table.md
[2026-11-28T12:55:29Z] R copied df3692dff0b2421b8d1a352f78f6fab3de52845f05283ffe24548c624c5cd3e3 /root/btc-forensics/tz57-work--redraw--draws-polymarket.jsonl
[2026-11-28T12:55:29Z] R copied ad868517b79a872f03f5e8d492bb3e980dc53f16a795aa2e31f90fd5d073908e /root/btc-forensics/tz57-work--redraw--frame-polymarket.jsonl
[2026-11-28T12:55:29Z] R copied 6723e6215af2eec7eb8b7db666249a92a48e6d25dacd16191fb38ba912a68fe8 /root/btc-forensics/tz57-work--rehearsal--draws-polymarket.jsonl
[2026-11-28T12:55:29Z] R copied 158200993b78b61405f46ff8473c0f9c350c04e6a741ba1d784614dc01d25320 /root/btc-forensics/tz57-work--rehearsal--frame-polymarket.jsonl
[2026-11-28T12:55:29Z] R release b005ddd4c30682d6ef46a85392202c37c76bcf8ac5a00e4551c8fef9dd33a04c /root/tz57-work/rehearsal/raw-draw-polymarket.jsonl.gz is tz-56a-k0-inputs/tz56a-raw-draw-polymarket.jsonl.gz of tz-57-k0-poly-inputs
[2026-11-28T12:55:29Z] R release ca123195f4a27821adbf445064ab1f1fd5b1dee99f1323608190a26468444602 /root/tz57-work/rehearsal/raw-frame-polymarket.jsonl.gz is tz-56a-k0-inputs/tz56a-raw-frame-polymarket.jsonl.gz of tz-57-k0-poly-inputs
[2026-11-28T12:55:29Z] R release ae7e8ee6871060752b4540ed324db935c811ef2870a8a3a2f25a2de21656171e /root/tz57-work/rehearsal/tz56a-score.json is tz-56a-k0-inputs/tz56a-score.json of tz-57-k0-poly-inputs
[2026-11-28T12:55:29Z] R release 84abc3ab686c67e5a51b53323833963c17e003f27e892fab12f5206c427122c9 /root/tz57-work/release/tz57-draws-polymarket.jsonl.gz is tz57-draws-polymarket.jsonl.gz of tz-57-k0-poly-inputs
[2026-11-28T12:55:30Z] R release 12bee3c18b315866250e2c63585b90105007fc32c6bf7947aa63ef141084a221 /root/tz57-work/release/tz57-frame-polymarket.jsonl.gz is tz57-frame-polymarket.jsonl.gz of tz-57-k0-poly-inputs
[2026-11-28T12:55:30Z] R release 8f7ab971dcf78cf0e316da2379fccad0b4cae1ee6a0a9e0c62212ae949ed89d0 /root/tz57-work/release/tz57-raw-draw-polymarket.jsonl.gz is tz57-raw-draw-polymarket.jsonl.gz of tz-57-k0-poly-inputs
[2026-11-28T12:55:30Z] R release 7829909188d7bff00057a2011e4a7a019f5638fe49952266b8a25e5a7edb6b96 /root/tz57-work/release/tz57-raw-frame-polymarket.jsonl.gz is tz57-raw-frame-polymarket.jsonl.gz of tz-57-k0-poly-inputs
[2026-11-28T12:55:30Z] R release 6deaaec7881e3bf9cd0d07b9d7ed9a0f824fe98b20cf0fb629075a1529c9a63d /root/tz57-work/release/tz57-score.json is tz57-score.json of tz-57-k0-poly-inputs
[2026-11-28T12:55:30Z] R copied df3692dff0b2421b8d1a352f78f6fab3de52845f05283ffe24548c624c5cd3e3 /root/btc-forensics/tz57-work--run--draws-polymarket.jsonl
[2026-11-28T12:55:30Z] R copied ad868517b79a872f03f5e8d492bb3e980dc53f16a795aa2e31f90fd5d073908e /root/btc-forensics/tz57-work--run--frame-polymarket.jsonl
[2026-11-28T12:55:30Z] R release 8f7ab971dcf78cf0e316da2379fccad0b4cae1ee6a0a9e0c62212ae949ed89d0 /root/tz57-work/run/raw-draw-polymarket.jsonl.gz is tz57-raw-draw-polymarket.jsonl.gz of tz-57-k0-poly-inputs
[2026-11-28T12:55:31Z] R release 7829909188d7bff00057a2011e4a7a019f5638fe49952266b8a25e5a7edb6b96 /root/tz57-work/run/raw-frame-polymarket.jsonl.gz is tz57-raw-frame-polymarket.jsonl.gz of tz-57-k0-poly-inputs
[2026-11-28T12:55:31Z] R release 6deaaec7881e3bf9cd0d07b9d7ed9a0f824fe98b20cf0fb629075a1529c9a63d /root/tz57-work/run/score.json is tz57-score.json of tz-57-k0-poly-inputs
[2026-11-28T12:55:31Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz57-work--stage--research--tz56-k0-favourite.py
[2026-11-28T12:55:31Z] R copied 8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942 /root/btc-forensics/tz57-work--stage--research--tz57-k0-poly-second-look.py
[2026-11-28T12:55:31Z] RECLAIM PASS: 59 files considered, 24 named by a report, 31 kept by name, 44 copied, 0 already held, 11 left to the Release tz-57-k0-poly-inputs that holds them; forensic store 2931 -> 2975 files
[2026-11-28T12:55:31Z] malloc tuned: True
[2026-11-28T12:55:31Z] peak memory of this run: 33927168 bytes
[2026-11-28T12:55:31Z] opens, requests and processes refused: 0
exit=0
```

- TZ-56a's three inputs under `rehearsal/` were left to `tz-56a-k0-inputs`. The `R release` line's closing words
  "of tz-57-k0-poly-inputs" are the code's fixed suffix (§6 item 3).
- The rebuilt `rehearsal/` frame and draws, which TZ-56a's report names by hash, were copied under this tree's name:
  `52,172,472` + `5,437,574` = `57,610,046` bytes.
- The worktree held no file but its `HEAD`'s, at its upstream's.

**3. B-RECLAIM-OWN**, run by the Executor and not refused. Its output went to the session's scratchpad, the one
exception of §0.0, and is quoted whole:

```
tz57-work exit=1
/root/btc-5m-twap       8825bd8 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

The worktree list holds the primary checkout and `/root/btc-recorder-svc` alone.

**4. The report** was finished from the session's own printed output of each log and the logs' forensic copies, and
committed to `main`.

## 3. Publication

**The branch and its pull request.**
- Branch `tz-57-k0-poly-second-look`, commit `c4877a97f5ae818723d55838773376b4b3d99ea7`: "TZ-57: K0's second look on
  Polymarket - research/tz57-k0-poly-second-look.py". It holds one file,
  `research/tz57-k0-poly-second-look.py`, `8e09e2fd…0d46942`, 751 lines, 40,826 bytes.
- Pushed at 12:24:14 UTC (`logs/31-branch.log`). The push went through on the URL's credential; no
  `credential.helper` was needed.
- Pull request #56 (`logs/31-pr.log`): https://github.com/seahomebatumi-ai/btc-5m-twap/pull/56. It is open and not
  merged.

**The Release** — B-UPLOAD, run by the Executor and not refused (`logs/311-upload.log`):

```
https://github.com/seahomebatumi-ai/btc-5m-twap/releases/tag/tz-57-k0-poly-inputs
exit=0
Sat Nov 28 12:48:56 PM UTC 2026
```

**`verify`** printed its first line at 12:51:07 UTC, 131 s after the upload's date (`logs/312-verify.log`):

```
V tz57-frame-polymarket.jsonl.gz               api True digest sha256:12bee3c18b315866250e2c63585b90105007fc32c6bf7947aa63ef141084a221 download True 16453204 bytes
V tz57-draws-polymarket.jsonl.gz               api True digest sha256:84abc3ab686c67e5a51b53323833963c17e003f27e892fab12f5206c427122c9 download True 1046605 bytes
V tz57-raw-frame-polymarket.jsonl.gz           api True digest sha256:7829909188d7bff00057a2011e4a7a019f5638fe49952266b8a25e5a7edb6b96 download True 73922482 bytes
V tz57-raw-draw-polymarket.jsonl.gz            api True digest sha256:8f7ab971dcf78cf0e316da2379fccad0b4cae1ee6a0a9e0c62212ae949ed89d0 download True 60464131 bytes
V tz57-score.json                              api True digest sha256:6deaaec7881e3bf9cd0d07b9d7ed9a0f824fe98b20cf0fb629075a1529c9a63d download True 2968 bytes
tag tz-57-k0-poly-inputs on origin: [['c4877a97f5ae818723d55838773376b4b3d99ea7', 'refs/tags/tz-57-k0-poly-inputs']]; the pack's commit c4877a97f5ae818723d55838773376b4b3d99ea7; the Release's target c4877a97f5ae818723d55838773376b4b3d99ea7; assets beyond the set []
wrote /root/tz57-work/verify.json 1709 bytes sha256 3d282a84ea9b93be5464148a097570e4f49e7ad8542f5be4e9ca601373f0dd37
G-UPLOAD PASS: 5 of 5 assets by name, size, state and digest; G-DOWNLOAD PASS: 5 of 5 downloads, 151889390 bytes; G-TAG PASS: tz-57-k0-poly-inputs at c4877a97f5ae818723d55838773376b4b3d99ea7
```

For each asset, the local SHA-256 (§2.7), the API's `sha256:` digest and the downloaded bytes' SHA-256 are equal.

**Separation self-check** (contract §4.2), run before the report's commit:

```
$ git rev-list origin/main | grep -c c4877a97f5ae818723d55838773376b4b3d99ea7
0
$ git diff --name-only origin/main origin/tz-57-k0-poly-second-look
research/tz57-k0-poly-second-look.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
```

The third command printed nothing.

## 4. Gate

**§4.6 — K0's second look on Polymarket, one reading, at the 10,000th member:**

| reading | where |
|---|---|
| **EARN** | the log of the EARN capital over the 10,000 members at or above `ln 400` = `5.991464547107981986870447152285081551353203245978056460308015820921932` |
| **NO EARN** | not EARN, and the log of the NO EARN capital over the 10,000 at or above `ln 400` |
| **UNDECIDABLE** | neither |

| figure | value |
|---|---|
| log EARN capital at TZ-56a's 5,000th member | **5.544303** |
| log NO EARN capital at TZ-56a's 5,000th member | **−27.951808** |
| log EARN capital at the 10,000th member | **4.043837** |
| log NO EARN capital at the 10,000th member | **−43.244642** |
| `ln 400` | 5.991465 |
| mean money a share after the fee, the 10,000 | **0.0133** (0.013344078332) |
| mean money a share after the fee, the new 5,000 | **0.0107** (0.010703242529) |
| **reading** | **UNDECIDABLE** |

At the 10,000th member, `4.043837` is under `5.991465`, so EARN is not met. `−43.244642` is under `5.991465`, so NO
EARN is not met. **K0's second look on Polymarket: UNDECIDABLE.** `α = 1/400` an answer for the sequence as a whole.

**§1's decision it takes:** UNDECIDABLE. No live step of the favourite opens on Polymarket. The sequence stays open,
and a further look continues it only by a TZ of its own, on days no one has read. Kalshi's K1 goes on whatever this
reads. The barred figures of §2.6.1 decide nothing.

The other gates:

| gate | read | result |
|---|---|---|
| §4.1 G-REHEARSAL | 10 of 10 equal | PASS |
| §4.2 G-PROBE | 2 of 2 | PASS |
| §4.3 G-FRAME | five days with rows: 40,504, 16,897, 23,584, 20,240, 22,817 | PASS |
| §4.4 G-SET | 5,000 members in 14,325 draws; fail-fast projection 2,040 s | PASS |
| §4.5 DETERMINISM | `redraw` 2 of 2; `score` and `pack` second runs `unchanged` | PASS |
| §4.7 G-UPLOAD, G-DOWNLOAD, G-TAG | 5 of 5, 5 of 5, lightweight at `c4877a9` | PASS |
| §4.8 G-STILL | unchanged | PASS |

## 5. Validation

Every row is an assert of the mode named, which exits non-zero when it fails, except V15, which is recorded, not
asserted.

| # | read | printed | count | asserted |
|---|---|---|---|---|
| V1 | `I0 fingerprint` | `FINGERPRINT PASS: revision 2026-11-28-b; anchors 6 of 6, 4 re-derived; rows 75: frozen 72 of 72 equal, tracked 2, reported 1` | 72 of 72 | yes |
| V2 | `I0 number` | `NUMBER PASS - 2 of 2` | 2 of 2 | yes |
| V3 | `I selftest` | `SELFTEST PASS: 67 of 67 checks`, then `SELFTEST PASS: 29 of 29 checks`; `opens, requests and processes refused: 0` | 67 of 67, 29 of 29 | yes |
| V4 | `I probe` | `G-PROBE PASS: 2 of 2 endpoints served and parsed` | 2 of 2 | yes |
| V5 | `I fetch56`, `I rehearse` | three `fetched` lines; `FETCH56 PASS: 3 of 3 assets of tz-56a-k0-inputs by size and SHA-256`; ten `G-REHEARSAL … equal`; `EARN 5.544303, NO EARN -27.951808`; `G-REHEARSAL PASS: 10 of 10 figures equal to TZ-56a's published Polymarket reading` | 3 of 3, 10 of 10 | yes |
| V6 | `I frame` | `now 2026-11-28T12:25:58Z, at or after 2026-11-28T12:00:00Z`; five day lines; rows by day, five above 0; `G-FRAME PASS: every one of the five days holds rows` | 5 of 5 days | yes |
| V7 | `I draw` | `300 draws, 104 members, 292 markets fetched in 42 s; 14423 draws projected, 2040 s`; `G-SET PASS: 5000 members` | 5,000 | yes |
| V8 | `I redraw` | two `… equal` lines; `DETERMINISM PASS: 2 of 2 files rebuilt from the kept replies, byte for byte` | 2 of 2 | yes |
| V9 | `I score` ×2 | `label gate: …`; the new members' line; `TZ-56a's capitals at its 5,000th member: EARN 5.544303, NO EARN -27.951808`; the sequence's line; the barred line; `K0, the second look on Polymarket: UNDECIDABLE`; second run `unchanged /root/tz57-work/run/score.json …` | 10,000 members | yes |
| V10 | `I pack` ×2 | five `asset` lines; `PACK: 5 assets, 151889390 bytes, …`; second run's four `unchanged` lines | 5 | yes |
| V11 | B-UPLOAD | `exit=0`, `Sat Nov 28 12:48:56 PM UTC 2026` | — | exit status |
| V12 | `I verify` | five `V` lines, each `api True`, `download True`; `G-UPLOAD PASS: 5 of 5 … G-DOWNLOAD PASS: 5 of 5 … G-TAG PASS: tz-57-k0-poly-inputs at c4877a97f5ae818723d55838773376b4b3d99ea7` | 5 of 5, 5 of 5 | yes |
| V13 | `I still` | `G-STILL PASS: unchanged since 2026-11-28T12:24:34Z` | 5 units | yes |
| V14 | `I reclaim`, B-RECLAIM-OWN | `RECLAIM PASS: 59 files considered, 24 named by a report, 31 kept by name, 44 copied, 0 already held, 11 left to the Release tz-57-k0-poly-inputs that holds them; forensic store 2931 -> 2975 files`; `tz57-work exit=1` | — | yes / exit status |
| V15 | every mode | `peak memory of this run: <n>` (§2.8); `malloc tuned: True`; `opens, requests and processes refused: 0` | every mode | peak recorded, not asserted; refusals counted by the hooks |

## 6. What could not be implemented as written

Nothing of the TZ's gates, modes, thresholds or blocks was changed, and nothing was retried. Each departure in form is
named below.

1. **§0.0's first command's output.** `logs/` did not exist until that `mkdir` ran, so `exit=0` and the date were
   written to `logs/00-worktree.log` in the same command, just after it.
2. **`reclaim`'s own log.** `reclaim` copies `logs/9-reclaim.log` into the forensic store while still writing it. The
   copy, `tz57-work--logs--9-reclaim.log`, `c7037517…`, holds its first 36 lines. §2.10 quotes the whole 65-line
   output as the session printed it, before B-RECLAIM-OWN removed the tree.
3. **`R release` wording for TZ-56a's three inputs.** The lines read "… is tz-56a-k0-inputs/<asset> of
   tz-57-k0-poly-inputs". The asset name is right. The closing tag is TZ-56a's `mode_reclaim`'s fixed format string,
   which prints this TZ's tag. The three files are TZ-56a's Release's, as the line's middle says and as `fetch56`
   asserted by SHA-256.
4. **Log files beyond the TZ's named ones, all under `/root/tz57-work/logs/`:**
   - `00-worktree.log` (§0.0), `01-stage.log` (§0.1), `05-refs-summary.log` (§0.5's counts by prefix and the lines
     that differ from map §1), `31-branch.log` and `31-pr.log` (§3.1), and `36-clock.log` (§3.6's wait).
   - `90-fingerprint-table.md`: the Executor's `awk` re-layout of `02-fingerprint.log`'s row lines into §0's table.
   - Each was copied to the forensic store by name.
5. **Listings of `run/`, `rehearsal/`, `redraw/` and `release/`.** One `ls -la` printed the four directories' file
   names, sizes and times, alongside `sha256sum` and `du`. It printed no file's content. §2 item 10 names
   `sha256sum`, `stat`, `wc` and `du` and not `ls`, so this is disclosed here. No file under those directories was
   printed in whole or in part.
6. **`verify`'s wait.** §3.12 asks for at least 120 s after B-UPLOAD's date, 12:48:56 UTC. A background loop waited
   until 125 s after that instant and then ran `I verify`, whose first line is at 12:51:07 UTC.
7. **The commit's identity and message.** §3.1's `git commit` used the message the TZ gives, verbatim, with no trailer
   added. Git set the committer identity automatically from the host (`root`).
8. **Fee types under 30.** TZ-56a's `score_venue` prints only fee types with at least 30 new members. The printed
   types hold 4,981 of the 5,000, so 19 are in types under 30, which are not printed.
9. **No block was refused** by the session's permission classifier: B-RECLAIM-SCRATCH, B-UPLOAD and B-RECLAIM-OWN were
   each run by the Executor, and nothing was handed to the Boss.
