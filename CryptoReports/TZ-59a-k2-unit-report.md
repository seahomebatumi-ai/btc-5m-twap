# TZ-59a report — K2's unit: BLOCKED at G-LOGINS (§0.6), `exit=4` — the Kalshi host's journal holds a root login by password from an address not the capture host's; nothing installed, no venue request

**Status: BLOCKED.** Executor model: Claude Opus 5.5, as the TZ names. Run begun 2026-11-29T11:09:25Z (`ready=1`,
second 40165 of a Sunday), blocked at 2026-11-29T11:10:39Z. **The Boss: delete the key `k1-stockholm` in your Kalshi account at once
— §6.**

## 0. Fingerprint

Required System Map revision `2026-11-29-c`; `SYSTEM-MAP.md` §0 reads `2026-11-29-c`. Anchors read from map §0 and
required by the TZ header, equal: `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3`
`0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5`
`0f6c90451cbd`, `A6` `729f0bcdbee3`. `I0 fingerprint` re-derived `A2`, `A4`, `A5` and `A6` as the first 12 hex
characters of their files' SHA-256. Primary checkout at `origin/main` `612be5e81931de478157e017933e55d3ed3cc321`.

`I0 fingerprint` (`logs/02-fingerprint.log`), asserted:
`FINGERPRINT PASS: revision 2026-11-29-c; anchors 6 of 6, 4 re-derived; rows 77: frozen 74 of 74 equal, tracked 2, reported 1`.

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
| `SYSTEM-MAP.md` | 1,182 | 260,887 | reported | `b6921c85fcf4d4b57d6c199ac00fb806c404708c27adb70635ad55808e6c3191` |

## The blocker

**G-LOGINS read FAIL, `3 of 5`, `exit=4`.** TZ-59a §0.6 says `exit=4` is BLOCKED and sends the run straight to §3.6's
copy and §9, with nothing installed. `L logins 41-logins` (`engine/k2-bot.py`'s `mode_logins`, staged at SHA-256
`6e72fd75fb5c6cc8f240c9441ccf1c532254a1e7884e6b49fa9e86f1bda88f9a`) ran on the Kalshi host to its reading this time.
TZ-59's defect is repaired: `refused 0`, no traceback. It read the journal of this boot from its first minute (L1 PASS):
48 acceptances, 1 foreign.

