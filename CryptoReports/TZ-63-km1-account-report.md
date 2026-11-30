# TZ-63 report — KM1's account on Kalshi: BLOCKED at G-FUND (F4)

**Reading: BLOCKED.** G-FUND read `5 of 6`: F4, K2's money reconciled on subaccount 0 by K2's own
reconciliation after the transfer, read FAIL. The Boss's deposit, credited 5000 cents, was moved to
subaccount 1 by one transfer; **subaccount 1 holds `50.000000` USD** on shard 0. B-ACCOUNT restored
K2 on `main`'s code and deleted the admin key (G-ADMIN-GONE `4 of 4`). **K2, on its restored earlier
code, then stopped itself `UNRECONCILED`** — at 10:44:32 UTC its unit read `failed`, `ExecMainStatus=3`,
its stop record present. TZ-64 is not written on this report.

Contract §9's form: the fingerprint, the blocker, its evidence. The account's and the hosts' state
as the run left them, the publication, and every departure follow, because TZ-63 §8 and §4.1 require
them of every ending.

---

## 0. Fingerprint

Read from `SYSTEM-MAP.md` §0 at 10:13 UTC on 2026-11-30, by `I0 fingerprint` (`logs/02-fingerprint.log`),
and again by `I fingerprint` from the committed instrument at 10:15 UTC (`logs/12-fingerprint.log`).

- Revision string: **`2026-11-30-b`**, as TZ-63's header requires.
- Anchors: `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3`
  `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`,
  `A5` `0f6c90451cbd`, `A6` `729f0bcdbee3` — **6 of 6 equal; A2, A4, A5 and A6 re-derived** from their files.

```
[2026-11-30T10:13:56Z] FINGERPRINT PASS: revision 2026-11-30-b; anchors 6 of 6, 4 re-derived; rows 81: frozen 78 of 78 equal, tracked 2, reported 1
[2026-11-30T10:13:56Z] PEAK 27680768 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

Every row of the map's §0 table, `wc -l`, bytes and `sha256sum` as computed by the instrument at
10:13:56 UTC (78 `frozen` rows each equal to the map, 2 `tracked`, the map itself `reported`):

| path | lines | bytes | state | SHA-256 |
|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1209 | 293048 | reported | `9620ad64bc551108328c294c598be4a065111639ccfe2cdaa6fa52e8ae8a259e` |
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
| `research/tz58-kalshi-host.py` | 2359 | 118906 | frozen equal | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` |
| `research/tz59-k2-unit.py` | 537 | 25600 | frozen equal | `e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4` |
| `research/tz62-km0-maker.py` | 895 | 50054 | frozen equal | `2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72` |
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
| `deploy/systemd/k2-bot.service` | 30 | 1082 | frozen equal | `d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222` |
| `engine/k2-bot.py` | 2777 | 143294 | frozen equal | `128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c` |
| `advisor/RULE-ADV-3.txt` | 33 | 3203 | frozen equal | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` |
| `advisor/adv3.py` | 895 | 51834 | frozen equal | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
| `advisor/adv3-bot.py` | 2548 | 157438 | frozen equal | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` |
| `advisor/selftest-adv3.py` | 256 | 19111 | frozen equal | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` |
| `.gitignore` | 5 | 252 | tracked | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` |

---

## 1. The blocker

