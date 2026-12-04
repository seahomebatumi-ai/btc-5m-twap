# TZ-66 — the liquidation guard, its third version, replacing the second on the capture host — REPORT

**Status: G-DEPLOY PASS. `B-DEPLOY END exit=0` at 22:16:05.068 UTC on 2026-12-04. The third version of
`liq-guard.service` is installed, enabled and running on the capture host since 22:01:04 UTC (systemd's
`ActiveEnterTimestamp`), MainPID `565072`, `NRestarts` `0`, ADV-3's frozen file installed beside it at its map §0 hash.
Before it started, its own code proved every request path it uses: G-PROVE PASS, fourteen gates of fourteen. The Boss
answered «да» to «Детали» of his own positions after 654 s, «да» to the four examples after 131 s, and acknowledged the
test alarm in Pushover after 11 s. The second version stopped at 21:47:42.556; from the prove's first wait to its end
the prove itself read the positions and called their stages (§1.10); the third started at 22:01:04.**

- **Every gate before B-DEPLOY passed:**
  - READY `ready=1`.
  - §0.1's script staged five files `created`, then wrote the branch's one `created` and one `replaced the second
    version`, each at §0.1's SHA-256.
  - FINGERPRINT PASS, revision `2026-12-04-a`, 79 of 79 `frozen` rows equal.
  - Host gate H1 to H5. The second version ran, at TZ-55's two hashes, with no `adv3.py`, and its six required
    credentials were `0600`, root's.
  - NUMBER PASS 2 of 2. Refs read 338 lines, and `refs/heads/tz-66-liq-guard-v3` was absent before the push.
  - The branch was pushed at `c7dab1efbb04b673d50f0959367b096b05a107f1`. Its numstat was exactly
    `1876 80 guard/liq-guard.py` and `3323 0 research/tz66-liq-guard-v3.py`. Pull request #62 is open.
  - The checker's `SELFTEST PASS: 141 checks, 141 passed; refused by the hook: 5, each a check's own`.
  - The guard's `SELFTEST PASS: 177 checks`.
  - SCRATCH: nine earlier session directories reclaimed and gone, each `RECLAIM PASS`, `exit=0`, `exit=1`. Two live
    directories untouched besides this session's own.
- **B-DEPLOY, every step PASS** (`60-deploy.log`, §2.6):
  - the host; G-SECOND, the second version installed at TZ-55's two hashes, its unit file equal by `cmp`; G-MEM at
    the first read, `216,915,968` bytes against `100,663,296`; G-STAGE, the third's three files and the second's two,
    every `sha256sum -c` line `OK`;
  - **G-PROVE PASS: 14 gates of 14**:
    - G-CRED: 9 credentials, the dead-man set, side applications 2.
    - G-TIME: `18` ms.
    - G-KEY: `enableReading True`, `ipRestrict True`, every other permission `False`.
    - G-POS: one open position, with a liquidation price and an entry price.
    - G-BRACKET; G-ACCOUNT; G-ORDERS.
    - G-HIST: fills 7, realized PnL rows 173, liquidation orders 0, daily candles 249, ADV-3 loaded at its SHA-256.
    - G-PUSH: the user key and 3 application tokens.
    - G-TG; G-SEE (654 s); G-LOOK (131 s); G-ALARM (11 s); G-HC.
  - **G-INSTALL:** the guard, its unit file and ADV-3's file at §0.1's SHA-256 in `/root/liq-guard-svc/`, the unit
    file equal by `cmp`, `loaded`, `enabled`, `service.log` `-rw-------`;
  - **G-UNIT PASS** at 60 s:
    - systemd: `active`, `running`, `NRestarts=0`, `enabled`, `WatchdogUSec=5min`.
    - the guard: `key_ok True`, `blind False`, `polls_ok 9`, `version 3`, `adv3 True`.
    - the start line `SERVE start: key True, positions read 1`; `service.log` `600`.
  - **G-LIVE PASS** at 900 s:
    - systemd: `active`, `running`, `NRestarts=0`, the same MainPID `565072`.
    - the guard: `key_ok True`, `blind False`, `polls_ok 178`, `polls_err 0`, `disk_faults 0`, `version 3`.
- **The unit after** (§3 step 10, `61-unit-after.log`):
  - systemd: `active`, `running`, `NRestarts=0`, `enabled`, `WatchdogUSec=5min`, `MemoryPeak` `41,598,976` bytes.
  - files: `/root/liq-guard-svc/liq-guard.py`, `adv3.py`, the unit file's copy and
    `/etc/systemd/system/liq-guard.service` at §0.1's SHA-256; `service.log` `-rw-------`.
  - `prove.json`: `"pass": true` with `code_sha256` `2e1627e1…`.
  - `status`: `version 3`, `adv3 True`. `history_done None` is recorded, not judged: the history was still running.
- **G-PRINT** on every log: `G-PRINT PASS: 16 files, 13 values sought - credentials 9, the host's IPv4 addresses 4;
  found 0`. The scan of this report is given to the Boss in the chat (§3 step 12).

The Executor ran every block in the session. The classifier refused nothing, the Boss ran no block, and no second
B-DEPLOY ran. The Executor runs Claude Opus 5.5, the model the TZ names.

---

## 0. Fingerprint

Revision read in `SYSTEM-MAP.md` §0: **`2026-12-04-a`**, equal to the TZ header's. Anchors, map §0 against the TZ
header — all six equal; `A2`, `A4`, `A5` and `A6` re-derived from the files by `fingerprint`:

| anchor | map §0 | TZ header | re-derived |
|---|---|---|---|
| `A1` | `229a944f2d51` | `229a944f2d51` | — |
| `A2` | `6c5089330629` | `6c5089330629` | `6c5089330629` equal |
| `A3` | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` | the same | — |
| `A4` | `6ac6e10aeabc` | `6ac6e10aeabc` | `6ac6e10aeabc` equal |
| `A5` | `0f6c90451cbd` | `0f6c90451cbd` | `0f6c90451cbd` equal |
| `A6` | `729f0bcdbee3` | `729f0bcdbee3` | `729f0bcdbee3` equal |

`C fingerprint 02-fingerprint`, at 21:46:00 UTC on `main` at `d6b9c9bbbf99a678ee50ab46b394ac73affa0bee`:

```
FINGERPRINT PASS: revision 2026-12-04-a; anchors 6 of 6, 4 re-derived; rows 82: frozen 79 of 79 equal, tracked 2, reported 1; the signing page on main equal to TZ-50's Appendix B
```

Every file of the map's §0 table, and the map itself, as `fingerprint` read them (`wc -l`, bytes, SHA-256; the
state the map assigns and the result):