- **L2 FAIL.** One acceptance is neither the Executor's key nor TZ-58's B-ACCESS from the capture host:
  `ACCEPTED 2026-11-28T15:07:03Z password for root from ANOTHER ADDRESS`. That is 1 h 43 min after the host's boot at
  13:23:40Z, and 8 h 34 min before TZ-58's B-ACCESS at 23:41:01Z, which L2 does accept (`password for root from the
  capture host`). Every other acceptance, 46 of them, is `publickey for root from the capture host` by the Executor's
  key `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`.
- **L3 FAIL.** wtmp was read and holds 160 sessions. None is from the capture host's address, and none carries the
  console's `0.0.0.0`: 159 are `linuxuser on pts/0 from ANOTHER ADDRESS` and 1 is `root on pts/0 from ANOTHER
  ADDRESS`. The mode prints no instant for a session, so this run cannot say when the `linuxuser` sessions happened.
  The journal of this boot holds no acceptance for `linuxuser`.
- **L4 PASS** (root's one authorized key is the Executor's) and **L5 PASS** (`linuxuser` can log in, `authorized keys
  none`; no other account holds a key).

**State left.** Nothing of K2's was installed on the Kalshi host: `/root/k2-bot-svc` and `/var/lib/k2-bot` are absent
(`exit=1`) and `k2-bot.service` is `not-found`, read after §9. No token or chat id was written, and B-START was not
handed over. No Kalshi or Telegram request was made: every mode run printed `lookups 0, requests 0`. No branch, commit
or pull request was made. The work tree on both hosts was reclaimed under §9.

**Gates read before it:**
- §0.0 `ready=1`.
- §0.1: seven files `created` at their SHA-256.
- §0.2 FINGERPRINT PASS.
- §0.3: eight of eight checks.
  - H1 one manifest path.
  - H2 `/dev/vda2`, `31612203008`, `grep -c` `5`.
  - H3 `3.12.3`.
  - H4 four paths.
  - H5 `exit=0` and `1`.
  - Memory: `MemAvailable` `212,045,824` bytes (`207076 kB`) against `115,104,000`.
  - Disk: `avail` `9,242,812,416` against `7,795,535,636`.
  - Margin `9,242,812,416 + 75,708,773 − 7,300,000,000 − 445,535,636 = 1,572,985,553` bytes.
  - TZ-59's tree `/root/tz59-work exit=1`, absent.
- §0.5 `NUMBER PASS - 2 of 2`; `REFS 285 lines; refs/heads/tz-59a-k2-unit absent`.
- §0.6 access: `exit=0`, both fingerprints, `root`, the three trees `exit=1`. The copy: five SHA-256 equal.
- `KH PASS: 5 of 5`.

**Not run, because each follows G-LOGINS:** G-SSH (`08-methods.log`), §3.1 to §3.5 (the branch, the self-tests, §3.3,
B-START, B-DEPLOY), and §3.6's closing reads other than the copy.

## Evidence

`/root/tz59a-work/logs/41-logins.log` on the Kalshi host, printed by `L logins 41-logins` and copied to the capture
host. Its SHA-256 is `6818064721d8b13e89486cc70dc02fd86ac5061d314e1e33250fa458c6a0d983` on both hosts
(`80-kh-copy.log`, `equal exit=0`). It is quoted whole below, except that 158 of its 159 identical `linuxuser` lines
are collapsed into one line and a count, marked `[…]`. The file holds no address (G-PRINT, below).

```
2026-11-29T11:10:38.903612747Z
[2026-11-29T11:10:39Z] K2 k2-bot.py logins, python 3.12.3
[2026-11-29T11:10:39Z] LOGINS booted 2026-11-28T13:23:40Z; the journal's first entry 2026-11-28T13:23:46Z; 12954 lines
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T15:07:03Z password for root from ANOTHER ADDRESS
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:41:01Z password for root from the capture host
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:41:03Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:41:18Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:41:28Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:41:33Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:41:34Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:41:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:41:42Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:41:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:42:00Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:42:09Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:42:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:42:45Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:43:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:43:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:43:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:43:26Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-28T23:43:29Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T00:02:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T00:02:13Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T00:02:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T00:02:49Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T00:03:02Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T00:03:07Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T00:03:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T00:03:11Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T00:03:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T10:10:12Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T10:10:14Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T10:10:20Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T10:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T10:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T10:10:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T10:10:32Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T10:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T10:11:16Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T10:11:17Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T10:11:23Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T11:10:08Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T11:10:10Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T11:10:19Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T11:10:21Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T11:10:22Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T11:10:31Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] ACCEPTED 2026-11-29T11:10:38Z publickey for root from the capture host key SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II
[2026-11-29T11:10:39Z] SESSION root on pts/0 from ANOTHER ADDRESS
[2026-11-29T11:10:39Z] SESSION linuxuser on pts/0 from ANOTHER ADDRESS
[… the line above 158 times more: 159 in all …]
[2026-11-29T11:10:39Z] ACCOUNT linuxuser can log in; authorized keys none
[2026-11-29T11:10:39Z] ACCOUNT root can log in; authorized keys ['SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II']
[2026-11-29T11:10:39Z] L1 the journal holds this boot from its first minute PASS
[2026-11-29T11:10:39Z] L2 every acceptance root's from the capture host, by the Executor's key or B-ACCESS's password FAIL
[2026-11-29T11:10:39Z] L3 wtmp read, every network session from the capture host FAIL
[2026-11-29T11:10:39Z] L4 root's one authorized key the Executor's PASS
[2026-11-29T11:10:39Z] L5 no other account holds a key PASS
[2026-11-29T11:10:39Z] G-LOGINS FAIL: 3 of 5; acceptances 48, foreign 1; sessions 160
[2026-11-29T11:10:39Z] END logins; peak 45010944 bytes; refused 0; lookups 0, requests 0
exit=4
```

`40-host.log` (KH), same SHA-256 on both hosts, `97b20febb9c0a35f05f68b5670e601391973a72ea0aceb352a95a386bb5eb551`:

```
2026-11-29T11:10:31.347481117Z
[2026-11-29T11:10:31Z] K2 k2-bot.py host, python 3.12.3
[2026-11-29T11:10:31Z] KH1 Ubuntu 24.04 PASS
[2026-11-29T11:10:31Z] KH2 Python 3.12 PASS
[2026-11-29T11:10:31Z] KH3 not the capture host PASS
[2026-11-29T11:10:31Z] KH4 not the live host in Sofia PASS
[2026-11-29T11:10:31Z] KH5 the Kalshi host's own key, SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI, and /etc/kalshi-bot present PASS
[2026-11-29T11:10:31Z] KH PASS: 5 of 5
[2026-11-29T11:10:31Z] END host; peak 45006848 bytes; refused 0; lookups 0, requests 0
exit=0
```

**G-PRINT** (`logs/99-selfcheck.log`), over every log of the run on the capture host and the copied Kalshi host logs:
zero IPv4 addresses other than `0.0.0.0` and `127.0.0.1`, zero bot-token forms and zero `-----BEGIN` lines in each.
UUID forms are `0` in every log except `03-host-gate.log`, with `15`. Those are the Claude session directory names
that §0.3's `echo "$S"; ls -la …` must print: the scratchpad path and 14 sibling directories. None is a key, a token,
an order id or a Key ID.

**After the BLOCK** (TZ-59a §3, §9):
- The Kalshi host's two logs were copied, `sha256sum` equal line for line (`80-kh-copy.log`).
- `rm -rf /root/tz59a-work` ran on the Kalshi host, then `test -e`, `exit=1`.
- B-RECLAIM-OWN ran on the capture host without its `worktree remove`, since no worktree was made.

### B-RECLAIM-OWN (`S/reclaim.log`, quoted whole)

B-RECLAIM-OWN ran after this report was drafted and before it was committed (TZ-59a §9). It copied 24 files of
`/root/tz59a-work` into the forensic store by exclusive create, which took the store from 3,033 to 3,057 files. TZ-59's
tree needed no reclaim: §0.3 read it absent. `git worktree list` prints the primary checkout and
`/root/btc-recorder-svc`, the recorder's own worktree. §0.3 had already listed that worktree before the run; this run
did not make it and did not touch it. That is why the list is not "the primary checkout alone", as §9 words it.

```
2026-11-29T11:12:38.613887589Z
[2026-11-29T11:12:38Z] TZ-59a tz59-k2-unit.py reclaim, /root/tz59a-work, python 3.12.3
[2026-11-29T11:12:38Z] R copied aadd730156d7875b697fe8a613d8ee29bdd2ac6d6785e40f3ec74a6d1fdb55ce /root/btc-forensics/tz59a-work--kh-local.sums
[2026-11-29T11:12:38Z] R copied aadd730156d7875b697fe8a613d8ee29bdd2ac6d6785e40f3ec74a6d1fdb55ce /root/btc-forensics/tz59a-work--kh-remote.sums
[2026-11-29T11:12:38Z] R copied 633d105f8e657ef2b411892d09699421c43c16cee944e4b4ad4dcb725594a481 /root/btc-forensics/tz59a-work--table.md
[2026-11-29T11:12:38Z] R copied d0e91fb3602fdb8ee54322b587855fa6f610c9b7a4b08ec9f9e9b8e2fa76d77c /root/btc-forensics/tz59a-work--bin--ready.sh
[2026-11-29T11:12:38Z] R copied 44adf11973ba14cc5ccbe409a6ef4f9c6d01458cd3a9ec84ea89856dabe62f2d /root/btc-forensics/tz59a-work--bin--stage.sh
[2026-11-29T11:12:38Z] R copied 97b20febb9c0a35f05f68b5670e601391973a72ea0aceb352a95a386bb5eb551 /root/btc-forensics/tz59a-work--kh--logs--40-host.log
[2026-11-29T11:12:38Z] R copied 6818064721d8b13e89486cc70dc02fd86ac5061d314e1e33250fa458c6a0d983 /root/btc-forensics/tz59a-work--kh--logs--41-logins.log
[2026-11-29T11:12:38Z] R copied 4ff9ee64114f8854cd136e2a562ba05ce28ce03b0d42014abc04b08cf2803a5c /root/btc-forensics/tz59a-work--logs--00-ready.log
[2026-11-29T11:12:38Z] R copied 775650b4a73c1942576929d1b8b35e9b3dc1f9d6227b877c474813969c7f0b3d /root/btc-forensics/tz59a-work--logs--01-stage.log
[2026-11-29T11:12:38Z] R copied 4c56217d720f5683a5b3d6878ce4ec2a6edd2b4c4d1ec6ca74e5a0985ec7e3a9 /root/btc-forensics/tz59a-work--logs--02-fingerprint.log
[2026-11-29T11:12:38Z] R copied a3173f8f76b05e5c5f2b168a5f5dc5a9891222d6a547e393e21a7a592e17334a /root/btc-forensics/tz59a-work--logs--03-host-gate.log
[2026-11-29T11:12:38Z] R copied c8112a4696eafa6fc1538e432720ac79f54a5e7cc2e7a374e8d33f671784f614 /root/btc-forensics/tz59a-work--logs--05-number.log
[2026-11-29T11:12:38Z] R copied 8b15f458c505ef4b7cfb0d996afc1a80d76f9cec9aebe62a27a6fb61d72b84ec /root/btc-forensics/tz59a-work--logs--05-refs.log
[2026-11-29T11:12:38Z] R copied 404cade8dba1d2fb018759a26dbc949616008c2fc67bba332ba422d4ec794421 /root/btc-forensics/tz59a-work--logs--06-access.log
[2026-11-29T11:12:38Z] R copied 897a660107386054fb57ece0e44a839e9d437a92d7ba73067cfaaecc2cf1a5d7 /root/btc-forensics/tz59a-work--logs--07-copy.log
[2026-11-29T11:12:38Z] R copied 92a22d71d4204cb2615edcc553e45fb48fb71a10920949a45cd0b0bc2e84adad /root/btc-forensics/tz59a-work--logs--80-kh-copy.log
[2026-11-29T11:12:38Z] R copied 7b60cd87ce2c4f27e92a515ddd6c4c5dcf700572acedb56b11f67da9300dc3cf /root/btc-forensics/tz59a-work--logs--99-selfcheck.log
[2026-11-29T11:12:38Z] R copied a0908f8c5590a76b6c9f6b4c7d603fc81177b7ffdc389e1118465cf650c18188 /root/btc-forensics/tz59a-work--stage--b-deploy.sh
[2026-11-29T11:12:38Z] R copied d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222 /root/btc-forensics/tz59a-work--stage--deploy--systemd--k2-bot.service
[2026-11-29T11:12:38Z] R copied 6e72fd75fb5c6cc8f240c9441ccf1c532254a1e7884e6b49fa9e86f1bda88f9a /root/btc-forensics/tz59a-work--stage--engine--k2-bot.py
[2026-11-29T11:12:38Z] R copied d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222 /root/btc-forensics/tz59a-work--stage--engine--k2-bot.service
[2026-11-29T11:12:38Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz59a-work--stage--engine--tz56-k0-favourite.py
[2026-11-29T11:12:38Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz59a-work--stage--engine--tz58-kalshi-host.py
[2026-11-29T11:12:38Z] R copied 972a777acc5d5cbd8128b6ecda9d302daa505af1c0369ccc78340e89528a9e5a /root/btc-forensics/tz59a-work--stage--research--tz59-k2-unit.py
[2026-11-29T11:12:38Z] RECLAIM PASS: 24 files considered, 24 copied, 0 already held; the forensic store 3033 -> 3057 files
[2026-11-29T11:12:38Z] PEAK 18219008 bytes; refused by the hook 0; exit 0
exit=0
exit=1
/root/btc-5m-twap       612be5e [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

## 6. What could not be implemented as written — and, first, what the Boss does now (TZ-59a §0.6, §1.3 item 5, §4.1)

**Delete the key `k1-stockholm` in your Kalshi account at once.** The account holds your deposit (TZ-59a §1.3), and that
key can trade it. Once it is deleted, Kalshi refuses every request signed by it. **Then reinstall the Kalshi host from
Vultr's panel, and run TZ-58's steps again before K2 trades** (map §7 item 212). This run read no foreign key and no
foreign authorized key (L4 and L5 PASS). It did read a root login by password, from an address that is not the
capture host's, inside the span the TZ asks it to clear. Whether that login was your own is something the gate cannot
tell: it compares addresses and never prints them (TZ-59a §2 item 6). The TZ makes `exit=4` BLOCKING whoever logged in.

> По-русски: **немедленно удалите ключ `k1-stockholm` в вашем аккаунте Kalshi** — на счёте ваш депозит, и этот ключ
> может им торговать. Затем переустановите Kalshi-хост из панели Vultr и заново выполните шаги TZ-58, прежде чем K2
> начнёт торговать.

Contract §9 limits a BLOCKED report to the fingerprint, the blocker and the evidence. TZ-59a §0.6 requires this report's
§6 to carry the instruction above, first in its verdict. The TZ wins for this task (contract, preamble), so §6 carries it,
first, and the departures follow it.

### What departed from the letter

- §0.0's and §0.1's blocks were copied verbatim into files and run by `bash`: `/root/tz59a-work/bin/ready.sh` and
  `bin/stage.sh`. The first readiness read ran from the session's scratchpad, because the work tree did not exist yet.
  The script was then moved into the work tree. Since then the scratchpad holds only B-RECLAIM-OWN's `reclaim.log`, as §9 has it.
- `R` and `L` were shell functions, not literal command lines. `L`'s remote command was double-quoted with the same
  content as the TZ's single-quoted line.
- §3.6's copy compared the two `sha256sum` listings by writing them to `kh-remote.sums` and `kh-local.sums` in the work
  tree and running `cmp`. Both listings are also printed in the log.
- **An extra print on the Kalshi host.** After `logins`, the 80-line tail showed only `linuxuser` sessions. To read the
  acceptances above them, the Executor ran `grep -v "SESSION linuxuser…" 41-logins.log; grep -c …` there. This is a
  print of a work tree's log by a command the TZ does not name (§2 item 6). It printed only lines the log already
  holds, quoted above, with no address.
- §9's command on the Kalshi host also read `test -e /root/k2-bot-svc`, `test -e /var/lib/k2-bot` and `systemctl
  is-enabled k2-bot.service`, to state what was left.
- G-PRINT, part of §3.6's closing, was run, although the BLOCK path names only §3.6's copy. It covers the logs this
  report quotes.