**G-FUND, F4.** `fund` saw the Boss's deposit applied at 10:37:55 UTC (`DEPOSIT f9d3127e... applied
crypto 5000 cents, fee 0, created 2026-11-30T10:37:22Z`). At its read 13 it found subaccount 0 at
`78.146200` USD on shard 0 against K2's money — `B0` `51.000000`, out `72.407200`, back `49.480000` —
an excess of `50.073400`. It took the credited sum as 5000 cents and sent one transfer of 5000 cents
from subaccount 0 to 1 on shard 0, id `760ec671...`, answered `[200]` and listed once among the
account's transfers. F0, F1, F2, F3 and F5 read PASS: subaccount 1 then read `50.000000`. **F4 read
FAIL**: within `READS` reads after the transfer K2's money never reconciled on subaccount 0. The
after-read line is `{"after": {"k2 diff": "50.073400", "read": null, "subaccount 1": "50.000000"}}`,
and the gate ended `G-FUND FAIL: 5 of 6` with `exit 4`. B-ACCOUNT then printed `FAIL at G-FUND`,
ran `restore` and deleted the admin key, and ended `END exit=1` at 10:40:04 UTC. TZ-63 §4.1 says a
FAIL after K2 stopped is BLOCKED, with K2 restored on its earlier code and the admin key deleted.
Both were done. K2 on its earlier code then stopped itself `UNRECONCILED` (§2.4 below).

---

## 2. Evidence

### 2.1 The account sequence — `60-account.log`, whole (the Kalshi host, copied)

```
2026-11-30T10:31:44.064Z B-ACCOUNT BEGIN pid 26422
[2026-11-30T10:31:44Z] K2 k2-bot.py host, python 3.12.3
[2026-11-30T10:31:44Z] KH1 Ubuntu 24.04 PASS
[2026-11-30T10:31:44Z] KH2 Python 3.12 PASS
[2026-11-30T10:31:44Z] KH3 not the capture host PASS
[2026-11-30T10:31:44Z] KH4 not the live host in Sofia PASS
[2026-11-30T10:31:44Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-30T10:31:44Z] KH PASS: 5 of 5
[2026-11-30T10:31:44Z] END host; peak 46096384 bytes; refused 0; lookups 0, requests 0
2026-11-30T10:31:44.352Z B-ACCOUNT G-K2 read: MainPID=18679 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
k2-bot.py: OK
tz56-k0-favourite.py: OK
tz58-kalshi-host.py: OK
k2-bot.service: OK
[2026-11-30T10:31:44Z] K2 k2-bot.py status, python 3.12.3
[2026-11-30T10:31:44Z] STATUS started 2026-11-29T11:50:50Z; b0 51; keys 823; orders {'filled': 823, 'none': 14}; refused 0; skipped 0; scans 272; reading {'at': 1796022035.2653904, 'earn': '0.351718939031920050989907199461625246362088319737434122681494', 'n': 100, 'no_earn': '-0.404206465114041937371702977599114466218182670701424946615922', 'verdict': 'UNDECIDABLE'}; stop None
[2026-11-30T10:31:44Z] END status; peak 32808960 bytes; refused 0; lookups 0, requests 0
2026-11-30T10:31:44.531Z B-ACCOUNT G-K2 PASS
[2026-11-30T10:31:44Z] TZ-63 tz63-km1-account.py account , python 3.12.3
[2026-11-30T10:31:44Z] KH1 Ubuntu 24.04 PASS
[2026-11-30T10:31:44Z] KH2 Python 3.12 PASS
[2026-11-30T10:31:44Z] KH3 not the capture host PASS
[2026-11-30T10:31:44Z] KH4 not the live host in Sofia PASS
[2026-11-30T10:31:44Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-30T10:31:44Z] MemAvailable read 1: 566530048 bytes, floor 115104000
[2026-11-30T10:31:44Z] available on /: 16675233792 bytes, floor 2247483648
[2026-11-30T10:31:48Z] G-ACCOUNT {"admin": {"scopes": ["read", "write"], "status": 200, "subaccount": null}}
[2026-11-30T10:31:48Z] G-ACCOUNT {"tier": {"after": "advanced", "before": "basic", "grants": [{"exchange_instance": "event_contract", "level": "advanced", "source": "manual"}], "upgrade": [201, ""]}}
[2026-11-30T10:31:48Z] G-ACCOUNT {"subaccounts": {"after": [1], "before": [], "km1 balance": "0", "made": [201, 1]}}
[2026-11-30T10:31:48Z] G-ACCOUNT {"km1 key": {"how": "201 ", "id": "cad5ba43..."}}
[2026-11-30T10:31:48Z] G-ACCOUNT {"km1 listed": {"key_type": "ed25519", "name": "km1-stockholm", "scopes": ["read", "write::trade"], "subaccount": 1}}
[2026-11-30T10:31:48Z] G-ACCOUNT {"km1 reads": {"balance": [200, {}], "subaccount 0": [403, "{\"code\": \"subaccount_is_restricted_by_API_key\", \"message\": \"subaccount is restricted by API key\"}"], "subaccounts": [200, [1]]}}
[2026-11-30T10:31:48Z] G-ACCOUNT {"k2 listed": {"key_type": "ed25519", "name": "k1-stockholm", "scopes": ["read", "write::trade"], "subaccount": null}}
[2026-11-30T10:31:48Z] G-ACCOUNT {"netting": [200, {"netting_configs": [{"enabled": false, "exchange_index": 0, "subaccount_number": 0}, {"enabled": false, "exchange_index": 0, "subaccount_number": 1}]}]}
[2026-11-30T10:31:48Z] A1 the admin key listed, read and write, bound to no subaccount PASS
[2026-11-30T10:31:48Z] A2 the account's usage tier Advanced or above PASS
[2026-11-30T10:31:48Z] A3 subaccount 1 exists, and no other numbered subaccount PASS
[2026-11-30T10:31:48Z] A4 KM1's key registered, its Key ID written PASS
[2026-11-30T10:31:48Z] A5 KM1's key listed: subaccount 1, read and write::trade alone, Ed25519 PASS
[2026-11-30T10:31:48Z] A6 KM1's key reads its subaccount alone: its balance, no subaccount's balances but 1's, subaccount 0 refused PASS
[2026-11-30T10:31:48Z] A7 K2's key listed as TZ-58 made it, bound to no subaccount PASS
[2026-11-30T10:31:48Z] G-ACCOUNT PASS: 7 of 7
[2026-11-30T10:31:48Z] PEAK 46690304 bytes; refused by the hook 0; lookups 1, requests 13; exit 0
Removed "/etc/systemd/system/multi-user.target.wants/k2-bot.service".
2026-11-30T10:31:48.550Z B-ACCOUNT K2 stopped, disable --now exit=0; read in 5 s
2026-11-30T10:31:53.576Z B-ACCOUNT K2 read: MainPID=0 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=inactive SubState=dead UnitFileState=disabled 
2026-11-30T10:31:53.643Z B-ACCOUNT K2's passes of the scan before this run: 272
[2026-11-30T10:31:53Z] TZ-63 tz63-km1-account.py fund 1795996800, python 3.12.3
[2026-11-30T10:31:53Z] KH1 Ubuntu 24.04 PASS
[2026-11-30T10:31:53Z] KH2 Python 3.12 PASS
[2026-11-30T10:31:53Z] KH3 not the capture host PASS
[2026-11-30T10:31:53Z] KH4 not the live host in Sofia PASS
[2026-11-30T10:31:53Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-30T10:31:53Z] MemAvailable read 1: 618582016 bytes, floor 115104000
[2026-11-30T10:31:53Z] available on /: 16675225600 bytes, floor 2247483648
[2026-11-30T10:31:54Z] ASK the Boss: deposit now - USDC, on the network he used on 2026-11-29; read every 30 s for 10800 s
[2026-11-30T10:37:55Z] DEPOSIT f9d3127e... applied crypto 5000 cents, fee 0, created 2026-11-30T10:37:22Z, finalized 2026-11-30T10:37:22Z
[2026-11-30T10:37:57Z] FUND read 13: 1 applied since 2026-11-30T00:00:00Z, credited [5000] cents; subaccount 0 by shard {0: '78.146200', 1: '0.000000', 2: '0.000000', 3: '0.000000'}; K2's money B0 51.000000 out 72.407200 back 49.480000; the excess on shard 0 50.073400; the credited sum 5000 cents
[2026-11-30T10:37:57Z] TRANSFER 5000 cents from subaccount 0 to 1 on shard 0, id 760ec671...: answers [200]
[2026-11-30T10:38:57Z] G-FUND {"k2 unit": "inactive"}
[2026-11-30T10:38:57Z] G-FUND {"match": {"applied": 1, "credited": [5000], "excess": "50.073400", "read": 13}}
[2026-11-30T10:38:57Z] G-FUND {"transfer": {"answers": [200], "cents": 5000, "id": "760ec671..."}}
[2026-11-30T10:38:57Z] G-FUND {"after": {"k2 diff": "50.073400", "read": null, "subaccount 1": "50.000000"}}
[2026-11-30T10:38:57Z] G-FUND {"transfers listed": 1}
[2026-11-30T10:38:57Z] F0 K2's unit not active PASS
[2026-11-30T10:38:57Z] F1 a deposit applied since 2026-11-30T00:00:00Z, its credited sum the excess of subaccount 0 over K2's money PASS
[2026-11-30T10:38:57Z] F2 the transfer answered 200, or 409 for this id sent before PASS
[2026-11-30T10:38:57Z] F3 subaccount 1 holds the credited sum on shard 0 PASS
[2026-11-30T10:38:57Z] F4 K2's money reconciles on subaccount 0, by K2's own reconciliation FAIL
[2026-11-30T10:38:57Z] F5 the transfer listed once among the account's transfers PASS
[2026-11-30T10:38:57Z] G-FUND FAIL: 5 of 6
[2026-11-30T10:38:57Z] PEAK 46628864 bytes; refused by the hook 0; lookups 1, requests 140; exit 4
2026-11-30T10:38:57.325Z B-ACCOUNT FAIL at G-FUND
2026-11-30T10:38:57.812Z B-ACCOUNT restore: K2 stopped, disable --now exit=0
Failed to reset failed state of unit k2-bot.service: Unit k2-bot.service not loaded.
Created symlink /etc/systemd/system/multi-user.target.wants/k2-bot.service → /etc/systemd/system/k2-bot.service.
2026-11-30T10:38:58.355Z B-ACCOUNT restore: enable --now exit=0; read in 60 s
2026-11-30T10:39:58.380Z B-ACCOUNT restore read: MainPID=27247 Result=success NRestarts=0 ExecMainStatus=0 ActiveState=active SubState=running UnitFileState=enabled 
[2026-11-30T10:39:58Z] K2 k2-bot.py status, python 3.12.3
[2026-11-30T10:39:58Z] STATUS started 2026-11-29T11:50:50Z; b0 51; keys 823; orders {'filled': 823, 'none': 14}; refused 0; skipped 0; scans 272; reading {'at': 1796022035.2653904, 'earn': '0.351718939031920050989907199461625246362088319737434122681494', 'n': 100, 'no_earn': '-0.404206465114041937371702977599114466218182670701424946615922', 'verdict': 'UNDECIDABLE'}; stop None
[2026-11-30T10:39:58Z] END status; peak 32804864 bytes; refused 0; lookups 0, requests 0
[2026-11-30T10:39:58Z] TZ-63 tz63-km1-account.py admin-delete , python 3.12.3
[2026-11-30T10:39:58Z] KH1 Ubuntu 24.04 PASS
[2026-11-30T10:39:58Z] KH2 Python 3.12 PASS
[2026-11-30T10:39:58Z] KH3 not the capture host PASS
[2026-11-30T10:39:58Z] KH4 not the live host in Sofia PASS
[2026-11-30T10:39:58Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-30T10:39:58Z] MemAvailable read 1: 577683456 bytes, floor 115104000
[2026-11-30T10:39:58Z] available on /: 16666632192 bytes, floor 2247483648
[2026-11-30T10:40:04Z] G-ADMIN-GONE {"delete": [204, ""]}
[2026-11-30T10:40:04Z] G-ADMIN-GONE {"refused at read": 5}
[2026-11-30T10:40:04Z] G-ADMIN-GONE {"keys": [{"id": "cad5ba43...", "name": "km1-stockholm", "scopes": ["read", "write::trade"], "subaccount": 1}, {"id": "9238c066...", "name": "k1-stockholm", "scopes": ["read", "write::trade"], "subaccount": null}]}
[2026-11-30T10:40:04Z] D1 the admin key's deletion answered 204, or the key gone already PASS
[2026-11-30T10:40:04Z] D2 a request signed by the admin key refused, 401 PASS
[2026-11-30T10:40:04Z] D3 the account's keys as K2's key lists them: K2's and KM1's as made, none of the admin's id, name PASS
[2026-11-30T10:40:04Z] D4 the admin key's files removed from this host PASS
[2026-11-30T10:40:04Z] G-ADMIN-GONE PASS: 4 of 4
[2026-11-30T10:40:04Z] PEAK 46743552 bytes; refused by the hook 0; lookups 1, requests 7; exit 0
2026-11-30T10:40:04.227Z B-ACCOUNT the admin key deleted on this FAIL: admin-delete exit=0
2026-11-30T10:40:04.231Z B-ACCOUNT END exit=1
```

Relays to the Boss and his acts (`36-account-start.log`, `35-key-handover.log`):

- 10:20:11 UTC: B-KEY handed to the Boss. 10:31:28 UTC: his reply received, one UUID (`4458930a...`).
- 10:31:54 UTC: `ASK the Boss: deposit now` printed. It was relayed in Russian at once (the
  relay line was appended to `36-account-start.log` just after). His deposit was created at
  2026-11-30T10:37:22Z and applied by 10:37:55 UTC.
- `DEPOSIT on shard` was never printed. `ASK the Boss in Telegram` was never reached, so no «Стоп» was asked.

```
2026-11-30T10:31:43.172167480Z
Running as unit: tz63-account.service; invocation ID: f5b62647b8df427dbad96e8fd4fcd238
exit=0
2026-11-30T10:32:19.227830895Z
relayed to the Boss: ASK the Boss: deposit now
```

```
2026-11-30T10:20:11.145941230Z
2026-11-30T10:31:27.206598149Z
reply received: one UUID, 4458930a...
```

### 2.2 The keys — `55-keygen.log` and `56-keyid.log`, whole

```
2026-11-30T10:20:06.041631568Z
[2026-11-30T10:20:06Z] TZ-63 tz63-km1-account.py keygen , python 3.12.3
[2026-11-30T10:20:06Z] KH1 Ubuntu 24.04 PASS
[2026-11-30T10:20:06Z] KH2 Python 3.12 PASS
[2026-11-30T10:20:06Z] KH3 not the capture host PASS
[2026-11-30T10:20:06Z] KH4 not the live host in Sofia PASS
[2026-11-30T10:20:06Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-30T10:20:06Z] MemAvailable read 1: 564072448 bytes, floor 115104000
[2026-11-30T10:20:06Z] available on /: 16675274752 bytes, floor 2247483648
[2026-11-30T10:20:06Z] admin a its directory 0700 and both files 0600, this user's PASS
[2026-11-30T10:20:06Z] admin b its private file read back to the same public half PASS
[2026-11-30T10:20:06Z] admin c its signature verified, one bit changed refused PASS
[2026-11-30T10:20:06Z] km1 a its directory 0700 and both files 0600, this user's PASS
[2026-11-30T10:20:06Z] km1 b its private file read back to the same public half PASS
[2026-11-30T10:20:06Z] km1 c its signature verified, one bit changed refused PASS
[2026-11-30T10:20:06Z] G-KEYGEN PASS: 6 of 6
[2026-11-30T10:20:06Z] PUBLIC KEY of km1-admin, to register in the Boss's Kalshi account - its private half stays in /etc/kalshi-bot/admin/ed25519.key:
[2026-11-30T10:20:06Z]   -----BEGIN PUBLIC KEY-----
[2026-11-30T10:20:06Z]   MCowBQYDK2VwAyEA7+oJkn5th+3H2hh6CrzBCEb7bKCV1+HvacmoSW3XKek=
[2026-11-30T10:20:06Z]   -----END PUBLIC KEY-----
[2026-11-30T10:20:06Z] the public keys' SHA-256, of their DER: km1-admin f917d6bf3cf413ab0c04d34e99b21f0e818e47a6495796d2aed1f70a16d41795, km1-stockholm 2eb5cd9e2f520a665379762c6759fecec6b9a47e0a9babc2795013f2f9ece341
[2026-11-30T10:20:06Z] PEAK 46592000 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
2026-11-30T10:31:28.561815433Z
[2026-11-30T10:31:28Z] TZ-63 tz63-km1-account.py keyid 4458930a..., python 3.12.3
[2026-11-30T10:31:28Z] KH1 Ubuntu 24.04 PASS
[2026-11-30T10:31:28Z] KH2 Python 3.12 PASS
[2026-11-30T10:31:28Z] KH3 not the capture host PASS
[2026-11-30T10:31:28Z] KH4 not the live host in Sofia PASS
[2026-11-30T10:31:28Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-30T10:31:28Z] MemAvailable read 1: 563634176 bytes, floor 115104000
[2026-11-30T10:31:28Z] available on /: 16675241984 bytes, floor 2247483648
[2026-11-30T10:31:29Z] G-KEYID {"status": 200}
[2026-11-30T10:31:29Z] G-KEYID {"said": ""}
[2026-11-30T10:31:29Z] G-KEYID {"scopes": ["read", "write"]}
[2026-11-30T10:31:29Z] G-KEYID {"subaccount": null}
[2026-11-30T10:31:29Z] G-KEYID {"keys named km1-admin": 1}
[2026-11-30T10:31:29Z] G-KEYID {"written": "/etc/kalshi-bot/admin/key-id 0o600"}
[2026-11-30T10:31:29Z] I1 the Key ID signs as the admin key: read and write, bound to no subaccount PASS
[2026-11-30T10:31:29Z] I2 no other key named km1-admin PASS
[2026-11-30T10:31:29Z] G-KEYID PASS: 2 of 2
[2026-11-30T10:31:29Z] PEAK 46678016 bytes; refused by the hook 0; lookups 1, requests 1; exit 0
exit=0
```

### 2.3 The Kalshi host before anything was made — `40-host.log`, `41-logins.log` whole, `08-methods.log`

```
2026-11-30T10:14:43.325821046Z
[2026-11-30T10:14:43Z] K2 k2-bot.py host, python 3.12.3
[2026-11-30T10:14:43Z] KH1 Ubuntu 24.04 PASS
[2026-11-30T10:14:43Z] KH2 Python 3.12 PASS
[2026-11-30T10:14:43Z] KH3 not the capture host PASS
[2026-11-30T10:14:43Z] KH4 not the live host in Sofia PASS
[2026-11-30T10:14:43Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-30T10:14:43Z] KH PASS: 5 of 5
[2026-11-30T10:14:43Z] END host; peak 46075904 bytes; refused 0; lookups 0, requests 0
exit=0
```

```
2026-11-30T10:14:44.193034098Z
[2026-11-30T10:14:44Z] K2 k2-bot.py logins, python 3.12.3
[2026-11-30T10:14:44Z] LOGINS booted 2026-11-28T13:23:40Z; the journal's first entry 2026-11-28T13:23:46Z; 22543 lines
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T15:07:03Z password for root from the Boss's own login's address
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:41:01Z password for root from the capture host
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:41:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:41:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:41:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:41:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:41:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:41:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:42:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:42:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:42:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:42:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:43:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:43:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:43:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:43:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-28T23:43:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T00:02:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T00:02:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T00:02:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T00:02:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T00:03:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T00:03:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T00:03:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T00:03:11Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T00:03:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T10:10:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T10:10:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T10:10:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T10:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T10:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T10:10:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T10:10:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T10:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T10:11:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T10:11:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T10:11:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:10:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:10:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:10:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:10:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:11:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:11:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:11:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:42:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:42:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:42:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:42:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:42:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:42:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:42:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:42:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:42:41Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:43:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:46:46Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:47:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:48:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:48:37Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:49:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:49:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:49:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:49:51Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:50:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:50:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:50:50Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:50:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:51:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:51:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:51:58Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:53:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:54:01Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:55:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:56:04Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:57:05Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:58:06Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T11:59:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:00:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:01:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:02:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:03:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:03:39Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:04:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:05:15Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:06:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:07:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:08:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:08:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:08:35Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:08:36Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:08:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:08:43Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-29T12:09:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-30T10:14:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-30T10:14:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-30T10:14:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-30T10:14:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-30T10:14:30Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-30T10:14:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-30T10:14:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] ACCEPTED 2026-11-30T10:14:44Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-30T10:14:44Z] BOSS LOGIN at 2026-11-28T15:07:03Z: one, from an address not the capture host's
[2026-11-30T10:14:44Z] SESSION root on pts/0 at 2026-11-29T11:49:15Z: the capture host
[2026-11-30T10:14:44Z] SESSION root on pts/0 at 2026-11-28T15:07:04Z: the Boss's own login
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:13Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:12Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:08Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:07Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:06Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:05Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:04Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:03Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:02Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:01Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:22:00Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:53Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:52Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:51Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:50Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:49Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:47Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:42Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:41Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:40Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:39Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:38Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:37Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:36Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:35Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:34Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:32Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:30Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:29Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:27Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:26Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:25Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:24Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:23Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:22Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:21Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:20Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:19Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:18Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:17Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:16Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:15Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:14Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:21:13Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:51Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:49Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:48Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:17Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:16Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:15Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:14Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:13Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:12Z: before this boot
[2026-11-30T10:14:44Z] SESSION linuxuser on pts/0 at 2026-11-16T19:20:10Z: before this boot
[2026-11-30T10:14:44Z] ACCOUNT linuxuser can log in; authorized keys none
[2026-11-30T10:14:44Z] ACCOUNT root can log in; authorized keys ['SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II']
[2026-11-30T10:14:44Z] L1 the journal holds this boot from its first minute PASS
[2026-11-30T10:14:44Z] L2 every acceptance root's from the capture host, by the Executor's key or B-ACCESS's password, or the Boss's own at 15:07:03 PASS
[2026-11-30T10:14:44Z] L3 wtmp read, every network session of this boot from the capture host or the Boss's own login PASS
[2026-11-30T10:14:44Z] L4 root's one authorized key the Executor's PASS
[2026-11-30T10:14:44Z] L5 no other account holds a key PASS
[2026-11-30T10:14:44Z] G-LOGINS PASS: 5 of 5; acceptances 108, foreign 0; sessions 161
[2026-11-30T10:14:44Z] END logins; peak 46075904 bytes; refused 0; lookups 0, requests 0
exit=0
```

```
2026-11-30T10:14:50.220251046Z
[2026-11-30T10:14:50Z] TZ-63 tz63-km1-account.py methods after, python 3.12.3
[2026-11-30T10:14:50Z] METHODS after: the methods the Kalshi host's sshd offers root, from outside: ['publickey']; ssh exit 255
[2026-11-30T10:14:50Z] G-SSH publickey alone, from outside: PASS
[2026-11-30T10:14:50Z] PEAK 26370048 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