| file | lines | bytes | SHA-256 | state | result |
|---|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,224 | 321,950 | `3667f944e2d34727646724fe19c1bade357e100cbd7a4a1d74e10ecfd56d435d` | reported | — |
| `BTC-EXECUTOR-INSTRUCTIONS.md` | 235 | 11,255 | `6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617` | frozen | equal |
| `research/twap-divergence.py` | 1,135 | 50,928 | `6c50893306292c74160c6c93e983d781225ad9a8cdd4fad725d8972deb31d473` | frozen | equal |
| `research/selftest-twap-divergence.py` | 376 | 16,736 | `ed22e52f6dc52b6f4a81d753e7a3371d12deab8197084dd5fc122c9ee41a094a` | frozen | equal |
| `research/tz02-distribution.py` | 334 | 14,511 | `f2ecd5c935a0d24f3bd5acff8d4eb282f8786dfbc617edb36de106880e294bc4` | tracked | — |
| `research/pfair.py` | 441 | 19,357 | `729f0bcdbee3a6297783827353b7d1dc9aa9755217eaae36fa2cd6515873fb68` | frozen | equal |
| `research/selftest-pfair.py` | 619 | 32,559 | `b4420feb96027fc7aafef49f65388cf5add10e4b7464c9ddb91540584c7a83aa` | frozen | equal |
| `research/tz06-calibration.py` | 577 | 27,138 | `715b4ae0eb0ac1b5f4e2416bbcefceca3e6e82cb0a4472ba64bd74be5aae4e6f` | frozen | equal |
| `research/tz07a-variance-time.py` | 623 | 28,414 | `513e808811e630629b5b0df0a455cb94387b856b6b3e5ea691307c55e832c771` | frozen | equal |
| `research/tz07b-settlement-dispersion.py` | 515 | 24,926 | `424e07344d7401f6531cf1e9aa405edd1f4f82167bfc04169cfeb49dc2a988fc` | frozen | equal |
| `research/tz08a-out-of-sample.py` | 745 | 38,822 | `37001deff180bf2d18df93b2b8828840ca6ce6dc8f63cd797419d6b62dd57e5c` | frozen | equal |
| `research/tz09-disk-inventory.py` | 894 | 41,004 | `b2dabb6a2b196b86fba10517e9767170ee9fcd1639dc1fb946d02f45c9bc49b6` | frozen | equal |
| `research/tz10b-sigma-or-link.py` | 1,224 | 61,018 | `406b6d1145f2a9aa2c23000eb0c5fd92c7aa8d6c2f6651908e68b24f2d77a088` | frozen | equal |
| `research/tz11a-student-link.py` | 1,231 | 64,732 | `0f0525852e07c0dfc732f40e0545efea65e54085064e3d2814925465caf7c839` | frozen | equal |
| `research/tz12-sized-gate.py` | 1,157 | 61,637 | `d2769c201932e2a6153ade06aca9aa6fab99016c4f7eabf5d6363a50f931c999` | frozen | equal |
| `research/tz13-sized-gate-test3.py` | 1,074 | 53,901 | `a67b00c95974614e3c0e486b4d3a1b5109756a6d2a00832a8b9acb49c63fc3fd` | frozen | equal |
| `research/tz14-quote-inventory.py` | 2,124 | 109,972 | `978ee4ff992730101e4b5133694b14942cd8cd750269ba1d26c9f077368c4a02` | frozen | equal |
| `research/tz15-phase2-gate.py` | 1,517 | 73,799 | `66ac0ae0fdd2a4227fd39f1c014f1587a035fbc8e1e0007b5017a1d90dc56aa3` | frozen | equal |
| `research/tz16a-phase2-decisive-gate.py` | 2,198 | 111,192 | `3cae67ee7a2174c244c0f9e8b786b4dac56351f41a54d6c9ece992d85c77a125` | frozen | equal |
| `research/tz17-settlement-chain.py` | 1,102 | 38,622 | `e18834241760fe0bdf23fe1ccfd3fed855b75f56a614825c450964de0d28ca92` | frozen | equal |
| `research/tz18a-chainbook-capture.py` | 1,683 | 69,517 | `e9cb9b478fe40e53c5109f1cc79b1cf9255c75e2ca32221f0df8b116f9579bae` | frozen | equal |
| `research/tz20-capture-under-systemd.py` | 771 | 36,528 | `104c93cee02820e6409777189ecc67ab20e4848f096108791b1ceeda094414a7` | frozen | equal |
| `research/tz21-recorder-memory.py` | 1,284 | 59,009 | `d6d2dc195809f2160fda7856980d8ccfbf0006ba0836943ff789c877f9d5795f` | frozen | equal |
| `research/tz23-maker-m0.py` | 1,184 | 54,885 | `6b3ace2c568129783b849c1edea02177be1adbad679a7a57c7d1dee00a3fe34f` | frozen | equal |
| `research/tz24-nesting-b2.py` | 1,535 | 76,142 | `4e4022e65ecd14ed0df4b8eb583a03a348212a1c5c5b44a1785d8bf2ad943e5b` | frozen | equal |
| `research/tz26-nesting-b3-capture.py` | 2,492 | 118,466 | `caed70d9c388c4d114cf65ade164cde7bb0c2d966e847234ce5a05613e9211ec` | frozen | equal |
| `research/tz27-pairbook-archive.py` | 2,078 | 106,284 | `2cba96bc9d41a46da1f04f4a3dc70aee707a0cc9bb4dc0dfa3c20bb0ad1ce673` | frozen | equal |
| `research/tz28-pairbook-archive-timer.py` | 1,438 | 74,576 | `46a019d65eac961572d3260b5a3a8eaf3c0c173327bb984a3b51f88834ee23e4` | frozen | equal |
| `research/tz29-maker-m0-second-look.py` | 1,225 | 68,959 | `18defff93d08c13ea4638a518c88a3fec5541fcf53fb6827451e727f2204d905` | frozen | equal |
| `research/tz30-nesting-b3-measure.py` | 2,518 | 131,119 | `93dbbf1c4f84553a7bc041387ef92c3c0d8747c384d383b4fcd0b247fcd131ab` | frozen | equal |
| `research/tz31-who-earns.py` | 1,523 | 84,775 | `7073188c8fbaa19568e8c6e4d6379e40ea57cf2a1341ebde0ea6a08f2c544765` | frozen | equal |
| `research/tz32-our-quoting.py` | 2,576 | 138,209 | `6ec367e6ed995b315063d2d808dd6a3995878011afd76abfbb7b106b645a9c61` | frozen | equal |
| `research/tz33-reward-book-capture.py` | 3,542 | 175,160 | `a276bbb9cce7c09b06a774f2decff9d19085fd75b70a9f595d06f40faa19e670` | frozen | equal |
| `research/tz34-rewardbook-archive-timer.py` | 1,791 | 99,388 | `1d8aa514f6d3509f709b3349fba5b603fc80ecafc11e3f4a5d03a2e853539f72` | frozen | equal |
| `research/tz35-advisor-deploy.py` | 802 | 42,049 | `d50787db5113c3f748806a60a3e71211b665cb5235296e43d0e9a747a529e6f5` | frozen | equal |
| `research/tz36-advisor-trust.py` | 582 | 32,925 | `a0fb9d53afe435d37354862eb8fd299256bf551fdbdb25a5c828d2cc7376d4f5` | frozen | equal |
| `research/tz37-capital-allocation.py` | 808 | 51,269 | `eec1f30b971ed1d6db31e27eb0c321276c1b107a1654e013996d023b1a6a04eb` | frozen | equal |
| `research/tz38-adv3-pit-validation.py` | 1,782 | 90,181 | `579474b65329662f7bed735994381241a928a2c65a726cec3f933dc7afd4427b` | frozen | equal |
| `research/tz39-advisor-checks.py` | 1,139 | 73,892 | `18294b0916d77b226083a18f9521f06e2fddb423bbc947a2e1100fd42b2980f3` | frozen | equal |
| `research/tz40-advisor-strong.py` | 1,436 | 95,474 | `4403b27185f7e9aaa090dedfca457af6c4f70b6b020f0d2fcd9f9fbb96b6054b` | frozen | equal |
| `research/tz42-advisor-registry.py` | 2,088 | 134,077 | `b6c45490b2f86f5c4678c645041ef1556b1199a6bc814470de904aedf7f5105f` | frozen | equal |
| `research/tz43-l0-our-quote.py` | 3,056 | 152,905 | `48c3550b3f9a990fa8bc43ad8464b181ec2eb0a086b3b6f3a0ceed52da4a30cf` | frozen | equal |
| `research/tz44-l0-inputs-release.py` | 1,616 | 90,703 | `0b78807d9c5dec087138b0c9a329cb8c976157ab5c8a3fd4deee7cb31e89e190` | frozen | equal |
| `research/tz45-l0-rule-w.py` | 4,299 | 233,655 | `4720e78573e54b1325dd24af7c30e0de59bfb4c1879d309a23fa6bab6b32d2d4` | frozen | equal |
| `research/tz46-capture-room.py` | 1,644 | 88,254 | `363b269c462d14da1656feb7bad92fec43adb1593209131fe5ca6e5c9f6755f6` | frozen | equal |
| `research/tz49-live-host.py` | 2,127 | 113,254 | `efcc5ead077b396fe18d243f3c65fa9824baca56e6db5312058971e0dfe6049b` | frozen | equal |
| `research/tz53-l1-account.py` | 3,324 | 188,378 | `e4b72d0e285f1d8736a056012d3c9056f7f103e8e899742e10e488932c910c94` | frozen | equal |
| `research/tz54-liq-guard.py` | 3,323 | 188,349 | `fd8f8c21d3dc5c36655a6948ce593a03d06ca8f783955ea7d18df5a57ea0e4bf` | frozen | equal |
| `research/tz55-liq-guard-v2.py` | 3,323 | 188,383 | `1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35` | frozen | equal |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` | frozen | equal |
| `research/tz57-k0-poly-second-look.py` | 751 | 40,826 | `8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942` | frozen | equal |
| `research/tz58-kalshi-host.py` | 2,359 | 118,906 | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` | frozen | equal |
| `research/tz59-k2-unit.py` | 537 | 25,600 | `e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4` | frozen | equal |
| `research/tz62-km0-maker.py` | 895 | 50,054 | `2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72` | frozen | equal |
| `research/tz63a-k2-balance.py` | 793 | 40,440 | `6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3` | frozen | equal |
| `docs/l1-sign.html` | 218 | 11,846 | `f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528` | frozen | equal |
| `research/recorder/recorder.py` | 651 | 27,821 | `0f6c90451cbd56c808392048e8c4e69ac177fc0237cadaefd4ab8bf579d252f7` | frozen | equal |
| `research/recorder/config.py` | 112 | 4,773 | `8111dfe473ee694fbe295cabd5fb47a8c9e56ac032ffebf42fd0167964e6181d` | frozen | equal |
| `research/recorder/manifest.py` | 254 | 10,002 | `79c99010a1c3e035a982a8c64dcf92afaf3ec956e3c3c4a2d354345dedb14045` | frozen | equal |
| `research/recorder/analyze.py` | 813 | 34,705 | `eb595cad79b089eea594d840d9d2f892ae857279a58e9f3d4a5036174aeff20d` | frozen | equal |
| `research/recorder/probe.py` | 227 | 9,324 | `50b8c269f671c09652a34a5acf3e1af1b398fb811b4d8afe704192c79e3a41c2` | frozen | equal |
| `research/recorder/selftest.py` | 573 | 30,591 | `c3d9d75d55c1c8a5035b95cd86a35983d9be0fa46a80c582589bafcc0e0a9a90` | frozen | equal |
| `deploy/systemd/btc-recorder.service` | 23 | 707 | `3cd713fb0cca21851075820f631b64aee5f4f5808a4881c69749e253d42788a1` | frozen | equal |
| `deploy/systemd/btc-chainbook.service` | 22 | 724 | `a7b042fee8f87d41da9937e46d4fb5bbb3424e17972bf1c3a71de1ebbd42bfb2` | frozen | equal |
| `deploy/systemd/btc-pairbook.service` | 22 | 761 | `ba02fe4175b961c387ea8066eb084704e69efc7fd0a48d8f623a0198334f8dd8` | frozen | equal |
| `deploy/systemd/btc-pairbook-archive.service` | 17 | 794 | `2e7fd45382af3da3b2ec29ced8d69870ef3d4481da4c6f327b90fc6cb5af78e7` | frozen | equal |
| `deploy/systemd/btc-pairbook-archive.timer` | 13 | 417 | `07581f4f331fbf9d2a1113cac42a2872d65ac69a872991bff7d2bda235eac913` | frozen | equal |
| `deploy/systemd/btc-rewardbook.service` | 23 | 817 | `7691720c7b2261a606af54bfa20b5068b89455ea54512c55dde861d6d8063bec` | frozen | equal |
| `deploy/systemd/btc-rewardbook-archive.service` | 17 | 810 | `a9abb1f092b3fb8359d37ea88df00dca8557d0f0482d04c12f0fbdd32601e33f` | frozen | equal |
| `deploy/systemd/btc-rewardbook-archive.timer` | 12 | 435 | `7b0804285af6987340838bd59573897d013cf97edc5d4132cda7f3f9ba3e3824` | frozen | equal |
| `deploy/systemd/adv3-bot.service` | 27 | 863 | `82acd8e44a6e35c4e572f35197ab9861d231b0c647979e8d9dff2105bf5f7e66` | frozen | equal |
| `deploy/systemd/l1-bot.service` | 29 | 1,014 | `a6305d0e7a220ea88f5a4d2be612cac35f3dbe527d7c3b7ed12fd7c47f956266` | frozen | equal |
| `engine/l1-bot.py` | 3,656 | 188,968 | `98851b3c0df447ed7c846edfbf18b9ea1611d12228a4d9a3c1fda3b4f22da214` | frozen | equal |
| `deploy/systemd/liq-guard.service` | 30 | 1,086 | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` | frozen | equal |
| `guard/liq-guard.py` | 2,772 | 148,628 | `6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a` | frozen | equal |
| `deploy/systemd/k2-bot.service` | 30 | 1,082 | `d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222` | frozen | equal |
| `engine/k2-bot.py` | 3,012 | 160,168 | `bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906` | frozen | equal |
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` | frozen | equal |
| `advisor/adv3.py` | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` | frozen | equal |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` | frozen | equal |
| `advisor/selftest-adv3.py` | 256 | 19,111 | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` | frozen | equal |
| `.gitignore` | 5 | 252 | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` | tracked | — |

