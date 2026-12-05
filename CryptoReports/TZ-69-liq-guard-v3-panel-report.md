# TZ-69 — the liquidation guard's pinned panel fixed, version 3 kept, replacing the running code on the capture host — REPORT

**Status: G-DEPLOY PASS. `B-DEPLOY END exit=0` at 18:54:21.162 UTC on 2026-12-05. The new code of
`liq-guard.service`, still version `3`, is installed, enabled and running on the capture host since 18:39:20 UTC
(systemd's `ActiveEnterTimestamp`), MainPID `724256`, `NRestarts` `0`. It sends every message it may edit later
without the chat's reply keyboard, and it remakes a panel that Telegram cannot edit. ADV-3's frozen file was installed
again at its own map §0 bytes, and the unit file was not touched. Before the new code started, it proved every request
path it uses: G-PROVE PASS, fourteen gates of fourteen. The Boss answered «да» to «Детали» of his own positions after
110 s and «да» to the four examples after 75 s, and acknowledged the test alarm in Pushover after 44 s. The running
code stopped at 18:35:24.197. From then until the new code started, the prove itself read the positions and called
their stages.**

**G-PANEL PASS, read by eye:** `panel HTTP 400` read `x1110` at G-UNIT and `x1110` at G-LIVE, the same count.
The running code's last read before the replacement was `x1109`. So the new code met one refusal of the old pinned
panel's edit in its first minute, and none after that in the fourteen minutes to G-LIVE. The journal's `panel`
events rose from `1` before the replacement to `3` at G-UNIT: the new code's panel was made again.

- **Every gate before B-DEPLOY passed:**
  - READY `ready=1`.
  - STAGE: §0.1's script staged five files, each `created`. It then wrote the branch's one `created` and one
    `replaced the running code`. Each file was at §0.1's SHA-256.
  - FINGERPRINT PASS, revision `2026-12-05-b`, 81 of 81 `frozen` rows equal.
  - HOST, H1 to H5. TZ-68's code ran at `570cdfe0…` beside ADV-3's file, and its unit file was equal to its copy.
    Its six required credentials were each `0600`, root's, and `status` printed `version 3`.
  - NUMBER PASS 2 of 2. Refs read 349 lines, and `refs/heads/tz-69-liq-guard-v3-panel` was absent before the push.
  - BRANCH: pushed at `175d0fd4df7acbe66c03128a85c8e5fc7c6171d4`. Its numstat was exactly `46 12 guard/liq-guard.py`
    and `3323 0 research/tz69-liq-guard-v3-panel.py`. Pull request #64 is open.
  - C-SELF: the checker printed `SELFTEST PASS: 141 checks, 141 passed; refused by the hook: 5, each a check's own`.
  - G-SELF: the guard printed `SELFTEST PASS: 186 checks`.
  - SCRATCH: two earlier session directories were reclaimed and are gone, each `RECLAIM PASS`, `exit=0`, `exit=1`.
    Three live directories and this session's own were not touched.
  - STATUS-BEFORE: `exit=0`. Its errors line read `STATUS errors in the last two by kind: panel HTTP 400 x1109,
    telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2`. `history_done` read `2026-12-04T22:01:06Z` and
    `history_skipped` read `0`.
- **B-DEPLOY passed every step** (`60-deploy.log`, §2.7):
  - The host check passed.
  - G-RUNNING: the running code was installed at TZ-68's three hashes, and its unit file was equal by `cmp`.
  - G-MEM passed at the first read: `259,477,504` bytes against `100,663,296`.
  - G-STAGE: the new code's three files and the running code's three each read `OK` by `sha256sum -c`.
  - **G-PROVE PASS: 14 gates of 14**:
    - G-CRED: 9 credentials, the dead-man set, side applications 2.
    - G-TIME: `21` ms.
    - G-KEY: `enableReading True`, `ipRestrict True`, every other permission `False`.
    - G-POS: one open position, with a liquidation price and an entry price.
    - G-BRACKET, G-ACCOUNT and G-ORDERS passed.
    - G-HIST: fills 7, realized PnL rows 173, liquidation orders 0, daily candles 249, ADV-3 loaded at its SHA-256.
    - G-PUSH: the user key and 3 application tokens.
    - G-TG passed. G-SEE answered after 110 s, G-LOOK after 75 s, and G-ALARM was acknowledged after 44 s.
      G-HC passed.
  - **G-INSTALL:** the guard, its unit file and ADV-3's file are at §0.1's SHA-256 in `/root/liq-guard-svc/`. The
    unit file is equal by `cmp`, `loaded` and `enabled`, and `service.log` reads `-rw-------`.
  - **G-UNIT PASS** at 60 s:
    - systemd: `active`, `running`, `NRestarts=0`, `enabled`, `WatchdogUSec=5min`.
    - the guard: `key_ok True`, `blind False`, `polls_ok 10`, `version 3`, `adv3 True`, `history_skipped 0`.
    - B-DEPLOY's `grep -q` found its start line `SERVE start: key True, positions read …`. `service.log` read `600`.
  - **G-LIVE PASS** at 900 s:
    - systemd: `active`, `running`, `NRestarts=0`, the same MainPID `724256`.
    - the guard: `key_ok True`, `blind False`, `polls_ok 180`, `polls_err 0`, `disk_faults 0`, `version 3`,
      `adv3 True`, `history_skipped 0`.
- **The unit after** (§3 step 11, `61-unit-after.log`):
  - systemd: `active`, `running`, `NRestarts=0`, `enabled`, `WatchdogUSec=5min`, `MemoryPeak` `38,432,768` bytes.
  - files: `/root/liq-guard-svc/liq-guard.py` is at `063f22b3…` and `adv3.py` at `81ef0112…`. The unit file's copy
    and `/etc/systemd/system/liq-guard.service` are both at `11bff792…`. All are at §0.1's SHA-256. `service.log`
    reads `-rw-------`.
  - `prove.json`: `"pass": true` with `code_sha256` `063f22b3…`, at `2026-12-05T18:39:19Z`.
  - `status`: `version 3`, `adv3 True`, `polls_ok 180`, `polls_err 0`, `history_skipped 0`.
- **The errors by kind** (`status`, over the journal's last two files):

  | read | errors by kind | `panel` events |
  |---|---|---|
  | §0.3, the running code, host gate | `panel HTTP 400 x1108, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2` | 1 |
  | §3 step 9, the running code, before the replacement | `panel HTTP 400 x1109, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2` | 1 |
  | G-UNIT, the new code at 60 s | `panel HTTP 400 x1110, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2` | 3 |
  | G-LIVE, at 900 s | `panel HTTP 400 x1110, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2` | 3 |
  | §3 step 11, after | `panel HTTP 400 x1110, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2` | 3 |

  Under the running code, `panel HTTP 400` rose by about one a minute. Under the new code it rose once, between the
  read before the replacement and G-UNIT, and then stayed at `1110`. The other kinds did not change during this run.
  `history_done` and `history_skipped` read `2026-12-04T22:01:06Z` and `0` at every read. These values are
  recorded, not judged.
- **G-PRINT** on every log: `G-PRINT PASS: 17 files, 13 values sought - credentials 9, the host's IPv4 addresses 4;
  found 0`. The scan of this report is given to the Boss in the chat (§3 step 13).

The Executor ran every block in the session. The classifier refused nothing, the Boss ran no block, and no second
B-DEPLOY ran. The Executor runs Claude Opus 5.5, the model the TZ names.

---

## 0. Fingerprint

Revision read in `SYSTEM-MAP.md` §0: **`2026-12-05-b`**, equal to the TZ header's. All six anchors in map §0 equal
the TZ header's. `fingerprint` re-derived `A2`, `A4`, `A5` and `A6` from the files:

| anchor | map §0 | TZ header | re-derived |
|---|---|---|---|
| `A1` | `229a944f2d51` | `229a944f2d51` | — |
| `A2` | `6c5089330629` | `6c5089330629` | `6c5089330629` equal |
| `A3` | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` | the same | — |
| `A4` | `6ac6e10aeabc` | `6ac6e10aeabc` | `6ac6e10aeabc` equal |
| `A5` | `0f6c90451cbd` | `0f6c90451cbd` | `0f6c90451cbd` equal |
| `A6` | `729f0bcdbee3` | `729f0bcdbee3` | `729f0bcdbee3` equal |

`C fingerprint 02-fingerprint` ran at 18:33:50 UTC on `main` at `08a53ec4cc8b48ecbff5273b0a49060fc9939973`:

```
FINGERPRINT PASS: revision 2026-12-05-b; anchors 6 of 6, 4 re-derived; rows 84: frozen 81 of 81 equal, tracked 2, reported 1; the signing page on main equal to TZ-50's Appendix B
```

The table below lists every file of the map's §0 table, and the map itself, as `fingerprint` read them, 84 rows. For
each it gives `wc -l`, bytes, SHA-256, the state the map assigns and the result:

| file | lines | bytes | SHA-256 | state | result |
|---|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,227 | 325,233 | `bf29bd7a6d9a184b566b1a79311aa873c8f7487b16a38108a40e8869f976d55c` | reported | — |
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
| `research/tz66-liq-guard-v3.py` | 3,323 | 188,377 | `9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681` | frozen | equal |
| `research/tz68-liq-guard-v3-clean.py` | 3,323 | 188,399 | `11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7` | frozen | equal |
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
| `guard/liq-guard.py` | 4,659 | 263,897 | `570cdfe088f2dbdc4d0e5550c32d8368ec82840d365f90acfba88e9d7b1d6658` | frozen | equal |
| `deploy/systemd/k2-bot.service` | 30 | 1,082 | `d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222` | frozen | equal |
| `engine/k2-bot.py` | 3,012 | 160,168 | `bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906` | frozen | equal |
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` | frozen | equal |
| `advisor/adv3.py` | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` | frozen | equal |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` | frozen | equal |
| `advisor/selftest-adv3.py` | 256 | 19,111 | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` | frozen | equal |
| `.gitignore` | 5 | 252 | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` | tracked | — |

`docs/l1-sign.html` was also compared with TZ-50's Appendix B: 11,846 bytes and
`f1d92e7dd8a8cd15b7b96b86b357ebf80db4e10844b3fc269e92cef0aecba528` on both sides, equal.

---

## 1. Input

- **This TZ**, `CryptoTZ/TZ-69-liq-guard-v3-panel.md`: 5,214 lines, SHA-256
  `7f0f5899734557c768f16e6f1d3bb019db6ac1296d227db82d73c5a3f7a8f177`, read on `main` at `08a53ec`. §0.1's script
  extracted its Appendices A and B, each by its fence.
- **Read from `main` by `git show`:**
  - `research/tz68-liq-guard-v3-clean.py`, the base: 188,399 bytes, `11bfa61a…`, asserted.
  - `deploy/systemd/liq-guard.service` (`11bff792…`).
  - `advisor/adv3.py` (`81ef0112…`).
- **The five staged files** (`01-stage.log`):

  | file | lines | bytes | SHA-256 |
  |---|---|---|---|
  | `research/tz69-liq-guard-v3-panel.py` | 3,323 | 188,399 | `4b6a5a67ca9f97a6a387e1db51e024cd92e9755197acbe270a8928918d3ea3ab` |
  | `guard/liq-guard.py` | 4,693 | 266,328 | `063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb` |
  | `deploy/systemd/liq-guard.service` | 30 | 1,086 | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` |
  | `advisor/adv3.py` | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
  | `b-deploy.sh` | 149 | 9,001 | `37aeaff6e4018bad5eb0ddb07e9da0e1c2c428e3f05c9b9f1753f4690bfad561` |

- **The running code on the host**, before the replacement (`03-host-gate.log`):
  - `/root/liq-guard-svc/liq-guard.py` at `570cdfe088f2dbdc4d0e5550c32d8368ec82840d365f90acfba88e9d7b1d6658`.
  - `adv3.py` at `81ef0112…`.
  - both unit files at `11bff792…`.
- **The guard's record**, `/var/lib/liq-guard/`, was read in three ways:
  - by the guard's `status` alone;
  - by B-DEPLOY's reads of six fields of `state.json` and two of `prove.json`;
  - by §3 step 11's `cat` of `prove.json` and `tail` of `service.log`.

  The guard's modes alone read the journal, `trades.jsonl`, `trades-open.json` and `memory.json`, and no line of
  them is printed.
- **Binance, Pushover, Telegram and healthchecks.io** were reached under the TZ's written authorization, by the prove
  and by the running unit alone. The prove's own count of its requests: `api.binance.com` 1, `fapi.binance.com` 56,
  `api.pushover.net` 10, `api.telegram.org` 48, `hc-ping.com` 9.
- **Nothing was re-collected.** This TZ reads no dataset.

---

## 2. Measurements

The counted address of H5 is the one line of the host gate the report does not quote: `03-host-gate.log` prints only
its count, `global IPv4 addresses: 4`, and the address itself was never printed.

### 2.1 The readiness and the host gate — `00-ready.log` and `03-host-gate.log`, whole

The readiness was read twice. The first read, in the session before any directory existed, printed:

```
ready=1: 8733900800 bytes free on /var/lib, 7450000000 needed; MemAvailable 241164288, 100663296 needed; at 1796495609 2026-12-05T18:33:29Z
```

Then `mkdir /root/tz69-work /root/tz69-work/logs; echo "exit=$?"` printed `exit=0`, and the second read went into
the log:

```
ready=1: 8733753344 bytes free on /var/lib, 7450000000 needed; MemAvailable 240914432, 100663296 needed; at 1796495613 2026-12-05T18:33:33Z
```

```
Sat Dec  5 06:33:56 PM UTC 2026
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     223232 kB
SwapTotal:       3174396 kB
SwapFree:        2496520 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8732758016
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

MainPID=711998
NRestarts=0
Id=liq-guard.service
LoadState=loaded
ActiveState=active
SubState=running
UnitFileState=enabled
570cdfe088f2dbdc4d0e5550c32d8368ec82840d365f90acfba88e9d7b1d6658  /root/liq-guard-svc/liq-guard.py
81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1  /root/liq-guard-svc/adv3.py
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
total 324
drwx------  2 root root   4096 Dec  5 17:08 .
drwx------ 33 root root   4096 Dec  5 18:33 ..
-rw-------  1 root root  51834 Dec  5 17:08 adv3.py
-rw-------  1 root root 263897 Dec  5 17:08 liq-guard.py
-rw-------  1 root root   1086 Nov 22 10:01 liq-guard.service

/var/lib/liq-guard:
total 56
drwx------  3 root root  4096 Dec  5 18:33 .
drwxr-xr-x 66 root root  4096 Dec  2 22:04 ..
drwx------  2 root root  4096 Dec  5 00:00 journal
-rw-------  1 root root   128 Dec  5 18:33 memory.json
-rw-------  1 root root  2057 Dec  5 17:08 prove.json
-rw-------  1 root root   536 Dec  5 17:08 service.log
-rw-------  1 root root   878 Dec  5 18:33 state.json
-rw-------  1 root root 21168 Dec  4 22:42 trades.jsonl
-rw-------  1 root root   496 Dec  5 18:33 trades-open.json
STATUS at 2026-12-05T18:33:36Z; started 2026-12-05T17:08:50Z; last_ok 2026-12-05T18:33:36Z; polls_ok 1019; polls_err 0; positions 1; with_liquidation 1; watched 0; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-05T17:08:50Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 711998; version 3; trades_open 1; settling 0; history_done 2026-12-04T22:01:06Z; panel True; effects_ok True; adv3 True; history_skipped 0
STATUS journal files 15; events in the last two: {'acknowledged': 3, 'command': 9, 'details': 2, 'engaged': 4, 'engaged_end': 4, 'error': 1116, 'heartbeat': 1, 'history': 2, 'key': 10, 'level': 14, 'margin_added': 12, 'morning': 1, 'panel': 1, 'pushed': 13, 'start': 3, 'start_note': 2, 'stop': 3, 'tick': 252, 'trade_adopted': 1, 'trade_margin': 9}
STATUS errors in the last two by kind: panel HTTP 400 x1108, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2
global IPv4 addresses: 4
/usr/sbin/ip
/usr/bin/df
/usr/bin/systemd-run
/usr/bin/install
/usr/bin/cmp
/usr/bin/sha256sum
/usr/bin/stat
```

- **H1:** `find` printed one path. **H2:** source `/dev/vda2`, size `31612203008`, and `grep -c` printed `8`.
- **H3:** `3.12.3`.
- **H4:** `liq-guard.service` read `loaded`, `enabled`, `active`. The hashes were TZ-68's: `570cdfe0…` for the guard,
  `81ef0112…` for `adv3.py` and `11bff792…` for both unit files. `/etc/liq-guard` holds the six required files, each
  `-rw-------`, root's, and three optional ones. `status` printed `version 3`.
- **H5:** `4` global IPv4 addresses were counted and not printed. The seven commands were found.

### 2.2 The stage, the number and the refs — `01-stage.log` and `04-number.log`, whole

```
/root/tz69-work/stage/research/tz69-liq-guard-v3-panel.py 3323 188399 4b6a5a67ca9f97a6a387e1db51e024cd92e9755197acbe270a8928918d3ea3ab created
/root/tz69-work/stage/guard/liq-guard.py 4693 266328 063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb created
/root/tz69-work/stage/deploy/systemd/liq-guard.service 30 1086 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 created
/root/tz69-work/stage/advisor/adv3.py 895 51834 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 created
/root/tz69-work/stage/b-deploy.sh 149 9001 37aeaff6e4018bad5eb0ddb07e9da0e1c2c428e3f05c9b9f1753f4690bfad561 created
exit=0
```

```
fetch exit=0
2026-12-05T18:34:02.010548105Z
[2026-12-05T18:34:02Z] origin/main 08a53ec4cc8b48ecbff5273b0a49060fc9939973: 155 paths under CryptoTZ/ and CryptoReports/; of the number TZ-69-: ['CryptoTZ/TZ-69-liq-guard-v3-panel.md'] and []
[2026-12-05T18:34:02Z] NUMBER PASS - 2 of 2
[2026-12-05T18:34:02Z] peak memory of this run: 34631680 bytes
[2026-12-05T18:34:02Z] refused by the hook: 0; lookups 0, requests 0
exit=0
2026-12-05T18:34:02.132705120Z
[2026-12-05T18:34:02Z] REF 08a53ec4cc8b48ecbff5273b0a49060fc9939973	HEAD
[2026-12-05T18:34:02Z] REF 08a53ec4cc8b48ecbff5273b0a49060fc9939973	refs/heads/main
[2026-12-05T18:34:02Z] REFS HEAD                                     1
[2026-12-05T18:34:02Z] REFS refs/heads/main                          1
[2026-12-05T18:34:02Z] REFS refs/heads/tz-*                          39
[2026-12-05T18:34:02Z] REFS refs/pull/*/head                         62
[2026-12-05T18:34:02Z] REFS refs/tags/pairbook-streams-*             59
[2026-12-05T18:34:02Z] REFS refs/tags/rewardbook-streams-*           177
[2026-12-05T18:34:02Z] REFS refs/tags/tz-01a-dataset                 1
[2026-12-05T18:34:02Z] REFS refs/tags/tz-01a-dataset^{}              1
[2026-12-05T18:34:02Z] REFS refs/tags/tz-27-pairbook-streams         1
[2026-12-05T18:34:02Z] REFS refs/tags/tz-27-pairbook-streams^{}      1
[2026-12-05T18:34:02Z] REFS refs/tags/tz-44-l0-inputs                1
[2026-12-05T18:34:02Z] REFS refs/tags/tz-45-l0-rule-w-inputs         1
[2026-12-05T18:34:02Z] REFS refs/tags/tz-56a-k0-inputs               1
[2026-12-05T18:34:02Z] REFS refs/tags/tz-57-k0-poly-inputs           1
[2026-12-05T18:34:02Z] REFS refs/tags/tz-62-km0-inputs               1
[2026-12-05T18:34:02Z] REFS refs/tags/tz-63a-k2-records              1
[2026-12-05T18:34:02Z] REFS 349 lines; refs/heads/tz-69-liq-guard-v3-panel absent
[2026-12-05T18:34:02Z] peak memory of this run: 34762752 bytes
[2026-12-05T18:34:02Z] refused by the hook: 0; lookups 0, requests 0
exit=0
```

### 2.3 The branch — `10-worktree.log`, `11-push.log` and `12-pr.log`, whole

```
Preparing worktree (new branch 'tz-69-liq-guard-v3-panel')
branch 'tz-69-liq-guard-v3-panel' set up to track 'origin/main'.
HEAD is now at 08a53ec Add files via upload
exit=0
/root/tz69-work/wt/research/tz69-liq-guard-v3-panel.py 3323 188399 4b6a5a67ca9f97a6a387e1db51e024cd92e9755197acbe270a8928918d3ea3ab created
/root/tz69-work/wt/guard/liq-guard.py 4693 266328 063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb replaced the running code
exit=0
```

```
commit exit=0
remote: 
remote: Create a pull request for 'tz-69-liq-guard-v3-panel' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-69-liq-guard-v3-panel        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-69-liq-guard-v3-panel -> tz-69-liq-guard-v3-panel
branch 'tz-69-liq-guard-v3-panel' set up to track 'origin/tz-69-liq-guard-v3-panel'.
push exit=0
175d0fd4df7acbe66c03128a85c8e5fc7c6171d4	refs/heads/tz-69-liq-guard-v3-panel
175d0fd4df7acbe66c03128a85c8e5fc7c6171d4
46	12	guard/liq-guard.py
3323	0	research/tz69-liq-guard-v3-panel.py
```

```
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/64
exit=0
```

### 2.4 The self-tests — `20-checker-selftest.log`'s last lines and `21-guard-selftest.log`, whole

`20-checker-selftest.log`, its last six lines (the file is 19,535 bytes; its forensic copy is named in §3):

```
[2026-12-05T18:34:37Z] ok   the floors: a disk under its floor BLOCKS
[2026-12-05T18:34:37Z] ok   the temporary tree removed
[2026-12-05T18:34:37Z] SELFTEST PASS: 141 checks, 141 passed; refused by the hook: 5, each a check's own
[2026-12-05T18:34:37Z] peak memory of this run: 35667968 bytes
[2026-12-05T18:34:37Z] refused by the hook: 5; lookups 0, requests 18
exit=0
```

```
2026-12-05T18:34:37.951854261Z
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
SCAN /tmp/liq-guard-selftest-benspp7x/clean.log: 60 bytes, nothing found
G-PRINT PASS: 1 files, 9 values sought - credentials 8, the host's IPv4 addresses 1; found 0
SCAN /tmp/liq-guard-selftest-benspp7x/clean.log: 60 bytes, nothing found
SCAN /tmp/liq-guard-selftest-benspp7x/dirty.log: 69 bytes, host-ipv4-1 1, pushover-token 1, tg-chat 1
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
SELFTEST PASS: 186 checks
exit=0
```

### 2.5 The scratch — `22-scratch.log` and `23-reclaim-scratch.log`, whole

```
2026-12-05T18:34:45.672426253Z
[2026-12-05T18:34:45Z] running 710109 started 2026-12-05T16:59:01Z claude
[2026-12-05T18:34:45Z] running 710121 started 2026-12-05T16:59:03Z claude
[2026-12-05T18:34:45Z] running 710143 started 2026-12-05T16:59:19Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-05T18:34:45Z] running 710166 started 2026-12-05T16:59:20Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-05T18:34:45Z] running 722886 started 2026-12-05T18:33:04Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-05T18:34:45Z] 1025d5b9-77f5-5daa-a28e-3c219fd1f5d6 born 2026-12-05T16:59:21Z: live, process [710109, 710121, 710143, 710166]
[2026-12-05T18:34:45Z] 2b418511-bd38-447f-b60d-b15bc220b1e2 born 2026-12-05T17:02:55Z: earlier
[2026-12-05T18:34:45Z] 33a9b221-8ea1-464e-970d-48b7c4ff08f2 born 2026-12-05T18:33:04Z: live, process [722886]
[2026-12-05T18:34:45Z] c561adbf-57c7-4438-8705-1efbc4db15e8 born 2026-12-05T16:59:21Z: live, process [710109, 710121, 710143, 710166]
[2026-12-05T18:34:45Z] fb59fdaa-f5f6-5568-ba68-810de3fcfdf8 born 2026-12-05T17:02:55Z: earlier
[2026-12-05T18:34:45Z] peak memory of this run: 34881536 bytes
[2026-12-05T18:34:45Z] refused by the hook: 0; lookups 0, requests 0
exit=0
```

```
2026-12-05T18:35:01.039562830Z
[2026-12-05T18:35:01Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/2b418511-bd38-447f-b60d-b15bc220b1e2, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-05T18:35:01Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3301 -> 3301 files
[2026-12-05T18:35:01Z] peak memory of this run: 35139584 bytes
[2026-12-05T18:35:01Z] refused by the hook: 0; lookups 0, requests 0
exit=0
2026-12-05T18:35:01.187821356Z
[2026-12-05T18:35:01Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/fb59fdaa-f5f6-5568-ba68-810de3fcfdf8, an earlier session's directory of 6 files: nothing of it is kept
[2026-12-05T18:35:01Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3301 -> 3301 files
[2026-12-05T18:35:01Z] peak memory of this run: 35139584 bytes
[2026-12-05T18:35:01Z] refused by the hook: 0; lookups 0, requests 0
exit=0
exit=0
exit=1
exit=0
exit=1
```

Two directories were named earlier, and both are gone. Three were named live, `1025d5b9…`, `33a9b221…` and
`c561adbf…`, and none of the three was touched. This session's own directory, `20b9ac29…`, is not listed by
`scratch`.

### 2.6 The running code's errors before the replacement — `24-status-before.log`, whole

```
2026-12-05T18:35:13.102961618Z
STATUS at 2026-12-05T18:34:42Z; started 2026-12-05T17:08:50Z; last_ok 2026-12-05T18:34:41Z; polls_ok 1032; polls_err 0; positions 1; with_liquidation 1; watched 0; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-05T17:08:50Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 711998; version 3; trades_open 1; settling 0; history_done 2026-12-04T22:01:06Z; panel True; effects_ok True; adv3 True; history_skipped 0
STATUS journal files 15; events in the last two: {'acknowledged': 3, 'command': 9, 'details': 2, 'engaged': 4, 'engaged_end': 4, 'error': 1117, 'heartbeat': 1, 'history': 2, 'key': 10, 'level': 14, 'margin_added': 12, 'morning': 1, 'panel': 1, 'pushed': 13, 'start': 3, 'start_note': 2, 'stop': 3, 'tick': 252, 'trade_adopted': 1, 'trade_margin': 9}
STATUS errors in the last two by kind: panel HTTP 400 x1109, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2
exit=0
```

### 2.7 B-DEPLOY — `59-deploy-start.log` and `60-deploy.log`, whole

```
2026-12-05T18:35:22.962510877Z
Running as unit: tz69-deploy.service; invocation ID: cb263596b5bd439581b53cece29c8572
exit=0
inactive
exit=4
```

`systemctl is-active tz69-deploy.service` read `inactive`, its exit `4`: the transient unit had ended and been
collected.

```
2026-12-05T18:35:22.981Z B-DEPLOY BEGIN pid 723560
2026-12-05T18:35:23.090Z B-DEPLOY host: a manifest found; /dev/vda2 31612203008; runtime.jsonl names e3975b5 8 times
liq-guard.py: OK
liq-guard.service: OK
adv3.py: OK
2026-12-05T18:35:23.105Z B-DEPLOY the running code installed: WatchdogUSec=5min MainPID=711998 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=6934528 MemoryPeak=36827136 ActiveState=active SubState=running UnitFileState=enabled 
2026-12-05T18:35:23.108Z B-DEPLOY MemAvailable read 1: 259477504 bytes, the floor 100663296
liq-guard.py: OK
liq-guard.service: OK
adv3.py: OK
liq-guard.py: OK
liq-guard.service: OK
adv3.py: OK
2026-12-05T18:35:24.197Z B-DEPLOY the running code stopped, exit=0: the prove watches the positions until the refined code starts: WatchdogUSec=5min MainPID=0 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=[not set] MemoryPeak=36827136 ActiveState=inactive SubState=dead UnitFileState=enabled 
2026-12-05T18:35:24.198Z B-DEPLOY G-PROVE: the Boss answers twice in Telegram and acknowledges the test alarm, each within 15 minutes
G-CRED PASS - 9 credentials of their form, 0600, root's; the dead-man set; side applications 2
G-TIME PASS - Binance's clock less this host's: 21 ms
G-KEY PASS - enableFixApiTrade False, enableFixReadOnly False, enableFutures False, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False
G-POS PASS - /fapi/v3/positionRisk served; open positions 1, with a liquidation price 1, with an entry price 1
G-BRACKET PASS - leverage brackets of one held symbol: 11
G-ACCOUNT PASS - the account's totals served and parsed
G-ORDERS PASS - open algo and plain orders served; stop and take-profit orders read 0
G-HIST PASS - one symbol's fills of 7 days 7, realized PnL rows 173, liquidation orders 0, daily candles 249; ADV-3 loaded at its SHA-256 and its state read
G-PUSH PASS - the user key and 3 application tokens validated
G-TG PASS - getMe and one message to the pinned chat
G-SEE PASS - the Boss answered yes to «Детали» of 1 positions in 1 messages after 110 s
G-LOOK PASS - four examples, two through 2 side applications; the Boss answered yes after 75 s
G-ALARM PASS - acknowledged after 44 s
G-HC PASS - the dead-man's ping answered OK
PROVE PASS: 14 gates of 14 passed; requests {'api.binance.com': 1, 'api.pushover.net': 10, 'api.telegram.org': 48, 'fapi.binance.com': 56, 'hc-ping.com': 9}
liq-guard.py: OK
liq-guard.service: OK
adv3.py: OK
-rw-r--r-- 1 root root 1086 Nov 22 10:01 /etc/systemd/system/liq-guard.service
-rw------- 1 root root  558 Dec  5 18:35 /var/lib/liq-guard/service.log

/root/liq-guard-svc:
total 328
drwx------  2 root root   4096 Dec  5 18:39 .
drwx------ 33 root root   4096 Dec  5 18:33 ..
-rw-------  1 root root  51834 Dec  5 18:39 adv3.py
-rw-------  1 root root 266328 Dec  5 18:39 liq-guard.py
-rw-------  1 root root   1086 Nov 22 10:01 liq-guard.service
2026-12-05T18:39:19.552Z B-DEPLOY installed: WatchdogUSec=5min MainPID=0 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=[not set] MemoryPeak=36827136 ActiveState=inactive SubState=dead UnitFileState=enabled 
2026-12-05T18:39:20.523Z B-DEPLOY restarted; read in 60 s
2026-12-05T18:40:20.533Z B-DEPLOY G-UNIT read: WatchdogUSec=5min MainPID=724256 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=38170624 MemoryPeak=38432768 ActiveState=active SubState=running UnitFileState=enabled 
STATUS at 2026-12-05T18:40:00Z; started 2026-12-05T18:39:19Z; last_ok 2026-12-05T18:40:00Z; polls_ok 10; polls_err 0; positions 1; with_liquidation 1; watched 0; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-05T18:39:19Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 724256; version 3; trades_open 1; settling 0; history_done 2026-12-04T22:01:06Z; panel True; effects_ok True; adv3 True; history_skipped 0
STATUS journal files 15; events in the last two: {'acknowledged': 3, 'command': 10, 'details': 2, 'engaged': 4, 'engaged_end': 4, 'error': 1118, 'heartbeat': 1, 'history': 2, 'key': 11, 'level': 14, 'margin_added': 12, 'morning': 1, 'panel': 3, 'pushed': 13, 'start': 4, 'start_note': 3, 'stop': 4, 'tick': 252, 'trade_adopted': 1, 'trade_margin': 9}
STATUS errors in the last two by kind: panel HTTP 400 x1110, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2
2026-12-05T18:40:20.821Z B-DEPLOY G-UNIT PASS
2026-12-05T18:40:20.835Z B-DEPLOY G-LIVE read in 840 s
2026-12-05T18:54:20.867Z B-DEPLOY G-LIVE read: WatchdogUSec=5min MainPID=724256 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=6897664 MemoryPeak=38432768 ActiveState=active SubState=running UnitFileState=enabled 
STATUS at 2026-12-05T18:54:11Z; started 2026-12-05T18:39:19Z; last_ok 2026-12-05T18:54:10Z; polls_ok 180; polls_err 0; positions 1; with_liquidation 1; watched 0; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-05T18:39:19Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 724256; version 3; trades_open 1; settling 0; history_done 2026-12-04T22:01:06Z; panel True; effects_ok True; adv3 True; history_skipped 0
STATUS journal files 15; events in the last two: {'acknowledged': 3, 'command': 10, 'details': 2, 'engaged': 4, 'engaged_end': 4, 'error': 1118, 'heartbeat': 1, 'history': 2, 'key': 11, 'level': 14, 'margin_added': 12, 'morning': 1, 'panel': 3, 'pushed': 13, 'start': 4, 'start_note': 3, 'stop': 4, 'tick': 253, 'trade_adopted': 1, 'trade_margin': 9}
STATUS errors in the last two by kind: panel HTTP 400 x1110, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2
2026-12-05T18:54:21.161Z B-DEPLOY G-LIVE PASS
2026-12-05T18:54:21.162Z B-DEPLOY END exit=0
```

### 2.8 The unit after — `61-unit-after.log`, whole, with `prove.json` whole

```
2026-12-05T18:54:38.126119494Z
WatchdogUSec=5min
MainPID=724256
NRestarts=0
MemoryCurrent=6930432
MemoryPeak=38432768
ActiveState=active
SubState=running
UnitFileState=enabled
ActiveEnterTimestamp=Sat 2026-12-05 18:39:20 UTC
81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1  /root/liq-guard-svc/adv3.py
063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb  /root/liq-guard-svc/liq-guard.py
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
total 328
drwx------  2 root root   4096 Dec  5 18:39 .
drwx------ 33 root root   4096 Dec  5 18:33 ..
-rw-------  1 root root  51834 Dec  5 18:39 adv3.py
-rw-------  1 root root 266328 Dec  5 18:39 liq-guard.py
-rw-------  1 root root   1086 Nov 22 10:01 liq-guard.service

/var/lib/liq-guard:
total 56
drwx------  3 root root  4096 Dec  5 18:54 .
drwxr-xr-x 66 root root  4096 Dec  2 22:04 ..
drwx------  2 root root  4096 Dec  5 00:00 journal
-rw-------  1 root root   128 Dec  5 18:54 memory.json
-rw-------  1 root root  2058 Dec  5 18:39 prove.json
-rw-------  1 root root   598 Dec  5 18:39 service.log
-rw-------  1 root root   877 Dec  5 18:54 state.json
-rw-------  1 root root 21168 Dec  4 22:42 trades.jsonl
-rw-------  1 root root   489 Dec  5 18:54 trades-open.json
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
SERVE stop on SIGTERM
SERVE start: key True, positions read 1
SERVE stop on SIGTERM
SERVE start: key True, positions read 1
STATUS at 2026-12-05T18:54:11Z; started 2026-12-05T18:39:19Z; last_ok 2026-12-05T18:54:10Z; polls_ok 180; polls_err 0; positions 1; with_liquidation 1; watched 0; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-05T18:39:19Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 724256; version 3; trades_open 1; settling 0; history_done 2026-12-04T22:01:06Z; panel True; effects_ok True; adv3 True; history_skipped 0
STATUS journal files 15; events in the last two: {'acknowledged': 3, 'command': 10, 'details': 2, 'engaged': 4, 'engaged_end': 4, 'error': 1118, 'heartbeat': 1, 'history': 2, 'key': 11, 'level': 14, 'margin_added': 12, 'morning': 1, 'panel': 3, 'pushed': 13, 'start': 4, 'start_note': 3, 'stop': 4, 'tick': 253, 'trade_adopted': 1, 'trade_margin': 9}
STATUS errors in the last two by kind: panel HTTP 400 x1110, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2
status exit=0
{"at": "2026-12-05T18:39:19Z", "code_sha256": "063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb", "gates": [{"detail": "9 credentials of their form, 0600, root's; the dead-man set; side applications 2", "gate": "G-CRED", "pass": true}, {"detail": "Binance's clock less this host's: 21 ms", "gate": "G-TIME", "pass": true}, {"detail": "enableFixApiTrade False, enableFixReadOnly False, enableFutures False, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False", "gate": "G-KEY", "pass": true}, {"detail": "/fapi/v3/positionRisk served; open positions 1, with a liquidation price 1, with an entry price 1", "gate": "G-POS", "pass": true}, {"detail": "leverage brackets of one held symbol: 11", "gate": "G-BRACKET", "pass": true}, {"detail": "the account's totals served and parsed", "gate": "G-ACCOUNT", "pass": true}, {"detail": "open algo and plain orders served; stop and take-profit orders read 0", "gate": "G-ORDERS", "pass": true}, {"detail": "one symbol's fills of 7 days 7, realized PnL rows 173, liquidation orders 0, daily candles 249; ADV-3 loaded at its SHA-256 and its state read", "gate": "G-HIST", "pass": true}, {"detail": "the user key and 3 application tokens validated", "gate": "G-PUSH", "pass": true}, {"detail": "getMe and one message to the pinned chat", "gate": "G-TG", "pass": true}, {"detail": "the Boss answered yes to «Детали» of 1 positions in 1 messages after 110 s", "gate": "G-SEE", "pass": true}, {"detail": "four examples, two through 2 side applications; the Boss answered yes after 75 s", "gate": "G-LOOK", "pass": true}, {"detail": "acknowledged after 44 s", "gate": "G-ALARM", "pass": true}, {"detail": "the dead-man's ping answered OK", "gate": "G-HC", "pass": true}], "pass": true, "requests": {"api.binance.com": 1, "api.pushover.net": 10, "api.telegram.org": 48, "fapi.binance.com": 56, "hc-ping.com": 9}}

exit=0
```

**G-PANEL, read by eye:**
- At G-UNIT, `60-deploy.log`'s line `STATUS errors in the last two by kind:` names `panel HTTP 400 x1110`.
- At G-LIVE, the same line names `panel HTTP 400 x1110`: the same count.
- In `status`'s events, `'panel'` reads `1` at §0.3 and §3 step 9, under the running code. It reads `3` at G-UNIT,
  G-LIVE and after: two `panel` events of the new code.

### 2.9 G-PRINT on the logs — `62-print.log`, whole

```
2026-12-05T18:54:44.472737941Z
SCAN /root/tz69-work/logs/00-ready.log: 140 bytes, nothing found
SCAN /root/tz69-work/logs/01-stage.log: 649 bytes, nothing found
SCAN /root/tz69-work/logs/02-fingerprint.log: 16049 bytes, nothing found
SCAN /root/tz69-work/logs/03-host-gate.log: 3859 bytes, nothing found
SCAN /root/tz69-work/logs/04-number.log: 1970 bytes, nothing found
SCAN /root/tz69-work/logs/10-worktree.log: 463 bytes, nothing found
SCAN /root/tz69-work/logs/11-push.log: 639 bytes, nothing found
SCAN /root/tz69-work/logs/12-pr.log: 63 bytes, nothing found
SCAN /root/tz69-work/logs/20-checker-selftest.log: 19535 bytes, nothing found
SCAN /root/tz69-work/logs/21-guard-selftest.log: 10275 bytes, nothing found
SCAN /root/tz69-work/logs/22-scratch.log: 1276 bytes, nothing found
SCAN /root/tz69-work/logs/23-reclaim-scratch.log: 944 bytes, nothing found
SCAN /root/tz69-work/logs/24-status-before.log: 1015 bytes, nothing found
SCAN /root/tz69-work/logs/59-deploy-start.log: 140 bytes, nothing found
SCAN /root/tz69-work/logs/60-deploy.log: 5951 bytes, nothing found
SCAN /root/tz69-work/logs/61-unit-after.log: 5706 bytes, nothing found
SCAN /root/tz69-work/logs/62-print.log: 1145 bytes, nothing found
G-PRINT PASS: 17 files, 13 values sought - credentials 9, the host's IPv4 addresses 4; found 0
exit=0
```

### 2.10 The instants, and the Boss's answers, as the logs carry them

| what | when (UTC, 2026-12-05) | source |
|---|---|---|
| B-DEPLOY started | 18:35:22.96 | `59-deploy-start.log` |
| the running code stopped | 18:35:24.197 | `60-deploy.log` |
| G-SEE answered «да» | 110 s after its ask | the gate's line |
| G-LOOK answered «да» | 75 s after its ask | the gate's line |
| G-ALARM acknowledged | 44 s after the alarm | the gate's line |
| the new code installed | 18:39:19.552 | `60-deploy.log` |
| the new code started | 18:39:20 UTC | `ActiveEnterTimestamp`, `61-unit-after.log` |
| G-UNIT PASS | 18:40:20.821 | `60-deploy.log` |
| G-LIVE PASS | 18:54:21.161 | `60-deploy.log` |
| B-DEPLOY END exit=0 | 18:54:21.162 | `60-deploy.log` |

The running code stopped at 18:35:24 and the new code started at 18:39:20, about 236 s later. In that time the prove
read the positions and called their stages itself (TZ §1.6).

`MemAvailable` was read at: the first readiness read, `241,164,288`; `00-ready.log`, `240,914,432`; the host gate,
`223,232` kB, which is `228,589,568` bytes; and B-DEPLOY's read 1, `259,477,504`.

---

## 3. Publication

- **Branch:** `tz-69-liq-guard-v3-panel`, commit `175d0fd4df7acbe66c03128a85c8e5fc7c6171d4`. On `origin` it is at
  the worktree's `HEAD` (`11-push.log`). Its parent is `main` at `08a53ec`.
- **Pull request:** #64, https://github.com/seahomebatumi-ai/btc-5m-twap/pull/64, against `main`. It is open and
  not merged.
- **Numstat, myers, `origin/main` to the branch:** `46 12 guard/liq-guard.py`, `3323 0 research/tz69-liq-guard-v3-panel.py`.
- **No Release:** no file of this run is held by a Release (map §7 item 167).
- **`b-deploy.sh`:** SHA-256 `37aeaff6e4018bad5eb0ddb07e9da0e1c2c428e3f05c9b9f1753f4690bfad561`, 9,001 bytes. It was
  never committed. B-RECLAIM-OWN below made its forensic copy,
  `/root/btc-forensics/tz69-work--stage--b-deploy.sh`.

**Contract §4.2's self-check**, run before the report's commit, at `origin/main` `08a53ec`:

```
$ git rev-list origin/main | grep -c 175d0fd4df7acbe66c03128a85c8e5fc7c6171d4
0
$ git diff --name-only origin/main origin/tz-69-liq-guard-v3-panel
guard/liq-guard.py
research/tz69-liq-guard-v3-panel.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
```

The third command printed nothing.

**B-RECLAIM-OWN (§9)** ran in the session with this report drafted and before G-PRINT read it. Its output, quoted
whole from the session:

```
$ (cd /root/tz69-work && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz69-work/wt/research/tz69-liq-guard-v3-panel.py reclaim /root/tz69-work); echo "reclaim exit=$?"
[2026-12-05T18:56:32Z] reclaim: /root/tz69-work/wt skipped: no file but its HEAD's, and HEAD 175d0fd4df7acbe66c03128a85c8e5fc7c6171d4 is its upstream's
[2026-12-05T18:56:32Z] R copied 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 /root/btc-forensics/tz69-work--first--adv3.py
[2026-12-05T18:56:32Z] R copied 570cdfe088f2dbdc4d0e5550c32d8368ec82840d365f90acfba88e9d7b1d6658 /root/btc-forensics/tz69-work--first--liq-guard.py
[2026-12-05T18:56:32Z] R copied 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 /root/btc-forensics/tz69-work--first--liq-guard.service
[2026-12-05T18:56:32Z] R copied 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 /root/btc-forensics/tz69-work--inst--adv3.py
[2026-12-05T18:56:32Z] R copied 063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb /root/btc-forensics/tz69-work--inst--liq-guard.py
[2026-12-05T18:56:32Z] R copied 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 /root/btc-forensics/tz69-work--inst--liq-guard.service
[2026-12-05T18:56:32Z] R copied 3f984916cf0cf85321611d39cc21c9c1d2f13920193b69ad3844e3f214d7d15c /root/btc-forensics/tz69-work--logs--00-ready.log
[2026-12-05T18:56:32Z] R copied 9cf17a0628b6a26c2674d0ccea72ab10d5c2a53e7b276f321023db58d27f64f7 /root/btc-forensics/tz69-work--logs--01-stage.log
[2026-12-05T18:56:32Z] R copied 67edc609c46811a8b9689851574fa3ee413f3fb40128830c6e2bc8ee916bfc21 /root/btc-forensics/tz69-work--logs--02-fingerprint.log
[2026-12-05T18:56:32Z] R copied 115fe67675919c86cc94244119354e57942d4fbcf05349f72ee4d22ed026febf /root/btc-forensics/tz69-work--logs--03-host-gate.log
[2026-12-05T18:56:32Z] R copied 7c556fa4158472c34b7636ea9c80f5229719400191cde6e1e3a3139ff31159ed /root/btc-forensics/tz69-work--logs--04-number.log
[2026-12-05T18:56:32Z] R copied 57f1754273e2ea5403750b9794afc45ff391fade2c65469dc0204062379db31d /root/btc-forensics/tz69-work--logs--10-worktree.log
[2026-12-05T18:56:32Z] R copied c64b6176acd17b33db62904248fc7b988bf4df69e2370b3b56d7476245f08452 /root/btc-forensics/tz69-work--logs--11-push.log
[2026-12-05T18:56:32Z] R copied 5959012206d6822c7c8be4bae2938ede93fe9b140b3480be0e58a0f5dc0c2447 /root/btc-forensics/tz69-work--logs--12-pr.log
[2026-12-05T18:56:32Z] R copied d707ebf599678b883316c4285f5ebc07e130e103db23c36a347c3f190cd48d08 /root/btc-forensics/tz69-work--logs--20-checker-selftest.log
[2026-12-05T18:56:32Z] R copied ada9150539c72203d2abef3349ca193b2dd409e2109044be467fec1f77574eed /root/btc-forensics/tz69-work--logs--21-guard-selftest.log
[2026-12-05T18:56:32Z] R copied 979bb80518f7ad192da6a7eec89fc3bbe3ee87a36ec064c936e974442567ae0b /root/btc-forensics/tz69-work--logs--22-scratch.log
[2026-12-05T18:56:32Z] R copied b692d13915be8684ced38a7fb4a5631be7e3e3d267ace27364a4201f0779aca9 /root/btc-forensics/tz69-work--logs--23-reclaim-scratch.log
[2026-12-05T18:56:32Z] R copied cfe13f3891a06a8525b0d7367628391a87ecb302fb407131acf37e2760d8931b /root/btc-forensics/tz69-work--logs--24-status-before.log
[2026-12-05T18:56:32Z] R copied 67d432528ba66bf712608ca09e40859b5ddb4784a78ad12b569ac399a36112fd /root/btc-forensics/tz69-work--logs--59-deploy-start.log
[2026-12-05T18:56:32Z] R copied dbbb40dabfdf44cda7b831f745d88127ff49548682c16e652d863713c958b8ff /root/btc-forensics/tz69-work--logs--60-deploy.log
[2026-12-05T18:56:32Z] R copied 8ecd161e8a01af871e64b1a69c5bf99cd243d01bc5800d83964733e68dea2811 /root/btc-forensics/tz69-work--logs--61-unit-after.log
[2026-12-05T18:56:32Z] R copied 5bc60d148b6d18d9ca093cce4ad9058cdd89a1eb6703b619a63244508fc5ff8b /root/btc-forensics/tz69-work--logs--62-print.log
[2026-12-05T18:56:32Z] R copied 37aeaff6e4018bad5eb0ddb07e9da0e1c2c428e3f05c9b9f1753f4690bfad561 /root/btc-forensics/tz69-work--stage--b-deploy.sh
[2026-12-05T18:56:32Z] R copied 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 /root/btc-forensics/tz69-work--stage--advisor--adv3.py
[2026-12-05T18:56:32Z] R copied 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 /root/btc-forensics/tz69-work--stage--deploy--systemd--liq-guard.service
[2026-12-05T18:56:32Z] R copied 063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb /root/btc-forensics/tz69-work--stage--guard--liq-guard.py
[2026-12-05T18:56:32Z] R copied 4b6a5a67ca9f97a6a387e1db51e024cd92e9755197acbe270a8928918d3ea3ab /root/btc-forensics/tz69-work--stage--research--tz69-liq-guard-v3-panel.py
[2026-12-05T18:56:32Z] RECLAIM PASS: 28 files considered, 28 copied, 0 already held; the forensic store 3301 -> 3329 files
[2026-12-05T18:56:32Z] peak memory of this run: 35270656 bytes
[2026-12-05T18:56:32Z] refused by the hook: 0; lookups 0, requests 0
reclaim exit=0
$ cd /root/btc-5m-twap && git -C /root/btc-5m-twap worktree remove /root/tz69-work/wt; echo "exit=$?"
exit=0
$ rm -rf /root/tz69-work; echo "exit=$?"
exit=0
$ test -e /root/tz69-work; echo "exit=$?"
exit=1
$ git -C /root/btc-5m-twap worktree prune; git -C /root/btc-5m-twap worktree list
/root/btc-5m-twap       08a53ec [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
$ find /root/btc-forensics -type f | wc -l
3329
$ df -B1 --output=source,size,avail /var/lib/btc-recorder
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8703434752
```

`reclaim` made each copy by exclusive create and verified its hash itself. The stage's five files and the `inst`
copies read at §0.1's SHA-256, and the `first` copies at TZ-68's. Free space after the removals was
`8,703,434,752` bytes, above §9's `7,400,000,000`. The 17 logs' forensic copies are
`/root/btc-forensics/tz69-work--logs--*.log`, the checker's self-test log among them.

---

## 4. Gate

| gate | step | PASS when | read | result |
|---|---|---|---|---|
| READY | §0.0 | `ready=1` | the read's own line, by eye | **PASS** |
| STAGE | §0.1 | five lines `created`, each at its SHA-256 | asserted by §0.1's script | **PASS** |
| FINGERPRINT | §0.2 | §0.2's line | asserted by the checker | **PASS** |
| HOST | §0.3 | H1 to H5 | by eye, against §0.3's literals | **PASS** |
| NUMBER and REFS | §0.4 | `NUMBER PASS - 2 of 2`; no branch of this TZ on `origin` | asserted by the checker | **PASS** |
| BRANCH | §3 step 6 | one `created`, one `replaced the running code`; the push at `HEAD`; the numstat's two lines | the script's asserts; the push, `HEAD` and numstat by eye | **PASS** |
| C-SELF | §3 step 7 | `141` of `141`, the hook's refusals `5` | asserted by the checker | **PASS** |
| G-SELF | §3 step 7 | `SELFTEST PASS: 186 checks` | asserted by the guard | **PASS** |
| SCRATCH | §3 step 8 | every directory named earlier reclaimed and gone; none named live touched | `reclaim` asserted; `exit=0` and `exit=1` by eye, two of two | **PASS** |
| STATUS-BEFORE | §3 step 9 | `exit=0` and its errors-by-kind line printed | by eye | **PASS** |
| G-RUNNING | B-DEPLOY 1 | the running code at TZ-68's hashes, ADV-3's file beside it, its unit file equal | asserted by B-DEPLOY | **PASS** |
| G-MEM | B-DEPLOY 2 | `MemAvailable` ≥ `100,663,296` at one of five reads | asserted by B-DEPLOY: `259,477,504` at read 1 | **PASS** |
| G-STAGE | B-DEPLOY 3 | the new code's three files and the running code's three at their SHA-256 | asserted by B-DEPLOY | **PASS** |
| G-PROVE | B-DEPLOY 4 | `PROVE PASS: 14 gates of 14 passed`, `"pass": true` with this code's SHA-256 | asserted by the guard and B-DEPLOY | **PASS** |
| G-INSTALL | B-DEPLOY 5 | the three files at §0.1's SHA-256, the unit file equal, `loaded`, `enabled` | asserted by B-DEPLOY | **PASS** |
| G-UNIT | B-DEPLOY 6 | at 60 s, as §4 states | asserted by B-DEPLOY: `polls_ok 10` | **PASS** |
| G-LIVE | B-DEPLOY 7 | at 900 s, as §4 states | asserted by B-DEPLOY: `polls_ok 180` ≥ `150` | **PASS** |
| G-DEPLOY | §3 step 10 | `B-DEPLOY END exit=0` | by eye, from the log | **PASS** |
| G-AFTER | §3 step 11 | the unit `active`, `NRestarts` `0`; its files at §0.1's SHA-256; `service.log` `0600`; `prove.json` `"pass": true`; `status` `version 3`, `adv3 True` | by eye, from `61-unit-after.log` | **PASS** |
| G-PANEL | §3 step 11 | `panel HTTP 400`'s count at G-LIVE equal to its count at G-UNIT, or absent from both; a `panel` event of the new code | by eye: `x1110` and `x1110`; `panel` events `1` → `3` | **PASS** |
| G-PRINT | §3 steps 12 and 13 | `G-PRINT PASS` on every log, and on the report before it is committed | asserted by the guard's `scan` | **PASS** on the logs; on the report, its two lines given in the chat |

---

## 5. Validation

- **The guard's self-test, the TZ's §7:** `SELFTEST PASS: 186 checks`, each an `assert` that ends the run.
  - It ran on the stage's bytes, `063f22b3…`, under Python 3.12.3, and exited `0` (`21-guard-selftest.log`).
  - Its stand-ins kept it off the network. Its Telegram stand-in refuses the edit of a message sent with the reply
    keyboard.
  - It loaded ADV-3 from the stage's `advisor/adv3.py`.
  - It ran `secrets` at a pseudo-terminal of its own and removed its temporary tree.
  - The count `186` is the self-test's own. This run did not count it a second time.
- **The checker's self-test:** `SELFTEST PASS: 141 checks, 141 passed; refused by the hook: 5, each a check's own`,
  asserted, exit `0` (`20-checker-selftest.log`).
- **The prove:** `PROVE PASS: 14 gates of 14 passed`. Each gate is asserted in `mode_prove`, and its record reads
  `"pass": true`.
- **Determinism:** this TZ produces no research output. The staged files are byte-equal to §0.1's SHA-256 at both
  writes, `stage` and `branch`, each asserted.

---

## 6. What could not be implemented as written

1. **G-PANEL's "a `panel` event of the new code" is read from a count, not from the event's content.** `status`
   prints the number of `panel` events in the journal's last two files, not their kind. The TZ allows the journal to
   be read by the guard's modes alone, so the `remade` event itself was not printed. The count went from `1` under
   the running code to `3` at G-UNIT, and it did not change after. The refusals stopped at `1110`. Read by eye.
2. **The first refusal under the new code.** `panel HTTP 400` went from `x1109` at §3 step 9 to `x1110` at G-UNIT.
   This is the one refusal §1.3 expects: the new code's first attempt to edit the panel that the running code had
   pinned. Recorded, not judged. Between G-UNIT and G-LIVE the count did not change.
3. **§0.1's script ran from a heredoc in the session**, verbatim. For `branch`, the first line's two arguments were
   changed to `/root/tz69-work/wt branch`, as §3 step 6 says. Each run's output went to its log, followed by an
   `exit=` line.
4. **`04-number.log` also carries the `git fetch`'s own `fetch exit=0` line,** in front of the two modes.
5. **B-RECLAIM-SCRATCH's `reclaim` lines and its removals ran in two commands.** First the two `reclaim` runs, each
   with its `exit=0`, then `rm -rf` and `test -e` for each directory. Each `reclaim` printed `RECLAIM PASS` before
   its directory was removed. Nothing was refused.
6. **`59-deploy-start.log` carries a `date` line in front of `systemd-run`'s output.**
7. **Some gates were read by eye.** These were READY, HOST (H1 to H5), BRANCH's push, `HEAD` and numstat,
   SCRATCH's `exit=` lines, STATUS-BEFORE, G-DEPLOY, G-AFTER and G-PANEL. Each was read against §4's literals, and
   each is named so in §4.
8. **The instant of the new code's start is given to the second.** systemd's `ActiveEnterTimestamp` reads
   `18:39:20 UTC`. The guard's own `status` reads `started 2026-12-05T18:39:19Z`. B-DEPLOY's `installed` line is at
   18:39:19.552 and its `restarted` line at 18:39:20.523.
9. **`61-unit-after.log` carries a `date` line, a `status exit=0` line after `status`, and a last `exit=0` that is
   an `echo`'s.** That `echo` ends the JSON's line after `cat`, so the last `exit=0` carries no step's result.
10. **`62-print.log` was scanned by the run that wrote it.** The shell glob named it after the shell had opened it,
    so `scan` read it while it held only the lines written up to then. Its own final line, `G-PRINT PASS`, was
    written after that read.

Nothing else. The classifier refused no block, the Boss ran no block, and no second B-DEPLOY ran.