### 2.4 K2 after the restore — `70-status.log`, `71-unit.log`, `72-host-after.log`

At 10:41:02 UTC K2 read `active`, `MainPID=27247`, `stop None`. At 10:44:32 UTC it read `stop
UNRECONCILED`; at 10:44:44 UTC it read `ActiveState=failed`, `ExecMainStatus=3`, `NRestarts=0`,
`UnitFileState=enabled`. The installed code is `main`'s `128f337c…`: B-ACCOUNT's step 5 never ran,
so nothing was installed, and `restore` had no new code to take back. Its scans: 272 before the run
and 273 at the closing reads. The second read of `70-status` and `71-unit` was taken to record this stop.

```
2026-11-30T10:41:01.909422519Z
[2026-11-30T10:41:02Z] K2 k2-bot.py status, python 3.12.3
[2026-11-30T10:41:02Z] STATUS started 2026-11-29T11:50:50Z; b0 51; keys 823; orders {'filled': 823, 'none': 14}; refused 0; skipped 0; scans 273; reading {'at': 1796022035.2653904, 'earn': '0.351718939031920050989907199461625246362088319737434122681494', 'n': 100, 'no_earn': '-0.404206465114041937371702977599114466218182670701424946615922', 'verdict': 'UNDECIDABLE'}; stop None
[2026-11-30T10:41:02Z] END status; peak 34467840 bytes; refused 0; lookups 0, requests 0
exit=0
2026-11-30T10:44:32.672296499Z
[2026-11-30T10:44:32Z] K2 k2-bot.py status, python 3.12.3
[2026-11-30T10:44:32Z] STATUS started 2026-11-29T11:50:50Z; b0 51; keys 823; orders {'filled': 823, 'none': 14}; refused 0; skipped 0; scans 273; reading {'at': 1796022035.2653904, 'earn': '0.351718939031920050989907199461625246362088319737434122681494', 'n': 100, 'no_earn': '-0.404206465114041937371702977599114466218182670701424946615922', 'verdict': 'UNDECIDABLE'}; stop UNRECONCILED
[2026-11-30T10:44:32Z] END status; peak 34467840 bytes; refused 0; lookups 0, requests 0
exit=0
```

```
2026-11-30T10:41:02.785644533Z
[2026-11-30T10:41:02Z] K2 k2-bot.py unit closing, python 3.12.3
[2026-11-30T10:41:02Z] UNIT closing MainPID=27247 Result=success NRestarts=0 ExecMainStatus=0 MemoryPeak=58576896 LoadState=loaded ActiveState=active SubState=running UnitFileState=enabled ActiveEnterTimestamp=Mon 2026-11-30 10:38:58 UTC
[2026-11-30T10:41:02Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: True
[2026-11-30T10:41:02Z] END unit; peak 31846400 bytes; refused 0; lookups 0, requests 0
exit=0
2026-11-30T10:44:44.028246264Z
[2026-11-30T10:44:44Z] K2 k2-bot.py unit closing, python 3.12.3
[2026-11-30T10:44:44Z] UNIT closing MainPID=0 Result=exit-code NRestarts=0 ExecMainStatus=3 MemoryPeak=58576896 LoadState=loaded ActiveState=failed SubState=failed UnitFileState=enabled ActiveEnterTimestamp=Mon 2026-11-30 10:38:58 UTC
[2026-11-30T10:44:44Z] UNIT FILE /etc/systemd/system/k2-bot.service byte for byte the service's copy: True
[2026-11-30T10:44:44Z] END unit; peak 31842304 bytes; refused 0; lookups 0, requests 0
exit=0
```

```
2026-11-30T10:41:03.653640066Z
[2026-11-30T10:41:03Z] K2 k2-bot.py host, python 3.12.3
[2026-11-30T10:41:03Z] KH1 Ubuntu 24.04 PASS
[2026-11-30T10:41:03Z] KH2 Python 3.12 PASS
[2026-11-30T10:41:03Z] KH3 not the capture host PASS
[2026-11-30T10:41:03Z] KH4 not the live host in Sofia PASS
[2026-11-30T10:41:03Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-30T10:41:03Z] KH PASS: 5 of 5
[2026-11-30T10:41:03Z] END host; peak 45957120 bytes; refused 0; lookups 0, requests 0
exit=0
```

### 2.5 The capture host and the gates before B-KEY

`00-ready.log` — every readiness read. The first line was typed into the log from the session's
own first read, which the Executor ran before `mkdir` (§6 item 1):

```
first read (session, before mkdir): ready=1: second 36774 ... at 1796033574 2026-11-30T10:12:54Z
ready=1: second 36825 of the day, outside 10800 to 27000 and on a Thursday 27000 to 37800 (Thursday False); 8928362496 bytes free on /var/lib, 7795535636 needed; MemAvailable 195121152, 115104000 needed; at 1796033625 2026-11-30T10:13:45Z
```

`01-stage.log` — §0.1's seven `created` lines at their SHA-256:

```
/root/tz63-work/stage/b-account.sh 176 8466 33dc49d2ac9d905b40c43a00a2d36d5526c88c1c1664c2283e53e4ab8d512963 created
/root/tz63-work/stage/engine/k2-bot-main.py 2777 143294 128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c created
/root/tz63-work/stage/engine/k2-bot.py 2986 157215 176caa1429a951ddb84562ff1e0b9a156ca7e126ba60f640c6f1b25cd38f10e1 created
/root/tz63-work/stage/engine/tz56-k0-favourite.py 2269 116543 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db created
/root/tz63-work/stage/engine/tz58-kalshi-host.py 2359 118906 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 created
/root/tz63-work/stage/engine/tz63-km1-account.py 1798 96792 8a5e6375d73f07bd37c7a509dc299938043f823c2ea0ca110728aa6ccb5a20e1 created
/root/tz63-work/stage/research/tz63-km1-account.py 1798 96792 8a5e6375d73f07bd37c7a509dc299938043f823c2ea0ca110728aa6ccb5a20e1 created
```

`03-host-gate.log` — §0.3. H1: one manifest path. H2: `/dev/vda2`, `31612203008`, and `grep -c`
printing `5`. H3: `3.12.3`. H4: four paths. H5: `exit=0` and `1`. Memory: `MemAvailable` 236,828 kB =
242,511,872 bytes ≥ 115,104,000. Disk: `avail` 8,927,145,984 ≥ 7,795,535,636. **8 of 8 PASS.** The
margin is `avail` + the reward book's stream files − 7,300,000,000 − 445,535,636 = 8,927,145,984 +
211,327,472 − 7,745,535,636 = **1,392,937,820** bytes. `/root/tz62-work exit=1`.

```
Mon Nov 30 10:14:05 AM UTC 2026
1796033645
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     236828 kB
SwapTotal:       3174396 kB
SwapFree:        2442836 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8927145984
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
715722448	/var/lib/btc-rewardbook
826381376	/root/btc-forensics
211327472
3146
/root/.ssh/kalshi-host exit=0
1
/root/tz62-work exit=1
/root/btc-5m-twap       5763aab [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/tmp/claude-0/-root-btc-5m-twap/265d354f-6e53-5ae1-882b-f62fe3cadc22/scratchpad
total 40
drwx------  8 root root  4096 Nov 30 10:12 .
drwx------ 50 root root 12288 Nov 30 10:12 ..
drwx------  3 root root  4096 Nov 29 09:57 1d468f06-ba97-5f4c-a235-c6798a408ef6
drwx------  5 root root  4096 Nov 30 10:12 265d354f-6e53-5ae1-882b-f62fe3cadc22
drwx------  3 root root  4096 Nov 29 18:40 6d6d6fb9-ea20-4e97-baf2-f01588bf2809
drwx------  3 root root  4096 Nov 30 10:12 808b1b6a-9866-4b43-b51c-16c2606c485e
drwx------  3 root root  4096 Nov 29 09:57 d5790b82-94a6-43ed-83f0-8f02c1555750
drwx------  5 root root  4096 Nov 29 18:40 e91e3dce-77f4-5926-9c2f-9b10a75796dc
```

`05-number.log`, `05-refs.log` (tail), and again at §3.1:

```
2026-11-30T10:13:56.594459203Z
[2026-11-30T10:13:56Z] TZ-63 tz63-km1-account.py number , python 3.12.3
[2026-11-30T10:13:56Z] origin/main 5763aabada95069fd5b38e3597da6d7d774ce6d6: 147 paths under CryptoTZ/ and CryptoReports/; of the number TZ-63-: ['CryptoTZ/TZ-63-km1-account.md'] and []
[2026-11-30T10:13:56Z] NUMBER PASS - 2 of 2
[2026-11-30T10:13:56Z] PEAK 26763264 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
2026-11-30T10:14:56.956956192Z
[2026-11-30T10:14:57Z] TZ-63 tz63-km1-account.py number , python 3.12.3
[2026-11-30T10:14:57Z] origin/main 5763aabada95069fd5b38e3597da6d7d774ce6d6: 147 paths under CryptoTZ/ and CryptoReports/; of the number TZ-63-: ['CryptoTZ/TZ-63-km1-account.md'] and []
[2026-11-30T10:14:57Z] NUMBER PASS - 2 of 2
[2026-11-30T10:14:57Z] PEAK 26767360 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
2026-11-30T10:14:57.049363844Z
[2026-11-30T10:14:57Z] TZ-63 tz63-km1-account.py refs , python 3.12.3
[2026-11-30T10:14:57Z] REF 5763aabada95069fd5b38e3597da6d7d774ce6d6	HEAD
[2026-11-30T10:14:57Z] REF 5763aabada95069fd5b38e3597da6d7d774ce6d6	refs/heads/main
[2026-11-30T10:14:57Z] REFS HEAD                                     1
[2026-11-30T10:14:57Z] REFS refs/heads/main                          1
[2026-11-30T10:14:57Z] REFS refs/heads/tz-*                          35
[2026-11-30T10:14:57Z] REFS refs/pull/*/head                         58
[2026-11-30T10:14:57Z] REFS refs/tags/pairbook-streams-*             59
[2026-11-30T10:14:57Z] REFS refs/tags/rewardbook-streams-*           134
[2026-11-30T10:14:57Z] REFS refs/tags/tz-01a-dataset                 1
[2026-11-30T10:14:57Z] REFS refs/tags/tz-01a-dataset^{}              1
[2026-11-30T10:14:57Z] REFS refs/tags/tz-27-pairbook-streams         1
[2026-11-30T10:14:57Z] REFS refs/tags/tz-27-pairbook-streams^{}      1
[2026-11-30T10:14:57Z] REFS refs/tags/tz-44-l0-inputs                1
[2026-11-30T10:14:57Z] REFS refs/tags/tz-45-l0-rule-w-inputs         1
[2026-11-30T10:14:57Z] REFS refs/tags/tz-56a-k0-inputs               1
[2026-11-30T10:14:57Z] REFS refs/tags/tz-57-k0-poly-inputs           1
[2026-11-30T10:14:57Z] REFS refs/tags/tz-62-km0-inputs               1
[2026-11-30T10:14:57Z] REFS 297 lines; refs/heads/tz-63-km1-account absent
[2026-11-30T10:14:57Z] PEAK 26894336 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

`06-access.log` and `07-copy.log` — §0.6:

```
2026-11-30T10:14:17.161628522Z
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
admin key exit=1
km1 key exit=1
K2 stop record exit=1
active
K2 unit exit=0
128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c  /root/k2-bot-svc/k2-bot.py
```

```
2026-11-30T10:14:28.190073714Z
exit=0
scp exit=0
scp exit=0
8a5e6375d73f07bd37c7a509dc299938043f823c2ea0ca110728aa6ccb5a20e1  engine/tz63-km1-account.py
176caa1429a951ddb84562ff1e0b9a156ca7e126ba60f640c6f1b25cd38f10e1  engine/k2-bot.py
128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c  engine/k2-bot-main.py
7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db  engine/tz56-k0-favourite.py
8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07  engine/tz58-kalshi-host.py
33dc49d2ac9d905b40c43a00a2d36d5526c88c1c1664c2283e53e4ab8d512963  b-account.sh
  1798  96792 engine/tz63-km1-account.py
  2986 157215 engine/k2-bot.py
   176   8466 b-account.sh
  4960 262473 total