---

## 1. Input

| input | lines | bytes | SHA-256 | read by |
|---|---|---|---|---|
| `CryptoTZ/TZ-66-liq-guard-v3.md` | 5,122 | 344,808 | `0e907bfb9c9e95f99ebaccf37cef71a863db032b635b0fb6b987e542f1a16c4f` | §0.1's script (Appendices A and B by their fences) and in full |
| `SYSTEM-MAP.md`, revision `2026-12-04-a` | 1,224 | 321,950 | `3667f944e2d34727646724fe19c1bade357e100cbd7a4a1d74e10ecfd56d435d` | §0 and every section, row and item the TZ header names |
| `BTC-EXECUTOR-INSTRUCTIONS.md` | 235 | 11,255 | `6ac6e10aeabc3bf83926c509e6d5f868998918f34e32e7e3882e95aad83e2617` | in full |
| `research/tz55-liq-guard-v2.py` on `main` — the checker's base | 3,323 | 188,383 | `1f7e9e8393ec3efda564a2ee0ff8356228f1ab2e435acad5f6f4729a9870bf35` | `git show`, asserted by §0.1's script |
| `deploy/systemd/liq-guard.service` on `main` | 30 | 1,086 | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` | `git show`, asserted |
| `advisor/adv3.py` on `main` | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` | `git show`, asserted |
| `guard/liq-guard.py` on `main` — the second version | 2,772 | 148,628 | `6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a` | replaced on the branch, asserted by §0.1's script |

**Staged and written by this run** (§0.1, `01-stage.log` and `10-worktree.log`):

| file | lines | bytes | SHA-256 |
|---|---|---|---|
| `research/tz66-liq-guard-v3.py` — the checker | 3,323 | 188,377 | `9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681` |
| `guard/liq-guard.py` — the third version | 4,568 | 257,328 | `2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a` |
| `deploy/systemd/liq-guard.service` — unchanged | 30 | 1,086 | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` |
| `advisor/adv3.py` — unchanged | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
| `b-deploy.sh` — Appendix B, never committed | 148 | 8,843 | `1440541a1687c759208d453223a012f6943f032166b907b35a3404231135aa4c` |

**Nothing was re-collected.** The run read Binance, Pushover, Telegram and healthchecks.io only through the guard's own
modes, within the TZ's written authorization: its `prove` from the stage, then `serve` under the unit. It placed no
order and changed no setting. No mode the Executor ran printed a symbol, price, size, margin or result of the Boss's
positions, and none is in this report.

---

## 2. Measurements

### 2.1 The readiness and the host gate — `00-ready.log` and `03-host-gate.log`, whole but the counted address

The readiness read in the session before the work tree existed, at 21:45:47 UTC: `ready=1: 8797773824 bytes free on
/var/lib, 7450000000 needed; MemAvailable 216305664, 100663296 needed; at 1796420747 2026-12-04T21:45:47Z`. Then
`mkdir /root/tz66-work /root/tz66-work/logs` printed `exit=0`, and the read was taken again into `00-ready.log`:

`00-ready.log`:

```
ready=1: 8797708288 bytes free on /var/lib, 7450000000 needed; MemAvailable 200491008, 100663296 needed; at 1796420750 2026-12-04T21:45:50Z
```

`03-host-gate.log` follows. Its line `global IPv4 addresses: N` is left out here, as §8 says; the count was at least
one, so H5 holds:

`03-host-gate.log`:

```
Fri Dec  4 09:46:06 PM UTC 2026
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     169332 kB
SwapTotal:       3174396 kB
SwapFree:        2528372 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8796790784
/var/lib/btc-recorder/btc-updown-5m/1794396600/manifest.json
8
3.12.3
MainPID=441254
NRestarts=0
Id=btc-recorder.service
LoadState=loaded
ActiveState=active
SubState=running
UnitFileState=enabled

MainPID=441351
NRestarts=0
Id=btc-rewardbook.service
LoadState=loaded
ActiveState=active
SubState=running
UnitFileState=enabled

Id=btc-rewardbook-archive.timer
LoadState=loaded
ActiveState=active
SubState=waiting
UnitFileState=enabled

MainPID=441261
NRestarts=0
Id=adv3-bot.service
LoadState=loaded
ActiveState=active
SubState=running
UnitFileState=enabled

MainPID=441324
NRestarts=0
Id=liq-guard.service
LoadState=loaded
ActiveState=active
SubState=running
UnitFileState=enabled
6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a  /root/liq-guard-svc/liq-guard.py
11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157  /root/liq-guard-svc/liq-guard.service
11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157  /etc/systemd/system/liq-guard.service
/etc/liq-guard:
total 52
drwx------   2 root root  4096 Nov 22 09:42 .
drwxr-xr-x 131 root root 12288 Dec  4 06:37 ..
-rw-------   1 root root    65 Nov 21 18:15 binance-key
-rw-------   1 root root    65 Nov 21 18:16 binance-secret
-rw-------   1 root root    57 Nov 21 20:32 hc-url
-rw-------   1 root root    31 Nov 22 09:41 pushover-long
-rw-------   1 root root    31 Nov 22 09:42 pushover-short
-rw-------   1 root root    31 Nov 21 18:17 pushover-token
-rw-------   1 root root    31 Nov 21 18:17 pushover-user
-rw-------   1 root root    10 Nov 21 18:27 tg-chat
-rw-------   1 root root    47 Nov 21 18:17 tg-token

/root/liq-guard-svc:
total 160
drwx------  2 root root   4096 Nov 22 10:01 .
drwx------ 33 root root   4096 Dec  4 21:45 ..
-rw-------  1 root root 148628 Nov 22 10:01 liq-guard.py
-rw-------  1 root root   1086 Nov 22 10:01 liq-guard.service