```

Self-tests: `20-selftest.log`, `21-unit-selftest.log` (capture host); `50-selftest.log`, `51-unit-selftest.log` (Kalshi host), each tail:

```
[2026-11-30T10:15:22Z] SELFTEST PASS: 51 checks, 51 passed; refused by the hook: 0
[2026-11-30T10:15:22Z] PEAK 45883392 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
[2026-11-30T10:19:29Z] SELFTEST PASS: 100 checks; peak 45535232 bytes; refused 0; lookups 0, requests 0
[2026-11-30T10:19:29Z] END selftest; peak 45535232 bytes; refused 0; lookups 0, requests 0
exit=0
```

```
[2026-11-30T10:16:00Z] SELFTEST PASS: 51 checks, 51 passed; refused by the hook: 0
[2026-11-30T10:16:00Z] PEAK 46751744 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
[2026-11-30T10:19:34Z] SELFTEST PASS: 100 checks; peak 46211072 bytes; refused 0; lookups 0, requests 0
[2026-11-30T10:19:34Z] END selftest; peak 46211072 bytes; refused 0; lookups 0, requests 0
exit=0
```

`30-scratch.log`, `32-reclaim-scratch.log`, `33-reclaim-earlier.log` — §3.3:

```
2026-11-30T10:19:42.515985646Z
[2026-11-30T10:19:42Z] TZ-63 tz63-km1-account.py scratch /tmp/claude-0/-root-btc-5m-twap/265d354f..., python 3.12.3
[2026-11-30T10:19:42Z] running 3861052 started 2026-11-29T09:36:57Z claude
[2026-11-30T10:19:42Z] running 3861062 started 2026-11-29T09:36:59Z claude
[2026-11-30T10:19:42Z] running 3863059 started 2026-11-29T09:57:48Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-30T10:19:42Z] running 3863121 started 2026-11-29T09:58:03Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-30T10:19:42Z] running 4007905 started 2026-11-30T10:12:25Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-11-30T10:19:42Z] 1d468f06-ba97-5f4c-a235-c6798a408ef6 born 2026-11-29T09:57:49Z: live, process [3863059]
[2026-11-30T10:19:42Z] 6d6d6fb9-ea20-4e97-baf2-f01588bf2809 born 2026-11-29T18:40:22Z: earlier
[2026-11-30T10:19:42Z] 808b1b6a-9866-4b43-b51c-16c2606c485e born 2026-11-30T10:12:25Z: live, process [4007905]
[2026-11-30T10:19:42Z] d5790b82-94a6-43ed-83f0-8f02c1555750 born 2026-11-29T09:57:49Z: live, process [3863059]
[2026-11-30T10:19:42Z] e91e3dce-77f4-5926-9c2f-9b10a75796dc born 2026-11-29T18:40:22Z: earlier
[2026-11-30T10:19:42Z] PEAK 26763264 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
2026-11-30T10:19:53.320623881Z
[2026-11-30T10:19:53Z] TZ-63 tz63-km1-account.py reclaim /tmp/claude-0/-root-btc-5m-twap/6d6d6fb9..., python 3.12.3
[2026-11-30T10:19:53Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/6d6d6fb9-ea20-4e97-baf2-f01588bf2809, an earlier session's directory of 0 files: nothing of it is kept
[2026-11-30T10:19:53Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3146 -> 3146 files
[2026-11-30T10:19:53Z] PEAK 27025408 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
exit=1
2026-11-30T10:19:53.431153776Z
[2026-11-30T10:19:53Z] TZ-63 tz63-km1-account.py reclaim /tmp/claude-0/-root-btc-5m-twap/e91e3dce..., python 3.12.3
[2026-11-30T10:19:53Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/e91e3dce-77f4-5926-9c2f-9b10a75796dc, an earlier session's directory of 12 files: nothing of it is kept
[2026-11-30T10:19:53Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3146 -> 3146 files
[2026-11-30T10:19:53Z] PEAK 27025408 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
exit=1
```

```
/root/tz62-work: §0.3 printed exit=1; nothing runs
```

### 2.6 Free-space and `MemAvailable` reads, each with its instant and bound

| instant (UTC) | host | read | value | bound |
|---|---|---|---|---|
| 10:12:54 | capture | `/var/lib` free, §0.0 (session) | 8,930,009,088 | 7,795,535,636 |
| 10:12:54 | capture | `MemAvailable`, §0.0 (session) | 219,975,680 | 115,104,000 |
| 10:13:45 | capture | `/var/lib` free, `00-ready.log` | 8,928,362,496 | 7,795,535,636 |
| 10:13:45 | capture | `MemAvailable`, `00-ready.log` | 195,121,152 | 115,104,000 |
| 10:14:05 | capture | `avail`, §0.3 | 8,927,145,984 | 7,795,535,636 |
| 10:14:05 | capture | `MemAvailable`, §0.3 | 242,511,872 | 115,104,000 |
| 10:20:06 | Kalshi | `MemAvailable`, `keygen` | 564,072,448 | 115,104,000 |
| 10:20:06 | Kalshi | `/` available, `keygen` | 16,675,274,752 | 2,247,483,648 |
| 10:31:28 | Kalshi | `MemAvailable`, `keyid` | 563,634,176 | 115,104,000 |
| 10:31:28 | Kalshi | `/` available, `keyid` | 16,675,241,984 | 2,247,483,648 |
| 10:31:44 | Kalshi | `MemAvailable`, `account` | 566,530,048 | 115,104,000 |
| 10:31:44 | Kalshi | `/` available, `account` | 16,675,233,792 | 2,247,483,648 |
| 10:31:53 | Kalshi | `MemAvailable`, `fund` | 618,582,016 | 115,104,000 |
| 10:31:53 | Kalshi | `/` available, `fund` | 16,675,225,600 | 2,247,483,648 |
| 10:39:58 | Kalshi | `MemAvailable`, `admin-delete` | 577,683,456 | 115,104,000 |
| 10:39:58 | Kalshi | `/` available, `admin-delete` | 16,666,632,192 | 2,247,483,648 |
| 10:45 | capture | `avail`, §3.6 | 9,080,188,928 | — (printed) |
| 10:45 | capture | `MemAvailable`, §3.6 | 225,804,288 | — (printed) |

---

## 3. State left, and publication

**At Kalshi:** the account's usage tier `advanced` (granted `201`, from `basic`); subaccount 1 exists
and holds `50.000000` USD on shard 0; KM1's key `km1-stockholm` (`cad5ba43...`) is listed with
`subaccount` `1` and scopes `read` and `write::trade`, and its read of subaccount 0 was refused `403`
`subaccount_is_restricted_by_API_key`; the admin key `km1-admin` is deleted (`204`, then refused
`401`), and K2's `k1-stockholm` (`9238c066...`) is unchanged. **On the Kalshi host:**
`/etc/kalshi-bot/km1/` `0700` with its three files `0600`; `/etc/kalshi-bot/admin` absent; K2's code
`main`'s `128f337c…`; **`k2-bot.service` enabled and `failed`, its stop record `UNRECONCILED` standing**;
`/root/tz63-work` removed (`exit=1`). **The Boss's act:** none on the admin key, which G-ADMIN-GONE
read deleted at Kalshi and removed from the host.

**Branch** `tz-63-km1-account`, commit `3124d596f93f86baf1922ea791339fa1eedc234a`, pushed. Its two files
are at §0.1's SHA-256. **Pull request** #60, not merged. No Release, as TZ-63 §2 says. Where nothing
copied is named below, nothing was copied.

```
2026-11-30T10:14:57.627412348Z
Preparing worktree (new branch 'tz-63-km1-account')
branch 'tz-63-km1-account' set up to track 'origin/main'.
HEAD is now at 5763aab Update SYSTEM-MAP.md
8a5e6375d73f07bd37c7a509dc299938043f823c2ea0ca110728aa6ccb5a20e1  /root/tz63-work/wt/research/tz63-km1-account.py
176caa1429a951ddb84562ff1e0b9a156ca7e126ba60f640c6f1b25cd38f10e1  /root/tz63-work/wt/engine/k2-bot.py
 engine/k2-bot.py             |  267 ++++++-
 research/tz63-km1-account.py | 1798 ++++++++++++++++++++++++++++++++++++++++++
 2 files changed, 2036 insertions(+), 29 deletions(-)
```

```
2026-11-30T10:15:04.709200820Z
[2026-11-30T10:15:04Z] TZ-63 tz63-km1-account.py fingerprint , python 3.12.3
[2026-11-30T10:15:04Z] re-derived A2 research/twap-divergence.py sha256[:12] 6c5089330629 equal
[2026-11-30T10:15:04Z] re-derived A4 BTC-EXECUTOR-INSTRUCTIONS.md sha256[:12] 6ac6e10aeabc equal
[2026-11-30T10:15:04Z] re-derived A5 research/recorder/recorder.py sha256[:12] 0f6c90451cbd equal
[2026-11-30T10:15:04Z] re-derived A6 research/pfair.py sha256[:12] 729f0bcdbee3 equal
[2026-11-30T10:15:04Z] BTC-EXECUTOR-INSTRUCTIONS.md                        235 lines    11255 bytes 6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617 frozen equal
[2026-11-30T10:15:04Z] research/twap-divergence.py                        1135 lines    50928 bytes 6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473 frozen equal
[2026-11-30T10:15:04Z] research/selftest-twap-divergence.py                376 lines    16736 bytes ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a frozen equal
[2026-11-30T10:15:04Z] research/tz02-distribution.py                       334 lines    14511 bytes f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4 tracked
[2026-11-30T10:15:04Z] research/pfair.py                                   441 lines    19357 bytes 729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68 frozen equal
[2026-11-30T10:15:04Z] research/selftest-pfair.py                          619 lines    32559 bytes b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa frozen equal
[2026-11-30T10:15:04Z] research/tz06-calibration.py                        577 lines    27138 bytes 715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f frozen equal
[2026-11-30T10:15:04Z] research/tz07a-variance-time.py                     623 lines    28414 bytes 513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771 frozen equal
[2026-11-30T10:15:04Z] research/tz07b-settlement-dispersion.py             515 lines    24926 bytes 424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc frozen equal
[2026-11-30T10:15:04Z] research/tz08a-out-of-sample.py                     745 lines    38822 bytes 37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c frozen equal
[2026-11-30T10:15:04Z] research/tz09-disk-inventory.py                     894 lines    41004 bytes b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6 frozen equal
[2026-11-30T10:15:04Z] research/tz10b-sigma-or-link.py                    1224 lines    61018 bytes 406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088 frozen equal
[2026-11-30T10:15:04Z] research/tz11a-student-link.py                     1231 lines    64732 bytes 0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839 frozen equal
[2026-11-30T10:15:04Z] research/tz12-sized-gate.py                        1157 lines    61637 bytes d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999 frozen equal
[2026-11-30T10:15:04Z] research/tz13-sized-gate-test3.py                  1074 lines    53901 bytes a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd frozen equal
[2026-11-30T10:15:04Z] research/tz14-quote-inventory.py                   2124 lines   109972 bytes 978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02 frozen equal
[2026-11-30T10:15:04Z] research/tz15-phase2-gate.py                       1517 lines    73799 bytes 66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3 frozen equal
[2026-11-30T10:15:04Z] research/tz16a-phase2-decisive-gate.py             2198 lines   111192 bytes 3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125 frozen equal
[2026-11-30T10:15:04Z] research/tz17-settlement-chain.py                  1102 lines    38622 bytes e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92 frozen equal
[2026-11-30T10:15:04Z] research/tz18a-chainbook-capture.py                1683 lines    69517 bytes e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae frozen equal
[2026-11-30T10:15:04Z] research/tz20-capture-under-systemd.py              771 lines    36528 bytes 104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7 frozen equal
[2026-11-30T10:15:04Z] research/tz21-recorder-memory.py                   1284 lines    59009 bytes d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f frozen equal
[2026-11-30T10:15:04Z] research/tz23-maker-m0.py                          1184 lines    54885 bytes 6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f frozen equal
[2026-11-30T10:15:04Z] research/tz24-nesting-b2.py                        1535 lines    76142 bytes 4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b frozen equal
[2026-11-30T10:15:04Z] research/tz26-nesting-b3-capture.py                2492 lines   118466 bytes caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec frozen equal
[2026-11-30T10:15:04Z] research/tz27-pairbook-archive.py                  2078 lines   106284 bytes 2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673 frozen equal
[2026-11-30T10:15:04Z] research/tz28-pairbook-archive-timer.py            1438 lines    74576 bytes 46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4 frozen equal
[2026-11-30T10:15:04Z] research/tz29-maker-m0-second-look.py              1225 lines    68959 bytes 18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905 frozen equal
[2026-11-30T10:15:04Z] research/tz30-nesting-b3-measure.py                2518 lines   131119 bytes 93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab frozen equal
[2026-11-30T10:15:04Z] research/tz31-who-earns.py                         1523 lines    84775 bytes 7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765 frozen equal
[2026-11-30T10:15:04Z] research/tz32-our-quoting.py                       2576 lines   138209 bytes 6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61 frozen equal
[2026-11-30T10:15:04Z] research/tz33-reward-book-capture.py               3542 lines   175160 bytes a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670 frozen equal
[2026-11-30T10:15:04Z] research/tz34-rewardbook-archive-timer.py          1791 lines    99388 bytes 1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72 frozen equal
[2026-11-30T10:15:04Z] research/tz35-advisor-deploy.py                     802 lines    42049 bytes d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5 frozen equal
[2026-11-30T10:15:04Z] research/tz36-advisor-trust.py                      582 lines    32925 bytes a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5 frozen equal
[2026-11-30T10:15:04Z] research/tz37-capital-allocation.py                 808 lines    51269 bytes eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb frozen equal
[2026-11-30T10:15:04Z] research/tz38-adv3-pit-validation.py               1782 lines    90181 bytes 579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b frozen equal
[2026-11-30T10:15:04Z] research/tz39-advisor-checks.py                    1139 lines    73892 bytes 18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3 frozen equal
[2026-11-30T10:15:04Z] research/tz40-advisor-strong.py                    1436 lines    95474 bytes 4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b frozen equal
[2026-11-30T10:15:04Z] research/tz42-advisor-registry.py                  2088 lines   134077 bytes b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f frozen equal
[2026-11-30T10:15:04Z] research/tz43-l0-our-quote.py                      3056 lines   152905 bytes 48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf frozen equal
[2026-11-30T10:15:04Z] research/tz44-l0-inputs-release.py                 1616 lines    90703 bytes 0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190 frozen equal
[2026-11-30T10:15:04Z] research/tz45-l0-rule-w.py                         4299 lines   233655 bytes 4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4 frozen equal
[2026-11-30T10:15:04Z] research/tz46-capture-room.py                      1644 lines    88254 bytes 363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6 frozen equal
[2026-11-30T10:15:04Z] research/tz49-live-host.py                         2127 lines   113254 bytes efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b frozen equal
[2026-11-30T10:15:04Z] research/tz53-l1-account.py                        3324 lines   188378 bytes e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94 frozen equal
[2026-11-30T10:15:04Z] research/tz54-liq-guard.py                         3323 lines   188349 bytes fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf frozen equal
[2026-11-30T10:15:04Z] research/tz55-liq-guard-v2.py                      3323 lines   188383 bytes 1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35 frozen equal
[2026-11-30T10:15:04Z] research/tz56-k0-favourite.py                      2269 lines   116543 bytes 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db frozen equal
[2026-11-30T10:15:04Z] research/tz57-k0-poly-second-look.py                751 lines    40826 bytes 8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942 frozen equal
[2026-11-30T10:15:04Z] research/tz58-kalshi-host.py                       2359 lines   118906 bytes 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 frozen equal
[2026-11-30T10:15:04Z] research/tz59-k2-unit.py                            537 lines    25600 bytes e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4 frozen equal
[2026-11-30T10:15:04Z] research/tz62-km0-maker.py                          895 lines    50054 bytes 2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72 frozen equal
[2026-11-30T10:15:04Z] docs/l1-sign.html                                   218 lines    11846 bytes f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528 frozen equal
[2026-11-30T10:15:04Z] research/recorder/recorder.py                       651 lines    27821 bytes 0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7 frozen equal
[2026-11-30T10:15:04Z] research/recorder/config.py                         112 lines     4773 bytes 8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d frozen equal
[2026-11-30T10:15:04Z] research/recorder/manifest.py                       254 lines    10002 bytes 79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045 frozen equal
[2026-11-30T10:15:04Z] research/recorder/analyze.py                        813 lines    34705 bytes eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d frozen equal
[2026-11-30T10:15:04Z] research/recorder/probe.py                          227 lines     9324 bytes 50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2 frozen equal
[2026-11-30T10:15:04Z] research/recorder/selftest.py                       573 lines    30591 bytes c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90 frozen equal
[2026-11-30T10:15:04Z] deploy/systemd/btc-recorder.service                  23 lines      707 bytes 3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1 frozen equal
[2026-11-30T10:15:04Z] deploy/systemd/btc-chainbook.service                 22 lines      724 bytes a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2 frozen equal
[2026-11-30T10:15:04Z] deploy/systemd/btc-pairbook.service                  22 lines      761 bytes ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8 frozen equal
[2026-11-30T10:15:04Z] deploy/systemd/btc-pairbook-archive.service          17 lines      794 bytes 2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7 frozen equal
[2026-11-30T10:15:04Z] deploy/systemd/btc-pairbook-archive.timer            13 lines      417 bytes 07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913 frozen equal
[2026-11-30T10:15:04Z] deploy/systemd/btc-rewardbook.service                23 lines      817 bytes 7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec frozen equal
[2026-11-30T10:15:04Z] deploy/systemd/btc-rewardbook-archive.service        17 lines      810 bytes a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f frozen equal
[2026-11-30T10:15:04Z] deploy/systemd/btc-rewardbook-archive.timer          12 lines      435 bytes 7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824 frozen equal
[2026-11-30T10:15:04Z] deploy/systemd/adv3-bot.service                      27 lines      863 bytes 82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66 frozen equal
[2026-11-30T10:15:04Z] deploy/systemd/l1-bot.service                        29 lines     1014 bytes a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266 frozen equal
[2026-11-30T10:15:04Z] engine/l1-bot.py                                   3656 lines   188968 bytes 98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214 frozen equal
[2026-11-30T10:15:04Z] deploy/systemd/liq-guard.service                     30 lines     1086 bytes 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 frozen equal
[2026-11-30T10:15:04Z] guard/liq-guard.py                                 2772 lines   148628 bytes 6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a frozen equal
[2026-11-30T10:15:04Z] deploy/systemd/k2-bot.service                        30 lines     1082 bytes d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222 frozen equal
[2026-11-30T10:15:04Z] engine/k2-bot.py                                   2777 lines   143294 bytes 128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c frozen equal
[2026-11-30T10:15:04Z] advisor/RULE-ADV-3.txt                               33 lines     3203 bytes ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169 frozen equal
[2026-11-30T10:15:04Z] advisor/adv3.py                                     895 lines    51834 bytes 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 frozen equal
[2026-11-30T10:15:04Z] advisor/adv3-bot.py                                2548 lines   157438 bytes c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11 frozen equal
[2026-11-30T10:15:04Z] advisor/selftest-adv3.py                            256 lines    19111 bytes 6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398 frozen equal
[2026-11-30T10:15:04Z] .gitignore                                            5 lines      252 bytes 9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b tracked
[2026-11-30T10:15:04Z] SYSTEM-MAP.md 1209 lines 293048 bytes sha256 9620ad64bc551108328c294c598be4a065111639ccfe2cdaa6fa52e8ae8a259e
[2026-11-30T10:15:04Z] FINGERPRINT PASS: revision 2026-11-30-b; anchors 6 of 6, 4 re-derived; rows 81: frozen 78 of 78 equal, tracked 2, reported 1
[2026-11-30T10:15:04Z] PEAK 27549696 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
```

```
2026-11-30T10:15:04.865479903Z
[tz-63-km1-account 3124d59] TZ-63: KM1's account - research/tz63-km1-account.py; K2 reads its own subaccount - engine/k2-bot.py
 Committer: root <root@vultr.guest>
Your name and email address were configured automatically based
on your username and hostname. Please check that they are accurate.
You can suppress this message by setting them explicitly. Run the
following command and follow the instructions in your editor to edit
your configuration file:

    git config --global --edit

After doing this, you may fix the identity used for this commit with:

    git commit --amend --reset-author

 2 files changed, 2036 insertions(+), 29 deletions(-)
 create mode 100644 research/tz63-km1-account.py
remote: 
remote: Create a pull request for 'tz-63-km1-account' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-63-km1-account        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-63-km1-account -> tz-63-km1-account
branch 'tz-63-km1-account' set up to track 'origin/tz-63-km1-account'.
exit=0
3124d596f93f86baf1922ea791339fa1eedc234a
fatal: 'origin' does not appear to be a git repository
fatal: Could not read from remote repository.

Please make sure you have the correct access rights
and the repository exists.
3124d596f93f86baf1922ea791339fa1eedc234a	refs/heads/tz-63-km1-account
```

```
2026-11-30T10:15:13.722348391Z
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/60
exit=0
```

`80-kh-copy.log` — the Kalshi host's logs, equal line for line:

```
2026-11-30T10:44:53.027948176Z
tar exit=0
484ce9f4a14032e45979b338f52e049857c0531a6f34955f24e525136e99fb80  logs/40-host.log
59d65e87721fd045a92f9e3a1efdf7962897e8b0c6ff85cf94bcea8ddb6d9c2a  logs/41-logins.log
af5df6cfef6ec4547935fcabe3a805b607ed399778644bba9497cccb3d211fb6  logs/50-selftest.log
d9d20aa314292fbdc9ef305341737aae7e50e2d0730bf8377d5961ad881c5900  logs/51-unit-selftest.log
782e48397127f5a6ff7795c8acf6a87caba36b97e4ce3de961dbd6bb7f36bdc6  logs/55-keygen.log
48b60eb9a66cca65ba0f71884ffe728d1425f5a6d6bfe00ed4dfa302320d817b  logs/56-keyid.log
bb2cefdc9f9cc412ff89bf9ce830c638da16f14fb82647a4a3a9551856503d3c  logs/60-account.log
694eb1f489992fea835c48fe7b6838e969ed9440ef27755630d829a00107d239  logs/70-status.log
c56b9cd0e6e88bae7abd22d6e2af2279ffc9d812a6ec2c269bbf0dcfb209d343  logs/71-unit.log
a8667327edb36678c81e6d36926975661453330010e06b00308707e26078ed36  logs/72-host-after.log
--- local
484ce9f4a14032e45979b338f52e049857c0531a6f34955f24e525136e99fb80  logs/40-host.log
59d65e87721fd045a92f9e3a1efdf7962897e8b0c6ff85cf94bcea8ddb6d9c2a  logs/41-logins.log
af5df6cfef6ec4547935fcabe3a805b607ed399778644bba9497cccb3d211fb6  logs/50-selftest.log
d9d20aa314292fbdc9ef305341737aae7e50e2d0730bf8377d5961ad881c5900  logs/51-unit-selftest.log
782e48397127f5a6ff7795c8acf6a87caba36b97e4ce3de961dbd6bb7f36bdc6  logs/55-keygen.log
48b60eb9a66cca65ba0f71884ffe728d1425f5a6d6bfe00ed4dfa302320d817b  logs/56-keyid.log
bb2cefdc9f9cc412ff89bf9ce830c638da16f14fb82647a4a3a9551856503d3c  logs/60-account.log
694eb1f489992fea835c48fe7b6838e969ed9440ef27755630d829a00107d239  logs/70-status.log
c56b9cd0e6e88bae7abd22d6e2af2279ffc9d812a6ec2c269bbf0dcfb209d343  logs/71-unit.log
a8667327edb36678c81e6d36926975661453330010e06b00308707e26078ed36  logs/72-host-after.log
equal line for line exit=0
```

`90-closing.log` — §0.3's reads again, the key directories, and contract §4.2's separation self-check
(its last lines: `0`; `engine/k2-bot.py` and `research/tz63-km1-account.py`; no `.parquet` or `.zip`):

```
Mon Nov 30 10:45:07 AM UTC 2026
1796035507
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     220512 kB
SwapTotal:       3174396 kB
SwapFree:        2334168 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 9080188928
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
538516937	/var/lib/btc-rewardbook
826381376	/root/btc-forensics
33714676
3146
/root/.ssh/kalshi-host exit=0
1
/root/tz62-work exit=1
/root/btc-5m-twap       5763aab [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
/root/tz63-work/wt      3124d59 [tz-63-km1-account]
/tmp/claude-0/-root-btc-5m-twap/265d354f-6e53-5ae1-882b-f62fe3cadc22/scratchpad
total 32
drwx------  6 root root  4096 Nov 30 10:19 .
drwx------ 50 root root 12288 Nov 30 10:12 ..
drwx------  3 root root  4096 Nov 29 09:57 1d468f06-ba97-5f4c-a235-c6798a408ef6
drwx------  5 root root  4096 Nov 30 10:12 265d354f-6e53-5ae1-882b-f62fe3cadc22
drwx------  3 root root  4096 Nov 30 10:12 808b1b6a-9866-4b43-b51c-16c2606c485e
drwx------  3 root root  4096 Nov 29 09:57 d5790b82-94a6-43ed-83f0-8f02c1555750
--- the Kalshi host's key directories
/etc/kalshi-bot:
total 32
drwx------   3 root root 4096 Nov 30 10:40 .
drwxr-xr-x 115 root root 4096 Nov 30 06:02 ..
-rw-------   1 root root   10 Nov 29 11:50 chat-id
-rw-------   1 root root  119 Nov 28 23:43 ed25519.key
-rw-------   1 root root  113 Nov 28 23:43 ed25519.pub
-rw-------   1 root root   37 Nov 29 00:02 key-id
drwx------   2 root root 4096 Nov 30 10:31 km1
-rw-------   1 root root   47 Nov 29 11:49 telegram-token

/etc/kalshi-bot/km1:
total 20
drwx------ 2 root root 4096 Nov 30 10:31 .
drwx------ 3 root root 4096 Nov 30 10:40 ..
-rw------- 1 root root  119 Nov 30 10:20 ed25519.key
-rw------- 1 root root  113 Nov 30 10:20 ed25519.pub
-rw------- 1 root root   37 Nov 30 10:31 key-id
admin key exit=1
--- contract 4.2 separation self-check
0
engine/k2-bot.py
research/tz63-km1-account.py
grep exit=1
```

`99-selfcheck.log` — G-PRINT, `0` of each form:

```
2026-11-30T10:45:14.194941376Z
logs/00-ready.log ipv4 0 token 0 private-key 0 uuid 0
logs/01-stage.log ipv4 0 token 0 private-key 0 uuid 0
logs/02-fingerprint.log ipv4 0 token 0 private-key 0 uuid 0
logs/03-host-gate.log ipv4 0 token 0 private-key 0 uuid exempt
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
logs/30-scratch.log ipv4 0 token 0 private-key 0 uuid exempt
logs/32-reclaim-scratch.log ipv4 0 token 0 private-key 0 uuid exempt
logs/33-reclaim-earlier.log ipv4 0 token 0 private-key 0 uuid 0
logs/35-key-handover.log ipv4 0 token 0 private-key 0 uuid 0
logs/36-account-start.log ipv4 0 token 0 private-key 0 uuid 0
logs/80-kh-copy.log ipv4 0 token 0 private-key 0 uuid 0
logs/90-closing.log ipv4 0 token 0 private-key 0 uuid exempt
logs/99-selfcheck.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/40-host.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/41-logins.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/50-selftest.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/51-unit-selftest.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/55-keygen.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/56-keyid.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/60-account.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/70-status.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/71-unit.log ipv4 0 token 0 private-key 0 uuid 0
kh/logs/72-host-after.log ipv4 0 token 0 private-key 0 uuid 0
```

`95-kh-reclaim.log` — §9 on the Kalshi host:

```
inactive
tz63-account exit=4
exit=1
```

B-RECLAIM-OWN, `S/reclaim.log`:

```
2026-11-30T10:47:07.322332145Z
[2026-11-30T10:47:07Z] TZ-63 tz63-km1-account.py reclaim /root/tz63-work, python 3.12.3
[2026-11-30T10:47:07Z] reclaim: /root/tz63-work/wt skipped: no file but its HEAD's, and HEAD 3124d596f93f86baf1922ea791339fa1eedc234a is its upstream's
[2026-11-30T10:47:07Z] R copied c69ee32acb78241cd5ebd53e990d8b916e2f0ef51ac2e13f61be195690ee480b /root/btc-forensics/tz63-work--kh-local.sha
[2026-11-30T10:47:07Z] R copied c69ee32acb78241cd5ebd53e990d8b916e2f0ef51ac2e13f61be195690ee480b /root/btc-forensics/tz63-work--kh-remote.sha
[2026-11-30T10:47:07Z] R copied d0e91fb3602fdb8ee54322b587855fa6f610c9b7a4b08ec9f9e9b8e2fa76d77c /root/btc-forensics/tz63-work--ready.sh
[2026-11-30T10:47:07Z] R copied e96f9f8aa2c7744214e79b2a556375619dd42496f9a0c1fdc551e2294cce9556 /root/btc-forensics/tz63-work--report-ev.json
[2026-11-30T10:47:07Z] R copied af5ab6ca979e196f3d9bc4c151b121e9fc1b2f25d269bcb4c11df617ee1827b2 /root/btc-forensics/tz63-work--report-fp.md
[2026-11-30T10:47:07Z] R copied fffd7fdf84ffd364bdc1c681f65f2d080d2d31a4d027e7095f76c6ebe6f411b4 /root/btc-forensics/tz63-work--report-tpl.md
[2026-11-30T10:47:07Z] R copied 04645d9a6df95b49796dbce9cc25e48618f466d23afc8b673d717a61e1b4c6e1 /root/btc-forensics/tz63-work--stage.py
[2026-11-30T10:47:07Z] R copied 484ce9f4a14032e45979b338f52e049857c0531a6f34955f24e525136e99fb80 /root/btc-forensics/tz63-work--kh--logs--40-host.log
[2026-11-30T10:47:07Z] R copied 59d65e87721fd045a92f9e3a1efdf7962897e8b0c6ff85cf94bcea8ddb6d9c2a /root/btc-forensics/tz63-work--kh--logs--41-logins.log
[2026-11-30T10:47:07Z] R copied af5df6cfef6ec4547935fcabe3a805b607ed399778644bba9497cccb3d211fb6 /root/btc-forensics/tz63-work--kh--logs--50-selftest.log
[2026-11-30T10:47:07Z] R copied d9d20aa314292fbdc9ef305341737aae7e50e2d0730bf8377d5961ad881c5900 /root/btc-forensics/tz63-work--kh--logs--51-unit-selftest.log
[2026-11-30T10:47:07Z] R copied 782e48397127f5a6ff7795c8acf6a87caba36b97e4ce3de961dbd6bb7f36bdc6 /root/btc-forensics/tz63-work--kh--logs--55-keygen.log
[2026-11-30T10:47:07Z] R copied 48b60eb9a66cca65ba0f71884ffe728d1425f5a6d6bfe00ed4dfa302320d817b /root/btc-forensics/tz63-work--kh--logs--56-keyid.log
[2026-11-30T10:47:07Z] R copied bb2cefdc9f9cc412ff89bf9ce830c638da16f14fb82647a4a3a9551856503d3c /root/btc-forensics/tz63-work--kh--logs--60-account.log
[2026-11-30T10:47:07Z] R copied 694eb1f489992fea835c48fe7b6838e969ed9440ef27755630d829a00107d239 /root/btc-forensics/tz63-work--kh--logs--70-status.log
[2026-11-30T10:47:07Z] R copied c56b9cd0e6e88bae7abd22d6e2af2279ffc9d812a6ec2c269bbf0dcfb209d343 /root/btc-forensics/tz63-work--kh--logs--71-unit.log
[2026-11-30T10:47:07Z] R copied a8667327edb36678c81e6d36926975661453330010e06b00308707e26078ed36 /root/btc-forensics/tz63-work--kh--logs--72-host-after.log
[2026-11-30T10:47:07Z] R copied 81aca9e431f9822e15d4fcecfd241d32ccb1f4aa9aaa1ee1f22d44f91287477f /root/btc-forensics/tz63-work--logs--00-ready.log
[2026-11-30T10:47:07Z] R copied 82d74cc37720b48e71fca3a8c414b170d336a5f8d37f9e8969abf9f047056f88 /root/btc-forensics/tz63-work--logs--01-stage.log
[2026-11-30T10:47:07Z] R copied 64af8277b2e06ee21c5fbe3a0f59187f1bb309d4cf6c21b04563474e5e55de89 /root/btc-forensics/tz63-work--logs--02-fingerprint.log
[2026-11-30T10:47:07Z] R copied c96142fc0643572c4e112396d8850f250774ecbe5e544e9d9ac6ed4194e958fd /root/btc-forensics/tz63-work--logs--03-host-gate.log
[2026-11-30T10:47:07Z] R copied 3f7d1bc9f802fab07595e8e32f18d41a48311ac17a6b3270318184f859b78294 /root/btc-forensics/tz63-work--logs--05-number.log
[2026-11-30T10:47:07Z] R copied da4e826cf96b78d83827546f0b182157b690025f82e96b2a513871eed38e763a /root/btc-forensics/tz63-work--logs--05-refs.log
[2026-11-30T10:47:07Z] R copied 3a91caa9546a52d3511c7be3d2a82d46479212a76a25150b21bb786eab6b0a22 /root/btc-forensics/tz63-work--logs--06-access.log
[2026-11-30T10:47:07Z] R copied 943e137d6ca9490d2a1e5f1503a1647fa56237a0cbeb63a21b871f29fc8bc9dc /root/btc-forensics/tz63-work--logs--07-copy.log
[2026-11-30T10:47:07Z] R copied be899f6d1ecbd81ad4a78707af1ed8402d6ec61138a69468693c21ee6c16a039 /root/btc-forensics/tz63-work--logs--08-methods.log
[2026-11-30T10:47:07Z] R copied 222c34309ec12dde1761d47b6fe82738668c24c6e88fb74bce425c085dca5f4a /root/btc-forensics/tz63-work--logs--10-number.log
[2026-11-30T10:47:07Z] R copied 6ea8a1092330a8ac798e0a5fd0851d2275bc749bb2b329c6f1f5c4294cc0b881 /root/btc-forensics/tz63-work--logs--10-refs.log
[2026-11-30T10:47:07Z] R copied 4f17206b3ce5ed4d56f786a324f4184ed1637509dbab8de94c835c0cf54dc6bc /root/btc-forensics/tz63-work--logs--11-worktree.log
[2026-11-30T10:47:07Z] R copied 080753c469108cf22f338ba7d7cb739bce70e0ea0356188e1022f9bee2d15aca /root/btc-forensics/tz63-work--logs--12-fingerprint.log
[2026-11-30T10:47:07Z] R copied 3f913cca36321dec2d4c140d2dc8b28e0f03ed0201d391b92c67c04fbfe3ad5f /root/btc-forensics/tz63-work--logs--13-push.log
[2026-11-30T10:47:07Z] R copied 6ae14af5859532d7a29d91df9708d3c7e1ab6a3f25e44212ae021cd8a534dd57 /root/btc-forensics/tz63-work--logs--14-pr.log
[2026-11-30T10:47:07Z] R copied a3c67fc39639543474268f8da7b678a4924dce789e011cc3318097179fc21df3 /root/btc-forensics/tz63-work--logs--20-selftest.log
[2026-11-30T10:47:07Z] R copied 9179a6c48afe1b920dbf58589357d599c80462b425017744b9efe8db4929bf58 /root/btc-forensics/tz63-work--logs--21-unit-selftest.log
[2026-11-30T10:47:07Z] R copied 6f3acd0dff55017f2b4d74fa7a6a7c7e5f0e4fa477000b0b8b135a978a510ec7 /root/btc-forensics/tz63-work--logs--30-scratch.log
[2026-11-30T10:47:07Z] R copied bcfac1adf2cab91c18b66ab56d4a444e5993799c704d026b648d4a3485216e3a /root/btc-forensics/tz63-work--logs--32-reclaim-scratch.log
[2026-11-30T10:47:07Z] R copied 3f0c3147d0172fe3be07e5490e69e6e325f74343deb526295742b56fc9aebda3 /root/btc-forensics/tz63-work--logs--33-reclaim-earlier.log
[2026-11-30T10:47:07Z] R copied 85998d1cf6b54311e9a3dd2ad4a251972ddd4fff56953fa0ce8ed518653ccfb2 /root/btc-forensics/tz63-work--logs--35-key-handover.log
[2026-11-30T10:47:07Z] R copied 0d8b7d53de92a919d263f85f028e72635dc25e671c2a5ccd4821c94ca07b8c14 /root/btc-forensics/tz63-work--logs--36-account-start.log
[2026-11-30T10:47:07Z] R copied 09c20e3966d029baba5d1d35266c1c4d1de5099fdca60a162f12a5f90f1a8700 /root/btc-forensics/tz63-work--logs--80-kh-copy.log
[2026-11-30T10:47:07Z] R copied 67227a0d65d230fc356087713850e0a3d7edd8321a404cd2209404aa197668df /root/btc-forensics/tz63-work--logs--90-closing.log
[2026-11-30T10:47:07Z] R copied 847cbccb4a7a40692fb55a9ccc2f4a9b4d9f3520b1356dbd5ec0153254abaa56 /root/btc-forensics/tz63-work--logs--95-kh-reclaim.log
[2026-11-30T10:47:07Z] R copied 0662c51aac745299b6f15f23d712cb58c54bb68ee1564ecddf04f70042e3aa69 /root/btc-forensics/tz63-work--logs--99-selfcheck.log
[2026-11-30T10:47:07Z] R copied 33dc49d2ac9d905b40c43a00a2d36d5526c88c1c1664c2283e53e4ab8d512963 /root/btc-forensics/tz63-work--stage--b-account.sh
[2026-11-30T10:47:07Z] R copied 128f337cb14f632f1e32147097e132a38235526cd146c089752f7bee3c770e3c /root/btc-forensics/tz63-work--stage--engine--k2-bot-main.py
[2026-11-30T10:47:07Z] R copied 176caa1429a951ddb84562ff1e0b9a156ca7e126ba60f640c6f1b25cd38f10e1 /root/btc-forensics/tz63-work--stage--engine--k2-bot.py
[2026-11-30T10:47:07Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz63-work--stage--engine--tz56-k0-favourite.py
[2026-11-30T10:47:07Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz63-work--stage--engine--tz58-kalshi-host.py
[2026-11-30T10:47:07Z] R copied 8a5e6375d73f07bd37c7a509dc299938043f823c2ea0ca110728aa6ccb5a20e1 /root/btc-forensics/tz63-work--stage--engine--tz63-km1-account.py
[2026-11-30T10:47:07Z] R copied 8a5e6375d73f07bd37c7a509dc299938043f823c2ea0ca110728aa6ccb5a20e1 /root/btc-forensics/tz63-work--stage--research--tz63-km1-account.py
[2026-11-30T10:47:07Z] RECLAIM PASS: 50 files considered, 50 copied, 0 already held; the forensic store 3146 -> 3196 files
[2026-11-30T10:47:07Z] PEAK 27287552 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
worktree remove exit=0
exit=1
/root/btc-5m-twap       5763aab [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

The forensic store went from 3146 to 3196 files: §3.3 copied nothing (0 of 0, twice), and B-RECLAIM-OWN copied 50 files, each named above.

---

## 4. Gate

**G-KM1-ACCOUNT: BLOCKED** at G-FUND, F4 FAIL, `5 of 6`.
Credited sum `50.000` USD (5000 cents); subaccount 1's balance `50.000` USD on shard 0.

| gate | reading |
|---|---|
| FINGERPRINT, NUMBER, refs | PASS (`rows 81`, `78 of 78`; `2 of 2`; branch absent) |
| H1–H5, memory, disk | 8 of 8 PASS |
| access, the copy | PASS |
| KH | `5 of 5` PASS |
| G-LOGINS | `5 of 5` PASS — acceptances 108, foreign 0 |
| G-SSH | `publickey` alone, PASS |
| SELFTEST | `51 checks, 51 passed` and `100 checks`, on each host (§6 item 2) |
| G-KEYGEN | `6 of 6` PASS |
| G-KEYID | `2 of 2` PASS |
| G-K2 | PASS |
| G-ACCOUNT | `7 of 7` PASS |
| **G-FUND** | **`5 of 6` FAIL — F4** |
| G-REPROVE, G-HOLD, G-UNIT, G-LIVE | not reached |
| G-ADMIN-GONE | `4 of 4` PASS (on the FAIL) |
| G-PRINT | `0` of each form |

---

## 5. Validation

- **V1** `ready=1`, `exit=0`; seven `created`: asserted (§0.0's read; §0.1's script).
- **V2** `FINGERPRINT PASS: revision 2026-11-30-b; anchors 6 of 6, 4 re-derived; rows 81: frozen 78 of 78 equal, tracked 2, reported 1`, twice: asserted.
- **V3** eight checks of §0.3, PASS: the shell's reads, judged by the Executor against TZ thresholds (not asserted by code).
- **V4** `NUMBER PASS - 2 of 2`; `refs/heads/tz-63-km1-account absent`: asserted.
- **V5** §0.6 access and the copy's six SHA-256: the shell's output, compared by the Executor.
- **V6** `KH PASS: 5 of 5`; `G-LOGINS PASS: 5 of 5`; `G-SSH publickey alone, from outside: PASS`: asserted.
- **V7** `SELFTEST PASS: 51 checks, 51 passed` on each host; `SELFTEST PASS: 100 checks` on each host: asserted.
- **V8** the branch's two SHA-256, `diff --stat` naming two files, push and PR: the shell's output.
- **V9** `/root/tz62-work exit=1` at §0.3, nothing run.
- **V10** `G-KEYGEN PASS: 6 of 6`; `G-KEYID PASS: 2 of 2`, `written /etc/kalshi-bot/admin/key-id 0o600`: asserted.
- **V11** `G-K2 PASS`; `G-ACCOUNT PASS: 7 of 7`: asserted.
- **V12** **`G-FUND FAIL: 5 of 6`**, F4: asserted (exit 4). This stopped the run.
- **V13** to **V15**: not reached. `B-ACCOUNT END exit=1`.
- **V16** the copy equal line for line; G-PRINT `0` of each form; the separation self-check printed `0`.

---

## 6. What could not be implemented as written

1. **The order of start-up.** The Executor ran §0.0's readiness read once in the session (10:12:54
   UTC, `ready=1`) before it had finished reading the TZ under contract §1 step 2. That read was
   read-only. The read before `mkdir` was then recorded by a hand-typed summary line in
   `00-ready.log`, and the read itself was run again into that log (10:13:45 UTC, `ready=1`).
2. **The instrument's self-test count.** TZ-63 §3.2 and §4's table say `48 checks, 48 passed`, and
   §3.2 says `48 checks` for the Kalshi host too. §5, V7, C2 and C5 say `51`. The frozen instrument
   printed `SELFTEST PASS: 51 checks, 51 passed; refused by the hook: 0` on each host, every check
   asserted, `exit=0`. The Executor ran it as written, printed what it printed, and went on reading
   it against V7. The TZ contradicts itself here and the run did not resolve that.
3. **The scratchpad.** For one read, a copy of Appendix A's text was written to the session's
   scratchpad (`S/a.py`) to look for the self-test's printed line, then removed before §0.6. §0.0
   says nothing goes to the scratchpad but B-RECLAIM-OWN's log.
4. **Files in the work tree beside the logs:** `ready.sh` (§0.0's read, verbatim), `stage.py` (§0.1's
   script, its lines 170 to 225 of the TZ, fed to the interpreter on stdin instead of a pasted
   heredoc), and `kh-remote.sha` and `kh-local.sha` (§3.6's two listings, compared by `cmp`). The
   report's own drafts were there too. Each went to the forensic store with the logs by `reclaim`.
5. **The commit message** carries a `Co-Authored-By` trailer after TZ-63 §3.1's text, from the
   session's attribution rule.
6. **Commands beyond the TZ's text:** `git ls-remote` of the branch after the push. Its first try ran
   from the wrong directory and failed, and it was run again. After B-ACCOUNT's END, `70-status` and
   `71-unit` were read a second time (10:44 UTC), with `systemctl is-active k2-bot.service` and
   `test -e /var/lib/k2-bot/stop.json`, to record K2's stop. Before §9's removal, `systemctl
   is-active tz63-account` was read (`inactive`). Every relay line went into `36-account-start.log`.
   §9's Kalshi-host removal went to `95-kh-reclaim.log`, a name §3's table does not give.
7. **§3.6's `admin-delete`** did not run, because its condition did not hold: `/etc/kalshi-bot/admin`
   was absent after B-ACCOUNT's own `admin-delete`.
8. **No command was refused by the session's classifier**, and the Boss ran no block. His acts were
   B-KEY (registration and Key ID) and the deposit.