/var/lib/liq-guard:
total 28
drwx------  3 root root 4096 Dec  4 21:45 .
drwxr-xr-x 66 root root 4096 Dec  2 22:04 ..
drwx------  2 root root 4096 Dec  4 00:03 journal
-rw-------  1 root root  128 Dec  4 21:45 memory.json
-rw-------  1 root root 1633 Nov 22 10:01 prove.json
-rw-------  1 root root  412 Dec  4 06:37 service.log
-rw-------  1 root root  507 Dec  4 21:45 state.json
STATUS at 2026-12-04T21:45:55Z; started 2026-12-04T06:37:12Z; last_ok 2026-12-04T21:45:54Z; polls_ok 10906; polls_err 0; positions 1; with_liquidation 1; watched 0; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-04T18:37:14Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 441324
STATUS journal files 14; events in the last two: {'acknowledged': 1, 'command': 4, 'engaged': 1, 'engaged_end': 1, 'error': 8, 'heartbeat': 2, 'key': 9, 'level': 5, 'margin_added': 3, 'pushed': 7, 'record': 1, 'start': 1, 'stop': 1, 'tick': 274}
/usr/sbin/ip
/usr/bin/df
/usr/bin/systemd-run
/usr/bin/install
/usr/bin/cmp
/usr/bin/sha256sum
/usr/bin/stat
```

The host gate was read by the Executor against §0.3's literals, by eye:

- **H1:** one path.
- **H2:** `/dev/vda2`, `31612203008`, and `grep -c` printed `8`.
- **H3:** `3.12.3`.
- **H4:** `liq-guard.service` was `loaded`, `enabled` and `active`. The guard's hash was `6b851f3f…`, and both unit
  files were `11bff792…`. `/root/liq-guard-svc` held no `adv3.py`. The six required credentials were each `0600`,
  root's.
- **H5:** at least one global IPv4 address, and the seven commands found.

Recorded, not judged:

- the other units: the recorder, the reward book, its archive's timer and the advisor `active`, each service
  `NRestarts=0`;
- the optional credentials: `hc-url`, `pushover-long` and `pushover-short` present;
- `status`: `dead_man True`.

### 2.2 The stage, the number and the refs — `01-stage.log` and `04-number.log`, whole

`01-stage.log`:

```
/root/tz66-work/stage/research/tz66-liq-guard-v3.py 3323 188377 9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681 created
/root/tz66-work/stage/guard/liq-guard.py 4568 257328 2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a created
/root/tz66-work/stage/deploy/systemd/liq-guard.service 30 1086 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 created
/root/tz66-work/stage/advisor/adv3.py 895 51834 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 created
/root/tz66-work/stage/b-deploy.sh 148 8843 1440541a1687c759208d453223a012f6943f032166b907b35a3404231135aa4c created
exit=0
```

`04-number.log`:

```
2026-12-04T21:46:12.086881945Z
fetch exit=0
2026-12-04T21:46:12.561673786Z
[2026-12-04T21:46:12Z] origin/main d6b9c9bbbf99a678ee50ab46b394ac73affa0bee: 151 paths under CryptoTZ/ and CryptoReports/; of the number TZ-66-: ['CryptoTZ/TZ-66-liq-guard-v3.md'] and []
[2026-12-04T21:46:12Z] NUMBER PASS - 2 of 2
[2026-12-04T21:46:12Z] peak memory of this run: 35024896 bytes
[2026-12-04T21:46:12Z] refused by the hook: 0; lookups 0, requests 0
exit=0
2026-12-04T21:46:12.709840475Z
[2026-12-04T21:46:13Z] REF d6b9c9bbbf99a678ee50ab46b394ac73affa0bee	HEAD
[2026-12-04T21:46:13Z] REF d6b9c9bbbf99a678ee50ab46b394ac73affa0bee	refs/heads/main
[2026-12-04T21:46:13Z] REFS HEAD                                     1
[2026-12-04T21:46:13Z] REFS refs/heads/main                          1
[2026-12-04T21:46:13Z] REFS refs/heads/tz-*                          37
[2026-12-04T21:46:13Z] REFS refs/pull/*/head                         60
[2026-12-04T21:46:13Z] REFS refs/tags/pairbook-streams-*             59
[2026-12-04T21:46:13Z] REFS refs/tags/rewardbook-streams-*           170
[2026-12-04T21:46:13Z] REFS refs/tags/tz-01a-dataset                 1
[2026-12-04T21:46:13Z] REFS refs/tags/tz-01a-dataset^{}              1
[2026-12-04T21:46:13Z] REFS refs/tags/tz-27-pairbook-streams         1
[2026-12-04T21:46:13Z] REFS refs/tags/tz-27-pairbook-streams^{}      1
[2026-12-04T21:46:13Z] REFS refs/tags/tz-44-l0-inputs                1
[2026-12-04T21:46:13Z] REFS refs/tags/tz-45-l0-rule-w-inputs         1
[2026-12-04T21:46:13Z] REFS refs/tags/tz-56a-k0-inputs               1
[2026-12-04T21:46:13Z] REFS refs/tags/tz-57-k0-poly-inputs           1
[2026-12-04T21:46:13Z] REFS refs/tags/tz-62-km0-inputs               1
[2026-12-04T21:46:13Z] REFS refs/tags/tz-63a-k2-records              1
[2026-12-04T21:46:13Z] REFS 338 lines; refs/heads/tz-66-liq-guard-v3 absent
[2026-12-04T21:46:13Z] peak memory of this run: 35139584 bytes
[2026-12-04T21:46:13Z] refused by the hook: 0; lookups 0, requests 0
exit=0
```

### 2.3 The branch — `10-worktree.log`, `11-push.log` and `12-pr.log`, whole

`10-worktree.log`:

```
2026-12-04T21:46:17.002402550Z
Preparing worktree (new branch 'tz-66-liq-guard-v3')
branch 'tz-66-liq-guard-v3' set up to track 'origin/main'.
HEAD is now at d6b9c9b Add files via upload
exit=0
2026-12-04T21:46:17.213676957Z
/root/tz66-work/wt/research/tz66-liq-guard-v3.py 3323 188377 9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681 created
/root/tz66-work/wt/guard/liq-guard.py 4568 257328 2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a replaced the second version
exit=0
```

`11-push.log`:

```
2026-12-04T21:46:21.408218157Z
commit exit=0
remote: 
remote: Create a pull request for 'tz-66-liq-guard-v3' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-66-liq-guard-v3        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-66-liq-guard-v3 -> tz-66-liq-guard-v3
branch 'tz-66-liq-guard-v3' set up to track 'origin/tz-66-liq-guard-v3'.
push exit=0
2026-12-04T21:46:26.223746494Z
c7dab1efbb04b673d50f0959367b096b05a107f1	refs/heads/tz-66-liq-guard-v3
c7dab1efbb04b673d50f0959367b096b05a107f1
1876	80	guard/liq-guard.py
3323	0	research/tz66-liq-guard-v3.py
exit=0
```

`12-pr.log`:

```
2026-12-04T21:46:34.874017770Z
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/62
exit=0
```

### 2.4 The self-tests — `20-checker-selftest.log`'s last lines and `21-guard-selftest.log`, whole

`20-checker-selftest.log`, its last 8 lines of 206:

```
[2026-12-04T21:46:41Z] MemAvailable read 1: 2 bytes, floor 1
[2026-12-04T21:46:41Z] available on /: 5 bytes, floor 6
[2026-12-04T21:46:41Z] ok   the floors: a disk under its floor BLOCKS
[2026-12-04T21:46:41Z] ok   the temporary tree removed
[2026-12-04T21:46:41Z] SELFTEST PASS: 141 checks, 141 passed; refused by the hook: 5, each a check's own
[2026-12-04T21:46:41Z] peak memory of this run: 36073472 bytes
[2026-12-04T21:46:41Z] refused by the hook: 5; lookups 0, requests 18
exit=0
```

`21-guard-selftest.log`:

```
2026-12-04T21:46:41.669432113Z
FIND-CHAT updates 1, private chats that sent /start: 1, pinned
G-CRED PASS - 7 credentials of their form, 0600, root's; the dead-man not set; side applications 1
G-TIME PASS - Binance's clock less this host's: 0 ms
G-KEY PASS - enableFixApiTrade False, enableFixReadOnly True, enableFutures False, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False
G-POS PASS - /fapi/v3/positionRisk served; open positions 2, with a liquidation price 1, with an entry price 2
G-BRACKET PASS - leverage brackets of one held symbol: 2
G-ACCOUNT PASS - the account's totals served and parsed
G-ORDERS PASS - open algo and plain orders served; stop and take-profit orders read 0
G-HIST PASS - one symbol's fills of 7 days 0, realized PnL rows 0, liquidation orders 0, daily candles 250; ADV-3 loaded at its SHA-256 and its state read
G-PUSH PASS - the user key and 2 application tokens validated
G-TG PASS - getMe and one message to the pinned chat
G-SEE PASS - the Boss answered yes to «Детали» of 2 positions in 1 messages after 0 s
G-LOOK PASS - four examples, two through 1 side applications; the Boss answered yes after 0 s
G-ALARM PASS - acknowledged after 10 s
G-HC PASS - not set - no ping
PROVE PASS: 14 gates of 14 passed; requests {'api.binance.com': 1, 'api.pushover.net': 6, 'api.telegram.org': 16, 'fapi.binance.com': 17}
G-CRED PASS - 8 credentials of their form, 0600, root's; the dead-man set; side applications 1
G-TIME PASS - Binance's clock less this host's: 0 ms
G-KEY PASS - enableFixApiTrade False, enableFixReadOnly True, enableFutures False, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False
G-POS PASS - /fapi/v3/positionRisk served; open positions 2, with a liquidation price 1, with an entry price 2
G-BRACKET PASS - leverage brackets of one held symbol: 2
G-ACCOUNT PASS - the account's totals served and parsed
G-ORDERS PASS - open algo and plain orders served; stop and take-profit orders read 0
G-HIST PASS - one symbol's fills of 7 days 0, realized PnL rows 0, liquidation orders 0, daily candles 250; ADV-3 loaded at its SHA-256 and its state read
G-PUSH PASS - the user key and 2 application tokens validated
G-TG PASS - getMe and one message to the pinned chat
G-SEE PASS - the Boss answered yes to «Детали» of 2 positions in 1 messages after 0 s
G-LOOK PASS - four examples, two through 1 side applications; the Boss answered yes after 0 s
G-ALARM PASS - acknowledged after 10 s
G-HC PASS - the dead-man's ping answered OK
PROVE PASS: 14 gates of 14 passed; requests {'api.binance.com': 2, 'api.pushover.net': 12, 'api.telegram.org': 30, 'fapi.binance.com': 34, 'hc-ping.com': 3}
G-CRED PASS - 8 credentials of their form, 0600, root's; the dead-man set; side applications 1
G-TIME PASS - Binance's clock less this host's: 0 ms
G-KEY PASS - enableFixApiTrade False, enableFixReadOnly True, enableFutures False, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False
G-POS PASS - /fapi/v3/positionRisk served; open positions 2, with a liquidation price 1, with an entry price 2
G-BRACKET PASS - leverage brackets of one held symbol: 2
G-ACCOUNT PASS - the account's totals served and parsed
G-ORDERS PASS - open algo and plain orders served; stop and take-profit orders read 0
G-HIST PASS - one symbol's fills of 7 days 0, realized PnL rows 0, liquidation orders 0, daily candles 250; ADV-3 loaded at its SHA-256 and its state read
G-PUSH PASS - the user key and 2 application tokens validated
G-TG PASS - getMe and one message to the pinned chat
G-SEE FAIL - the Boss answered no
PROVE FAIL: 10 gates of 11 passed; requests {'api.binance.com': 3, 'api.pushover.net': 14, 'api.telegram.org': 36, 'fapi.binance.com': 48, 'hc-ping.com': 5}
G-CRED PASS - 8 credentials of their form, 0600, root's; the dead-man set; side applications 1
G-TIME PASS - Binance's clock less this host's: 0 ms
G-KEY PASS - enableFixApiTrade False, enableFixReadOnly True, enableFutures False, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False
G-POS PASS - /fapi/v3/positionRisk served; open positions 2, with a liquidation price 1, with an entry price 2
G-BRACKET PASS - leverage brackets of one held symbol: 2
G-ACCOUNT PASS - the account's totals served and parsed
G-ORDERS PASS - open algo and plain orders served; stop and take-profit orders read 0
G-HIST PASS - one symbol's fills of 7 days 0, realized PnL rows 0, liquidation orders 0, daily candles 250; ADV-3 loaded at its SHA-256 and its state read
G-PUSH PASS - the user key and 2 application tokens validated
G-TG PASS - getMe and one message to the pinned chat
G-SEE PASS - the Boss answered yes to «Детали» of 2 positions in 1 messages after 0 s
G-LOOK FAIL - the Boss answered no
PROVE FAIL: 11 gates of 12 passed; requests {'api.binance.com': 4, 'api.pushover.net': 18, 'api.telegram.org': 48, 'fapi.binance.com': 63, 'hc-ping.com': 7}
G-CRED PASS - 8 credentials of their form, 0600, root's; the dead-man set; side applications 1
G-TIME PASS - Binance's clock less this host's: 0 ms
G-KEY PASS - enableFixApiTrade False, enableFixReadOnly True, enableFutures False, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False
G-POS PASS - /fapi/v3/positionRisk served; open positions 2, with a liquidation price 1, with an entry price 2
G-BRACKET PASS - leverage brackets of one held symbol: 2
G-ACCOUNT PASS - the account's totals served and parsed
G-ORDERS PASS - open algo and plain orders served; stop and take-profit orders read 0
G-HIST PASS - one symbol's fills of 7 days 0, realized PnL rows 0, liquidation orders 0, daily candles 250; ADV-3 loaded at its SHA-256 and its state read
G-PUSH PASS - the user key and 2 application tokens validated
G-TG PASS - getMe and one message to the pinned chat
G-SEE PASS - the Boss answered yes to «Детали» of 2 positions in 1 messages after 0 s
G-LOOK PASS - four examples, two through 1 side applications; the Boss answered yes after 0 s
G-ALARM PASS - acknowledged after 10 s
G-HC PASS - the dead-man's ping answered OK
PROVE PASS: 14 gates of 14 passed; requests {'api.binance.com': 5, 'api.pushover.net': 24, 'api.telegram.org': 62, 'fapi.binance.com': 80, 'hc-ping.com': 10}
G-CRED PASS - 8 credentials of their form, 0600, root's; the dead-man set; side applications 1
G-TIME PASS - Binance's clock less this host's: 0 ms
G-KEY FAIL - enableFixApiTrade False, enableFixReadOnly True, enableFutures True, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False; refused: enableFutures true
G-POS PASS - /fapi/v3/positionRisk served; open positions 2, with a liquidation price 1, with an entry price 2
G-BRACKET PASS - leverage brackets of one held symbol: 2
G-ACCOUNT PASS - the account's totals served and parsed
G-ORDERS PASS - open algo and plain orders served; stop and take-profit orders read 0
G-HIST PASS - one symbol's fills of 7 days 0, realized PnL rows 0, liquidation orders 0, daily candles 250; ADV-3 loaded at its SHA-256 and its state read
G-PUSH PASS - the user key and 2 application tokens validated
G-TG PASS - getMe and one message to the pinned chat
PROVE FAIL: 9 gates of 10 passed; requests {'api.binance.com': 6, 'api.pushover.net': 26, 'api.telegram.org': 64, 'fapi.binance.com': 90, 'hc-ping.com': 10}
SCAN /tmp/liq-guard-selftest-42dptpzv/clean.log: 60 bytes, nothing found
G-PRINT PASS: 1 files, 9 values sought - credentials 8, the host's IPv4 addresses 1; found 0
SCAN /tmp/liq-guard-selftest-42dptpzv/clean.log: 60 bytes, nothing found
SCAN /tmp/liq-guard-selftest-42dptpzv/dirty.log: 69 bytes, host-ipv4-1 1, pushover-token 1, tg-chat 1
G-PRINT FAIL: 2 files, 9 values sought - credentials 8, the host's IPv4 addresses 1; found 3
G-CRED PASS - 8 credentials of their form, 0600, root's; the dead-man set; side applications 1
G-TIME PASS - Binance's clock less this host's: 0 ms
G-KEY PASS - enableFixApiTrade False, enableFixReadOnly True, enableFutures False, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False
G-POS PASS - /fapi/v3/positionRisk served; open positions 1, with a liquidation price 1, with an entry price 1
G-BRACKET PASS - leverage brackets of one held symbol: 2
G-ACCOUNT PASS - the account's totals served and parsed
G-ORDERS PASS - open algo and plain orders served; stop and take-profit orders read 0
G-HIST PASS - one symbol's fills of 7 days 0, realized PnL rows 0, liquidation orders 0, daily candles 250; ADV-3 loaded at its SHA-256 and its state read
G-PUSH PASS - the user key and 2 application tokens validated
G-TG PASS - getMe and one message to the pinned chat
G-SEE PASS - the Boss answered yes to «Детали» of 1 positions in 1 messages after 0 s
G-LOOK PASS - four examples, two through 1 side applications; the Boss answered yes after 0 s
G-ALARM PASS - acknowledged after 10 s
G-HC PASS - the dead-man's ping answered OK
PROVE PASS: 14 gates of 14 passed; requests {'api.binance.com': 10, 'api.pushover.net': 64, 'api.telegram.org': 333, 'fapi.binance.com': 272, 'hc-ping.com': 24}
SELFTEST PASS: 177 checks
exit=0
```

### 2.5 The scratch — `22-scratch.log` and `23-reclaim-scratch.log`, whole

`22-scratch.log`:

```
2026-12-04T21:46:47.375778582Z
[2026-12-04T21:46:47Z] running 488577 started 2026-12-04T12:36:09Z claude
[2026-12-04T21:46:47Z] running 488587 started 2026-12-04T12:36:12Z claude
[2026-12-04T21:46:47Z] running 488636 started 2026-12-04T12:36:14Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-04T21:46:47Z] running 488645 started 2026-12-04T12:36:14Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-04T21:46:47Z] running 562170 started 2026-12-04T21:44:59Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-04T21:46:47Z] 0b90977e-a827-5a86-9881-f15321ef312f born 2026-12-01T09:02:30Z: earlier
[2026-12-04T21:46:47Z] 1d468f06-ba97-5f4c-a235-c6798a408ef6 born 2026-11-29T09:57:49Z: earlier
[2026-12-04T21:46:47Z] 26a41572-db65-44da-9260-203a7915d51b born 2026-12-04T12:34:59Z: earlier
[2026-12-04T21:46:47Z] 49807fda-8f66-4ea5-a169-3f25004a85a5 born 2026-12-04T21:44:59Z: live, process [562170]
[2026-12-04T21:46:47Z] 81c49ec4-d92f-499c-9016-cdca4b604f91 born 2026-12-04T12:36:15Z: live, process [488577, 488587, 488636, 488645]
[2026-12-04T21:46:47Z] b43e93a0-a62f-4ea0-aeb5-598981f884af born 2026-12-01T09:02:30Z: earlier
[2026-12-04T21:46:47Z] c3a7bba5-a103-5090-bf22-a2cd640cba7e born 2026-11-30T11:55:52Z: earlier
[2026-12-04T21:46:47Z] c5acf647-1c5d-4fae-8cd6-d8b8cd4be6c3 born 2026-11-30T11:55:52Z: earlier
[2026-12-04T21:46:47Z] d5790b82-94a6-43ed-83f0-8f02c1555750 born 2026-11-29T09:57:49Z: earlier
[2026-12-04T21:46:47Z] e73dad0f-3e17-46b2-88e4-a61d30c80b70 born 2026-12-04T12:22:38Z: earlier
[2026-12-04T21:46:47Z] e79e4691-c178-541c-b7da-f4c99c402277 born 2026-12-04T12:34:59Z: earlier
[2026-12-04T21:46:47Z] peak memory of this run: 35270656 bytes
[2026-12-04T21:46:47Z] refused by the hook: 0; lookups 0, requests 0
exit=0
```

`23-reclaim-scratch.log`:

```
2026-12-04T21:46:56.985434458Z
[2026-12-04T21:46:57Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/0b90977e-a827-5a86-9881-f15321ef312f, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-04T21:46:57Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3247 -> 3247 files
[2026-12-04T21:46:57Z] peak memory of this run: 35401728 bytes
[2026-12-04T21:46:57Z] refused by the hook: 0; lookups 0, requests 0
reclaim exit=0
exit=0
exit=1
2026-12-04T21:47:12.105350393Z
[2026-12-04T21:47:12Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/1d468f06-ba97-5f4c-a235-c6798a408ef6, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-04T21:47:12Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3247 -> 3247 files
[2026-12-04T21:47:12Z] peak memory of this run: 35532800 bytes
[2026-12-04T21:47:12Z] refused by the hook: 0; lookups 0, requests 0
reclaim exit=0
exit=0
exit=1
2026-12-04T21:47:12.282710195Z
[2026-12-04T21:47:12Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/26a41572-db65-44da-9260-203a7915d51b, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-04T21:47:12Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3247 -> 3247 files
[2026-12-04T21:47:12Z] peak memory of this run: 35553280 bytes
[2026-12-04T21:47:12Z] refused by the hook: 0; lookups 0, requests 0
reclaim exit=0
exit=0
exit=1
2026-12-04T21:47:12.414166903Z
[2026-12-04T21:47:12Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/b43e93a0-a62f-4ea0-aeb5-598981f884af, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-04T21:47:12Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3247 -> 3247 files
[2026-12-04T21:47:12Z] peak memory of this run: 35418112 bytes
[2026-12-04T21:47:12Z] refused by the hook: 0; lookups 0, requests 0
reclaim exit=0
exit=0
exit=1
2026-12-04T21:47:12.547643587Z
[2026-12-04T21:47:12Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/c3a7bba5-a103-5090-bf22-a2cd640cba7e, an earlier session's directory of 8 files: nothing of it is kept
[2026-12-04T21:47:12Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3247 -> 3247 files
[2026-12-04T21:47:12Z] peak memory of this run: 35549184 bytes
[2026-12-04T21:47:12Z] refused by the hook: 0; lookups 0, requests 0
reclaim exit=0
exit=0
exit=1
2026-12-04T21:47:21.681186469Z
[2026-12-04T21:47:21Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/c5acf647-1c5d-4fae-8cd6-d8b8cd4be6c3, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-04T21:47:21Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3247 -> 3247 files
[2026-12-04T21:47:21Z] peak memory of this run: 35549184 bytes
[2026-12-04T21:47:21Z] refused by the hook: 0; lookups 0, requests 0
reclaim exit=0
exit=0
exit=1
2026-12-04T21:47:21.819024543Z
[2026-12-04T21:47:21Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/d5790b82-94a6-43ed-83f0-8f02c1555750, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-04T21:47:21Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3247 -> 3247 files
[2026-12-04T21:47:21Z] peak memory of this run: 35401728 bytes
[2026-12-04T21:47:21Z] refused by the hook: 0; lookups 0, requests 0
reclaim exit=0
exit=0
exit=1
2026-12-04T21:47:21.952219648Z
[2026-12-04T21:47:22Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/e73dad0f-3e17-46b2-88e4-a61d30c80b70, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-04T21:47:22Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3247 -> 3247 files
[2026-12-04T21:47:22Z] peak memory of this run: 35532800 bytes
[2026-12-04T21:47:22Z] refused by the hook: 0; lookups 0, requests 0
reclaim exit=0
exit=0
exit=1
2026-12-04T21:47:22.084689931Z
[2026-12-04T21:47:22Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/e79e4691-c178-541c-b7da-f4c99c402277, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-04T21:47:22Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3247 -> 3247 files
[2026-12-04T21:47:22Z] peak memory of this run: 35536896 bytes
[2026-12-04T21:47:22Z] refused by the hook: 0; lookups 0, requests 0
reclaim exit=0
exit=0
exit=1
```

### 2.6 B-DEPLOY — `59-deploy-start.log` and `60-deploy.log`, whole

The last line of `59-deploy-start.log` is the Executor's read of `systemctl is-active tz66-deploy.service`, appended
there (§6 item 4):

`59-deploy-start.log`:

```
2026-12-04T21:47:41.410755750Z
Running as unit: tz66-deploy.service; invocation ID: 9af7856b219d4e219c350457abd44f37
exit=0
2026-12-04T22:16:24.739223981Z
systemctl is-active tz66-deploy.service: inactive, exit=4 (read 2026-12-04T22:16:17Z)
```

`60-deploy.log`:

```
2026-12-04T21:47:41.434Z B-DEPLOY BEGIN pid 563058
2026-12-04T21:47:41.561Z B-DEPLOY host: a manifest found; /dev/vda2 31612203008; runtime.jsonl names e3975b5 8 times
liq-guard.py: OK
liq-guard.service: OK
2026-12-04T21:47:41.578Z B-DEPLOY the second version installed: WatchdogUSec=5min MainPID=441324 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=7712768 MemoryPeak=23314432 ActiveState=active SubState=running UnitFileState=enabled 
2026-12-04T21:47:41.580Z B-DEPLOY MemAvailable read 1: 216915968 bytes, the floor 100663296
liq-guard.py: OK
liq-guard.service: OK
adv3.py: OK
liq-guard.py: OK
liq-guard.service: OK
2026-12-04T21:47:42.556Z B-DEPLOY the second version stopped, exit=0: the prove watches the positions until the third starts: WatchdogUSec=5min MainPID=0 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=[not set] MemoryPeak=23314432 ActiveState=inactive SubState=dead UnitFileState=enabled 
2026-12-04T21:47:42.557Z B-DEPLOY G-PROVE: the Boss answers twice in Telegram and acknowledges the test alarm, each within 15 minutes
G-CRED PASS - 9 credentials of their form, 0600, root's; the dead-man set; side applications 2
G-TIME PASS - Binance's clock less this host's: 18 ms
G-KEY PASS - enableFixApiTrade False, enableFixReadOnly False, enableFutures False, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False
G-POS PASS - /fapi/v3/positionRisk served; open positions 1, with a liquidation price 1, with an entry price 1
G-BRACKET PASS - leverage brackets of one held symbol: 11
G-ACCOUNT PASS - the account's totals served and parsed
G-ORDERS PASS - open algo and plain orders served; stop and take-profit orders read 0
G-HIST PASS - one symbol's fills of 7 days 7, realized PnL rows 173, liquidation orders 0, daily candles 249; ADV-3 loaded at its SHA-256 and its state read
G-PUSH PASS - the user key and 3 application tokens validated
G-TG PASS - getMe and one message to the pinned chat
G-SEE PASS - the Boss answered yes to «Детали» of 1 positions in 1 messages after 654 s
G-LOOK PASS - four examples, two through 2 side applications; the Boss answered yes after 131 s
G-ALARM PASS - acknowledged after 11 s
G-HC PASS - the dead-man's ping answered OK
PROVE PASS: 14 gates of 14 passed; requests {'api.binance.com': 1, 'api.pushover.net': 8, 'api.telegram.org': 222, 'fapi.binance.com': 161, 'hc-ping.com': 27}
liq-guard.py: OK
liq-guard.service: OK
adv3.py: OK
-rw-r--r-- 1 root root 1086 Nov 22 10:01 /etc/systemd/system/liq-guard.service
-rw------- 1 root root  434 Dec  4 21:47 /var/lib/liq-guard/service.log

/root/liq-guard-svc:
total 316
drwx------  2 root root   4096 Dec  4 22:01 .
drwx------ 33 root root   4096 Dec  4 21:45 ..
-rw-------  1 root root  51834 Dec  4 22:01 adv3.py
-rw-------  1 root root 257328 Dec  4 22:01 liq-guard.py
-rw-------  1 root root   1086 Nov 22 10:01 liq-guard.service
2026-12-04T22:01:03.488Z B-DEPLOY installed: WatchdogUSec=5min MainPID=0 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=[not set] MemoryPeak=23314432 ActiveState=inactive SubState=dead UnitFileState=enabled 
2026-12-04T22:01:04.436Z B-DEPLOY restarted; read in 60 s
2026-12-04T22:02:04.446Z B-DEPLOY G-UNIT read: WatchdogUSec=5min MainPID=565072 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=41332736 MemoryPeak=41598976 ActiveState=active SubState=running UnitFileState=enabled 
STATUS at 2026-12-04T22:01:40Z; started 2026-12-04T22:01:03Z; last_ok 2026-12-04T22:01:39Z; polls_ok 9; polls_err 0; positions 1; with_liquidation 1; watched 0; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-04T22:01:03Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 565072; version 3; trades_open 1; settling 0; history_done None; panel True; effects_ok True; adv3 True
STATUS journal files 14; events in the last two: {'acknowledged': 1, 'command': 7, 'details': 1, 'engaged': 1, 'engaged_end': 1, 'error': 8, 'heartbeat': 2, 'history': 1, 'key': 10, 'level': 6, 'margin_added': 4, 'panel': 1, 'pushed': 8, 'record': 1, 'start': 2, 'start_note': 1, 'stop': 2, 'tick': 274, 'trade_adopted': 1}
2026-12-04T22:02:04.705Z B-DEPLOY G-UNIT PASS
2026-12-04T22:02:04.718Z B-DEPLOY G-LIVE read in 840 s
2026-12-04T22:16:04.778Z B-DEPLOY G-LIVE read: WatchdogUSec=5min MainPID=565072 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=11862016 MemoryPeak=41598976 ActiveState=active SubState=running UnitFileState=enabled 
STATUS at 2026-12-04T22:15:45Z; started 2026-12-04T22:01:03Z; last_ok 2026-12-04T22:15:44Z; polls_ok 178; polls_err 0; positions 1; with_liquidation 1; watched 1; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-04T22:01:03Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 565072; version 3; trades_open 1; settling 0; history_done None; panel True; effects_ok True; adv3 True
STATUS journal files 14; events in the last two: {'acknowledged': 1, 'command': 9, 'details': 1, 'engaged': 1, 'engaged_end': 1, 'error': 22, 'heartbeat': 2, 'history': 1, 'key': 10, 'level': 7, 'margin_added': 4, 'panel': 1, 'pushed': 9, 'record': 1, 'start': 2, 'start_note': 1, 'stop': 2, 'tick': 275, 'trade_adopted': 1}
2026-12-04T22:16:05.067Z B-DEPLOY G-LIVE PASS
2026-12-04T22:16:05.068Z B-DEPLOY END exit=0
```

**`MemAvailable` at each read:**

| read | bytes |
|---|---|
| the readiness, in the session, 21:45:47 | `216,305,664` |
| `00-ready.log`, 21:45:50 | `200,491,008` |
| the host gate, 21:46:06 (`169332 kB`) | `173,395,968` |
| B-DEPLOY read 1, 21:47:41.580 — G-MEM | `216,915,968` |

### 2.7 The unit after — `61-unit-after.log`, whole, with `prove.json` whole

`61-unit-after.log`:

```
2026-12-04T22:16:24.741284910Z
WatchdogUSec=5min
MainPID=565072
NRestarts=0
MemoryCurrent=12046336
MemoryPeak=41598976
ActiveState=active
SubState=running
UnitFileState=enabled
ActiveEnterTimestamp=Fri 2026-12-04 22:01:04 UTC
81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1  /root/liq-guard-svc/adv3.py
2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a  /root/liq-guard-svc/liq-guard.py
11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157  /root/liq-guard-svc/liq-guard.service
11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157  /etc/systemd/system/liq-guard.service
/etc/liq-guard:
total 52
drwx------   2 root root  4096 Nov 22 09:42 .
drwxr-xr-x 131 root root 12288 Dec  4 06:37 ..
-rw-------   1 root root    65 Nov 21 18:15 binance-key
-rw-------   1 root root    65 Nov 21 18:16 binance-secret
-rw-------   1 root root    57 Nov 21 20:32 hc-url
-rw-------   1 root root    31 Nov 22 09:41 pushover-long
-rw-------   1 root root    31 Nov 22 09:42 pushover-short
-rw-------   1 root root    31 Nov 21 18:17 pushover-token
-rw-------   1 root root    31 Nov 21 18:17 pushover-user
-rw-------   1 root root    10 Nov 21 18:27 tg-chat
-rw-------   1 root root    47 Nov 21 18:17 tg-token

/root/liq-guard-svc:
total 316
drwx------  2 root root   4096 Dec  4 22:01 .
drwx------ 33 root root   4096 Dec  4 21:45 ..
-rw-------  1 root root  51834 Dec  4 22:01 adv3.py
-rw-------  1 root root 257328 Dec  4 22:01 liq-guard.py
-rw-------  1 root root   1086 Nov 22 10:01 liq-guard.service

/var/lib/liq-guard:
total 32
drwx------  3 root root 4096 Dec  4 22:16 .
drwxr-xr-x 66 root root 4096 Dec  2 22:04 ..
drwx------  2 root root 4096 Dec  4 00:03 journal
-rw-------  1 root root  128 Dec  4 22:16 memory.json
-rw-------  1 root root 2061 Dec  4 22:01 prove.json
-rw-------  1 root root  474 Dec  4 22:01 service.log
-rw-------  1 root root  829 Dec  4 22:16 state.json
-rw-------  1 root root  489 Dec  4 22:16 trades-open.json
SERVE start: key True, positions read 1
SERVE stop on SIGTERM
SERVE start: key True, positions read 1
SERVE stop on SIGTERM
SERVE start: key True, positions read 1
SERVE stop on SIGTERM
SERVE start: key True, positions read 1
SERVE stop on SIGTERM
SERVE start: key True, positions read 1
SERVE stop on SIGTERM
SERVE start: key True, positions read 1
SERVE stop on SIGTERM
SERVE start: key True, positions read 1
SERVE stop on SIGTERM
SERVE start: key True, positions read 1
STATUS at 2026-12-04T22:16:20Z; started 2026-12-04T22:01:03Z; last_ok 2026-12-04T22:16:19Z; polls_ok 185; polls_err 0; positions 1; with_liquidation 1; watched 1; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-04T22:01:03Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 565072; version 3; trades_open 1; settling 0; history_done None; panel True; effects_ok True; adv3 True
STATUS journal files 14; events in the last two: {'acknowledged': 1, 'command': 9, 'details': 1, 'engaged': 1, 'engaged_end': 1, 'error': 22, 'heartbeat': 2, 'history': 1, 'key': 10, 'level': 7, 'margin_added': 4, 'panel': 1, 'pushed': 9, 'record': 1, 'start': 2, 'start_note': 1, 'stop': 2, 'tick': 275, 'trade_adopted': 1}
{"at": "2026-12-04T22:01:03Z", "code_sha256": "2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a", "gates": [{"detail": "9 credentials of their form, 0600, root's; the dead-man set; side applications 2", "gate": "G-CRED", "pass": true}, {"detail": "Binance's clock less this host's: 18 ms", "gate": "G-TIME", "pass": true}, {"detail": "enableFixApiTrade False, enableFixReadOnly False, enableFutures False, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False", "gate": "G-KEY", "pass": true}, {"detail": "/fapi/v3/positionRisk served; open positions 1, with a liquidation price 1, with an entry price 1", "gate": "G-POS", "pass": true}, {"detail": "leverage brackets of one held symbol: 11", "gate": "G-BRACKET", "pass": true}, {"detail": "the account's totals served and parsed", "gate": "G-ACCOUNT", "pass": true}, {"detail": "open algo and plain orders served; stop and take-profit orders read 0", "gate": "G-ORDERS", "pass": true}, {"detail": "one symbol's fills of 7 days 7, realized PnL rows 173, liquidation orders 0, daily candles 249; ADV-3 loaded at its SHA-256 and its state read", "gate": "G-HIST", "pass": true}, {"detail": "the user key and 3 application tokens validated", "gate": "G-PUSH", "pass": true}, {"detail": "getMe and one message to the pinned chat", "gate": "G-TG", "pass": true}, {"detail": "the Boss answered yes to «Детали» of 1 positions in 1 messages after 654 s", "gate": "G-SEE", "pass": true}, {"detail": "four examples, two through 2 side applications; the Boss answered yes after 131 s", "gate": "G-LOOK", "pass": true}, {"detail": "acknowledged after 11 s", "gate": "G-ALARM", "pass": true}, {"detail": "the dead-man's ping answered OK", "gate": "G-HC", "pass": true}], "pass": true, "requests": {"api.binance.com": 1, "api.pushover.net": 8, "api.telegram.org": 222, "fapi.binance.com": 161, "hc-ping.com": 27}}

exit=0
```

The last line of the log, `exit=0`, is the exit of the `echo` that follows `cat` (§6 item 5).

### 2.8 G-PRINT on the logs — `62-print.log`, whole

`62-print.log`:

```
2026-12-04T22:16:29.144388647Z
SCAN /root/tz66-work/logs/00-ready.log: 140 bytes, nothing found
SCAN /root/tz66-work/logs/01-stage.log: 643 bytes, nothing found
SCAN /root/tz66-work/logs/02-fingerprint.log: 15693 bytes, nothing found
SCAN /root/tz66-work/logs/03-host-gate.log: 3232 bytes, nothing found
SCAN /root/tz66-work/logs/04-number.log: 1989 bytes, nothing found
SCAN /root/tz66-work/logs/10-worktree.log: 509 bytes, nothing found
SCAN /root/tz66-work/logs/11-push.log: 662 bytes, nothing found
SCAN /root/tz66-work/logs/12-pr.log: 94 bytes, nothing found
SCAN /root/tz66-work/logs/20-checker-selftest.log: 19535 bytes, nothing found
SCAN /root/tz66-work/logs/21-guard-selftest.log: 10275 bytes, nothing found
SCAN /root/tz66-work/logs/22-scratch.log: 1807 bytes, nothing found
SCAN /root/tz66-work/logs/23-reclaim-scratch.log: 4320 bytes, nothing found
SCAN /root/tz66-work/logs/59-deploy-start.log: 241 bytes, nothing found
SCAN /root/tz66-work/logs/60-deploy.log: 5558 bytes, nothing found
SCAN /root/tz66-work/logs/61-unit-after.log: 5324 bytes, nothing found
SCAN /root/tz66-work/logs/62-print.log: 1072 bytes, nothing found
G-PRINT PASS: 16 files, 13 values sought - credentials 9, the host's IPv4 addresses 4; found 0
exit=0
```

### 2.9 The instants, and the Boss's answers, as the logs carry them

| event | instant (UTC) or span | source |
|---|---|---|
| the second version stopped | 21:47:42.556 | `60-deploy.log` |
| G-PROVE began | 21:47:42.557 | `60-deploy.log` |
| the prove's first wait, G-SEE's ask | after G-TG, its instant not timestamped by any log (§6 item 2) | — |
| the Boss's «да» to «Детали» | 654 s after G-SEE's ask | G-SEE's line |
| the Boss's «да» to the four examples | 131 s after G-LOOK's ask | G-LOOK's line |
| the Boss's acknowledgement of the test alarm | 11 s after G-ALARM's call | G-ALARM's line |
| the prove's record written | 22:01:03 | `prove.json`'s `at` |
| the third version installed | 22:01:03.488 | `60-deploy.log` |
| `systemctl restart` returned | 22:01:04.436 | `60-deploy.log` |
| the third version's start | 22:01:04 | `ActiveEnterTimestamp`, `61-unit-after.log` |
| G-UNIT PASS | 22:02:04.705 | `60-deploy.log` |
| G-LIVE PASS; `B-DEPLOY END exit=0` | 22:16:05.067; 22:16:05.068 | `60-deploy.log` |

**From the second version's stop to the third version's start:** 801.9 s, from 21:47:42.556 to 22:01:04.4. For all
but two gaps, the prove's own watcher read the positions through its three waits (§1.10). The first gap ran from the
stop to the first wait, the time G-CRED to G-TG took (§6 item 2). The second
ran from the prove's end, at or before 22:01:03, to the start at 22:01:04.

---

## 3. Publication

- **Branch:** `tz-66-liq-guard-v3`, commit `c7dab1efbb04b673d50f0959367b096b05a107f1`, on `origin` at the worktree's
  `HEAD` (`11-push.log`). Its parent is `main` at `d6b9c9b`.
- **Pull request:** #62, https://github.com/seahomebatumi-ai/btc-5m-twap/pull/62 — against `main`, open, not merged.
- **Numstat, myers, `origin/main` to the branch:** `1876 80 guard/liq-guard.py`, `3323 0 research/tz66-liq-guard-v3.py`.
- **No Release:** no file of this run is held by a Release (map §7 item 167).
- **`b-deploy.sh`:** SHA-256 `1440541a1687c759208d453223a012f6943f032166b907b35a3404231135aa4c`, 8,843 bytes; its
  forensic copy `/root/btc-forensics/tz66-work--stage--b-deploy.sh`, made by B-RECLAIM-OWN below.

**Contract §4.2's self-check**, run before the report's commit, at `origin/main` `d6b9c9b`:

```
$ git rev-list origin/main | grep -c c7dab1efbb04b673d50f0959367b096b05a107f1
0
$ git diff --name-only origin/main origin/tz-66-liq-guard-v3
guard/liq-guard.py
research/tz66-liq-guard-v3.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
```

The third command printed nothing.

**B-RECLAIM-OWN (§9)**, run in the session with this report drafted and before G-PRINT read it. Its output, quoted
whole from the session:

```
$ (cd /root/tz66-work && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz66-work/wt/research/tz66-liq-guard-v3.py reclaim /root/tz66-work); echo "reclaim exit=$?"
[2026-12-04T22:18:49Z] reclaim: /root/tz66-work/wt skipped: no file but its HEAD's, and HEAD c7dab1efbb04b673d50f0959367b096b05a107f1 is its upstream's
[2026-12-04T22:18:49Z] R copied 6b851f3f93578dadcb683d33969b4d235daf2c852dbdce74c66e978946ec840a /root/btc-forensics/tz66-work--first--liq-guard.py
[2026-12-04T22:18:49Z] R copied 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 /root/btc-forensics/tz66-work--first--liq-guard.service
[2026-12-04T22:18:49Z] R copied 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 /root/btc-forensics/tz66-work--inst--adv3.py
[2026-12-04T22:18:49Z] R copied 2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a /root/btc-forensics/tz66-work--inst--liq-guard.py
[2026-12-04T22:18:49Z] R copied 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 /root/btc-forensics/tz66-work--inst--liq-guard.service
[2026-12-04T22:18:49Z] R copied 7c919632b830b0fd28562d8fe2d6b6a9112344efe870f9ac20e88fd5dbb733fc /root/btc-forensics/tz66-work--logs--00-ready.log
[2026-12-04T22:18:49Z] R copied ea28fadf51237e46ccd86ac6986f11b3f61b07a1370cf49488b2bcde165758b2 /root/btc-forensics/tz66-work--logs--01-stage.log
[2026-12-04T22:18:49Z] R copied fa039f6c0a8c802580c7105e0b5ec7d1c0f929932c07817345c9f49e77ba2284 /root/btc-forensics/tz66-work--logs--02-fingerprint.log
[2026-12-04T22:18:49Z] R copied 90df8efb2af849ba3882c71e93cde3d92963e7819567b551757c135cbe450c76 /root/btc-forensics/tz66-work--logs--03-host-gate.log
[2026-12-04T22:18:49Z] R copied 576711c29cb9869d76a9ef5e08e539c3f5acd81e95e3694e1debc7ef468061c3 /root/btc-forensics/tz66-work--logs--04-number.log
[2026-12-04T22:18:49Z] R copied 81cef69455ae95c4b21a075931f3fe0906bb0867c1b71b607f3f28e98aeb90e2 /root/btc-forensics/tz66-work--logs--10-worktree.log
[2026-12-04T22:18:49Z] R copied 1785de4fe26fa73aa2a94dce14980e86ba51af6198269f035365963220183955 /root/btc-forensics/tz66-work--logs--11-push.log
[2026-12-04T22:18:49Z] R copied 208ef111a0198ce61ab3d1ee7fe717eeb1a8990f165385df3cbaa2c1a9f20afd /root/btc-forensics/tz66-work--logs--12-pr.log
[2026-12-04T22:18:49Z] R copied 3747c80d4322946a420b2a10dbc927846362540b7c178a03787b7881aba98b03 /root/btc-forensics/tz66-work--logs--20-checker-selftest.log
[2026-12-04T22:18:49Z] R copied 3738ecda0502b11f78c7e2ecdfc8f132af11b3cc11b3f9484ca93b54c9f72722 /root/btc-forensics/tz66-work--logs--21-guard-selftest.log
[2026-12-04T22:18:49Z] R copied 2a297e90d71861b1a8dae01067e52394aed93eec6493f7e2c98cb2a1f54fad60 /root/btc-forensics/tz66-work--logs--22-scratch.log
[2026-12-04T22:18:49Z] R copied 4d201086b2506b427da7465250c8bd2db9d6696923c67cb89069b866f747eec7 /root/btc-forensics/tz66-work--logs--23-reclaim-scratch.log
[2026-12-04T22:18:49Z] R copied 771869d3e898f5381c4146c135c1db0b5b8b0955394d1551c3a4adb913b8bdc6 /root/btc-forensics/tz66-work--logs--59-deploy-start.log
[2026-12-04T22:18:49Z] R copied 4d953739fdf45fded7c9c188fe5f004d46c57631d70f684c18035a9ddc1d6d01 /root/btc-forensics/tz66-work--logs--60-deploy.log
[2026-12-04T22:18:49Z] R copied af323f3fadb7ff39322b6704e0ebde4921cc0781a9142599a87bd2293e88ec5f /root/btc-forensics/tz66-work--logs--61-unit-after.log
[2026-12-04T22:18:49Z] R copied 45d80adae65c6b18bb26a58c0efa743c2ada7f5d94abf12f030cfd8cdd6326c1 /root/btc-forensics/tz66-work--logs--62-print.log
[2026-12-04T22:18:49Z] R copied 1440541a1687c759208d453223a012f6943f032166b907b35a3404231135aa4c /root/btc-forensics/tz66-work--stage--b-deploy.sh
[2026-12-04T22:18:49Z] R copied 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 /root/btc-forensics/tz66-work--stage--advisor--adv3.py
[2026-12-04T22:18:49Z] R copied 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 /root/btc-forensics/tz66-work--stage--deploy--systemd--liq-guard.service
[2026-12-04T22:18:49Z] R copied 2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a /root/btc-forensics/tz66-work--stage--guard--liq-guard.py
[2026-12-04T22:18:49Z] R copied 9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681 /root/btc-forensics/tz66-work--stage--research--tz66-liq-guard-v3.py
[2026-12-04T22:18:49Z] RECLAIM PASS: 26 files considered, 26 copied, 0 already held; the forensic store 3247 -> 3273 files
[2026-12-04T22:18:49Z] peak memory of this run: 35667968 bytes
[2026-12-04T22:18:49Z] refused by the hook: 0; lookups 0, requests 0
reclaim exit=0
$ cd /root/btc-5m-twap && git -C /root/btc-5m-twap worktree remove /root/tz66-work/wt; echo "exit=$?"
exit=0
$ rm -rf /root/tz66-work; echo "exit=$?"
exit=0
$ test -e /root/tz66-work; echo "exit=$?"
exit=1
$ git -C /root/btc-5m-twap worktree prune; git -C /root/btc-5m-twap worktree list
/root/btc-5m-twap       d6b9c9b [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
$ find /root/btc-forensics -type f | wc -l
3273
$ df -B1 --output=source,size,avail /var/lib/btc-recorder
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8757985280
```

Each copy was made by exclusive create and its hash verified by `reclaim` itself; the stage's five and the `inst` and `first` copies read at §0.1's and TZ-55's SHA-256. Free space after the removals `8,757,985,280` bytes, above §9's `7,400,000,000`.

---

## 4. Gate

| gate | step | PASS when | read | result |
|---|---|---|---|---|
| READY | §0.0 | `ready=1` | the read's own line, by eye | **PASS** |
| STAGE | §0.1 | five lines `created`, each at its SHA-256 | asserted by §0.1's script | **PASS** |
| FINGERPRINT | §0.2 | §0.2's line | asserted by the checker | **PASS** |
| HOST | §0.3 | H1 to H5 | by eye, against §0.3's literals | **PASS** |
| NUMBER and REFS | §0.4 | `NUMBER PASS - 2 of 2`; no branch of this TZ on `origin` | asserted by the checker | **PASS** |
| BRANCH | §3 step 6 | one `created`, one `replaced the second version`; the push at `HEAD`; the numstat's two lines | the script's asserts; the push, `HEAD` and numstat by eye | **PASS** |
| C-SELF | §3 step 7 | `141` of `141`, the hook's refusals `5` | asserted by the checker | **PASS** |
| G-SELF | §3 step 7 | `SELFTEST PASS: 177 checks` | asserted by the guard | **PASS** |
| SCRATCH | §3 step 8 | every directory named earlier reclaimed and gone; none named live touched | `reclaim` asserted; `exit=0` and `exit=1` by eye, nine of nine | **PASS** |
| G-SECOND | B-DEPLOY 1 | the second installed at TZ-55's hashes, its unit file equal | asserted by B-DEPLOY | **PASS** |
| G-MEM | B-DEPLOY 2 | `MemAvailable` ≥ `100,663,296` at one of five reads | asserted by B-DEPLOY: `216,915,968` at read 1 | **PASS** |
| G-STAGE | B-DEPLOY 3 | the third's three files and the second's two at their SHA-256 | asserted by B-DEPLOY | **PASS** |
| G-PROVE | B-DEPLOY 4 | `PROVE PASS: 14 gates of 14 passed`, `"pass": true` with this code's SHA-256 | asserted by the guard and B-DEPLOY | **PASS** |
| G-INSTALL | B-DEPLOY 5 | the three files at §0.1's SHA-256, the unit file equal, `loaded`, `enabled` | asserted by B-DEPLOY | **PASS** |
| G-UNIT | B-DEPLOY 6 | at 60 s, as §4 states | asserted by B-DEPLOY: `polls_ok 9` | **PASS** |
| G-LIVE | B-DEPLOY 7 | at 900 s, as §4 states | asserted by B-DEPLOY: `polls_ok 178` ≥ `150` | **PASS** |
| G-DEPLOY | §3 step 9 | `B-DEPLOY END exit=0` | by eye, from the log | **PASS** |
| G-AFTER | §3 step 10 | the unit `active`, `NRestarts` `0`; its files at §0.1's SHA-256; `service.log` `0600`; `prove.json` `"pass": true`; `status` `version 3`, `adv3 True` | by eye, from `61-unit-after.log` | **PASS** |
| G-PRINT | §3 steps 11 and 12 | `G-PRINT PASS` on every log, and on the report before it is committed | asserted by the guard's `scan` | **PASS** on the logs; on the report, its two lines given in the chat |

---

## 5. Validation

- **The guard's self-test, the TZ's §7:** `SELFTEST PASS: 177 checks`, each an `assert` that ends the run.
  - It ran on the stage's bytes, `2e1627e1…`, under Python 3.12.3, with exit `0` (`21-guard-selftest.log`).
  - Its stand-ins kept it off the network.
  - It loaded ADV-3 from the stage's `advisor/adv3.py`.
  - It ran `secrets` at a pseudo-terminal of its own and removed its temporary tree.
  - The count `177` is the self-test's own. This run did not count it a second time.
- **The checker's self-test:** `SELFTEST PASS: 141 checks, 141 passed; refused by the hook: 5, each a check's own`,
  asserted, exit `0` (`20-checker-selftest.log`).
- **The prove:** `PROVE PASS: 14 gates of 14 passed`, each gate asserted in `mode_prove`, its record `"pass": true`.
- **Determinism:** this TZ produces no research output. The staged files are byte-equal to §0.1's SHA-256 at both
  writes, `stage` and `branch`, each asserted.

---

## 6. What could not be implemented as written

1. **The Boss's notice came after the start, not before.** §3 step 9 has the Executor tell the Boss once, in Russian,
   and then start B-DEPLOY. The Executor started it first, at 21:47:41.41 (`59-deploy-start.log`), and gave §3 step 9's
   text verbatim, once, as the turn's last message, seconds after. In this harness, text written before a tool call
   is not reliably seen by the Boss until the turn ends. The prove's first ask did not wait on it, and G-SEE was
   answered within its wait, after 654 s.
2. **No log timestamps the prove's first wait or the Boss's answers.** `mode_prove` prints each gate's line with its
   span in seconds and no instant, and the deploy log adds no time to those lines. So §2.9 gives:
   - the stop's instant, from `60-deploy.log`;
   - the prove's record's `at`;
   - the start's instant;
   - the three answers as the spans the gates printed.

   The Executor's read of the log at 21:57:18 UTC already held every line through G-TG, and that is the only
   timestamped bound on the first wait. The journal, which would carry those instants, is read by the guard's modes
   alone (§2 item 3), so it was not read.
3. **The journal's `error` count rose.** `status` counts `error` events over the journal's last two files: `8` at the
   host gate, with the second version running, and `22` at G-LIVE and in `61-unit-after.log`, with the third running.
   No gate of §4 reads this count. `polls_err` was `0` at G-UNIT, at G-LIVE and after, `blind` was `False`, and
   `outbox` was `0`. The journal's entries were not read (§2 item 3), so what the fourteen events were is not known
   to this report. **Recorded, not judged.** At the same reads, `level` rose from `5` to `7` and `pushed` from `7` to
   `9`, and `watched` read `1`, all as `status` printed them.
4. **The Executor appended its own read to `59-deploy-start.log`.** It read `systemctl is-active tz66-deploy.service`
   at 22:16:17 UTC, which printed `inactive`, `exit=4`, and appended the line there, because §3 step 9 names no log
   for it.
5. **The last line of `61-unit-after.log`, `exit=0`, is an `echo`'s exit.** It follows an `echo` written after `cat`
   to end the JSON's line, so it carries no step's result. Every read of step 10 printed its output above it.
6. **Some gates were read by eye.** These were READY, HOST (H1 to H5), BRANCH's push, `HEAD` and numstat, SCRATCH's
   `exit=` lines, G-DEPLOY and G-AFTER. Each was read against §4's literals, and each is named so in §4.
7. **`history_done` read `None` at G-UNIT, G-LIVE and after.** The history was still being written. §3 step 10 says
   this is recorded, not judged.

Nothing else. The classifier refused no block, the Boss ran no block, and no second B-DEPLOY ran.
