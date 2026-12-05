# TZ-68 — the liquidation guard refined, version 3 kept, replacing the running third version on the capture host — REPORT

**Status: G-DEPLOY PASS. `B-DEPLOY END exit=0` at 17:23:51.934 UTC on 2026-12-05. The refined code of
`liq-guard.service`, still version `3`, is installed, enabled and running on the capture host since 17:08:51 UTC
(systemd's `ActiveEnterTimestamp`), MainPID `711998`, `NRestarts` `0`. ADV-3's frozen file was installed again at its
own map §0 bytes and the unit file was not touched. Before the refined code started, it proved every request path it
uses: G-PROVE PASS, fourteen gates of fourteen. The Boss answered «да» to «Детали» of his own positions, now without
the ADV-3 line, after 138 s; «да» to the four examples after 84 s; and acknowledged the test alarm in Pushover after
21 s. The running code stopped at 17:04:40.845; from then until the refined code started, the prove itself read the
positions and called their stages.**

- **Every gate before B-DEPLOY passed:**
  - READY `ready=1`.
  - §0.1's script staged five files `created`, then wrote the branch's one `created` and one `replaced the running
    code`, each at §0.1's SHA-256.
  - FINGERPRINT PASS, revision `2026-12-05-a`, 80 of 80 `frozen` rows equal.
  - Host gate H1 to H5. The running third version ran at TZ-66's hashes beside ADV-3's file, its unit file equal to
    its copy, its six required credentials `0600`, root's, and `status` printed `version 3`.
  - NUMBER PASS 2 of 2. Refs read 347 lines, and `refs/heads/tz-68-liq-guard-v3-clean` was absent before the push.
  - The branch was pushed at `64eba926122cce1e098b955e6fa575a8b4a4cacc`. Its numstat was exactly
    `140 49 guard/liq-guard.py` and `3323 0 research/tz68-liq-guard-v3-clean.py`. Pull request #63 is open.
  - The checker's `SELFTEST PASS: 141 checks, 141 passed; refused by the hook: 5, each a check's own`.
  - The guard's `SELFTEST PASS: 183 checks`.
  - SCRATCH: three earlier session directories reclaimed and gone, each `RECLAIM PASS`, `exit=0`, `exit=1`. Three live
    directories untouched besides this session's own.
  - STATUS-BEFORE: `exit=0`, and the line `STATUS errors in the last two by kind: panel HTTP 400 x1033, telegram other
    x4, telegram HTTP 429 x2, telegram HTTP 502 x2`; `history_done 2026-12-04T22:01:06Z`, `history_skipped None`.
- **B-DEPLOY, every step PASS** (`60-deploy.log`, §2.7):
  - the host; G-RUNNING, the running code installed at TZ-66's three hashes, its unit file equal by `cmp`; G-MEM at
    the first read, `206,675,968` bytes against `100,663,296`; G-STAGE, the refined code's three files and the running
    code's three, every `sha256sum -c` line `OK`;
  - **G-PROVE PASS: 14 gates of 14**:
    - G-CRED: 9 credentials, the dead-man set, side applications 2.
    - G-TIME: `16` ms.
    - G-KEY: `enableReading True`, `ipRestrict True`, every other permission `False`.
    - G-POS: one open position, with a liquidation price and an entry price.
    - G-BRACKET; G-ACCOUNT; G-ORDERS.
    - G-HIST: fills 7, realized PnL rows 173, liquidation orders 0, daily candles 249, ADV-3 loaded at its SHA-256.
    - G-PUSH: the user key and 3 application tokens.
    - G-TG; G-SEE (138 s); G-LOOK (84 s); G-ALARM (21 s); G-HC.
  - **G-INSTALL:** the guard, its unit file and ADV-3's file at §0.1's SHA-256 in `/root/liq-guard-svc/`, the unit
    file equal by `cmp`, `loaded`, `enabled`, `service.log` `-rw-------`;
  - **G-UNIT PASS** at 60 s:
    - systemd: `active`, `running`, `NRestarts=0`, `enabled`, `WatchdogUSec=5min`.
    - the guard: `key_ok True`, `blind False`, `polls_ok 8`, `version 3`, `adv3 True`, `history_skipped 0`.
    - its start line `SERVE start: key True, positions read …` found by B-DEPLOY's `grep -q`; `service.log` `600`.
  - **G-LIVE PASS** at 900 s:
    - systemd: `active`, `running`, `NRestarts=0`, the same MainPID `711998`.
    - the guard: `key_ok True`, `blind False`, `polls_ok 180`, `polls_err 0`, `disk_faults 0`, `version 3`,
      `adv3 True`, `history_skipped 0`.
- **The unit after** (§3 step 11, `61-unit-after.log`): 
  - systemd: `active`, `running`, `NRestarts=0`, `enabled`, `WatchdogUSec=5min`, `MemoryPeak` `36,827,136` bytes.
  - files: `/root/liq-guard-svc/liq-guard.py` at `570cdfe0…`, `adv3.py` at `81ef0112…`, the unit file's copy and
    `/etc/systemd/system/liq-guard.service` at `11bff792…` — §0.1's SHA-256; `service.log` `-rw-------`.
  - `prove.json`: `"pass": true` with `code_sha256` `570cdfe0…`, at `2026-12-05T17:08:49Z`.
  - `status`: `version 3`, `adv3 True`, `polls_ok 180`, `polls_err 0`, `history_skipped 0`.
- **The errors by kind** (`status`, the journal's last two files; recorded, not judged):

  | read | errors by kind |
  |---|---|
  | §3 step 9, the running code, before the replacement | `panel HTTP 400 x1033, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2` |
  | G-UNIT, the refined code at 60 s | `panel HTTP 400 x1034, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2` |
  | G-LIVE, at 900 s | `panel HTTP 400 x1048, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2` |
  | §3 step 11, after | `panel HTTP 400 x1048, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2` |

  **What failed:** almost every error of the running code was of one kind, `panel HTTP 400`: a request of the
  guard's `panel` step answered `400` by Telegram, journaled once a minute. The history was not the step that
  repeated: `history_done` read `2026-12-04T22:01:06Z` at every read of this run, and the refined code's
  `history_skipped` read `0`. Under the refined code, `panel HTTP 400` rose from `1034` at G-UNIT to `1048` at G-LIVE, `14` in the
  `14` minutes between them: the same one a minute. The other kinds did not change during this run.
- **G-PRINT** on every log: `G-PRINT PASS: 17 files, 13 values sought - credentials 9, the host's IPv4 addresses 4; found 0`. The scan of this report is given to the Boss in the chat (§3 step 13).

The Executor ran every block in the session. The classifier refused nothing, the Boss ran no block, and no second
B-DEPLOY ran. The Executor runs Claude Opus 5.5, the model the TZ names.

---

## 0. Fingerprint

Revision read in `SYSTEM-MAP.md` §0: **`2026-12-05-a`**, equal to the TZ header's. Anchors, map §0 against the TZ
header — all six equal; `A2`, `A4`, `A5` and `A6` re-derived from the files by `fingerprint`:

| anchor | map §0 | TZ header | re-derived |
|---|---|---|---|
| `A1` | `229a944f2d51` | `229a944f2d51` | — |
| `A2` | `6c5089330629` | `6c5089330629` | `6c5089330629` equal |
| `A3` | `0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable` | the same | — |
| `A4` | `6ac6e10aeabc` | `6ac6e10aeabc` | `6ac6e10aeabc` equal |
| `A5` | `0f6c90451cbd` | `0f6c90451cbd` | `0f6c90451cbd` equal |
| `A6` | `729f0bcdbee3` | `729f0bcdbee3` | `729f0bcdbee3` equal |

`C fingerprint 02-fingerprint`, at 17:03:26 UTC on `main` at `0bb0239b71dd06c69687d6cb9b165d472f61dcce`:

```
FINGERPRINT PASS: revision 2026-12-05-a; anchors 6 of 6, 4 re-derived; rows 83: frozen 80 of 80 equal, tracked 2, reported 1; the signing page on main equal to TZ-50's Appendix B
```

Every file of the map's §0 table, and the map itself, as `fingerprint` read them (`wc -l`, bytes, SHA-256; the
state the map assigns and the result), 83 rows:

| file | lines | bytes | SHA-256 | state | result |
|---|---|---|---|---|---|
| `SYSTEM-MAP.md` | 1,225 | 323,485 | `6f3db37e0a22defb1ca86ac8360e143f84fb5a912a1a95cacbc9e427f2831c70` | reported | — |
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
| `guard/liq-guard.py` | 4,568 | 257,328 | `2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a` | frozen | equal |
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

- **This TZ**, `CryptoTZ/TZ-68-liq-guard-v3-clean.md`, 5,191 lines, read on `main` at `0bb0239`; its Appendices A and
  B extracted by §0.1's script, each by its fence.
- **From `main` by `git show`:** `research/tz66-liq-guard-v3.py` (the base, 188,377 bytes,
  `9dc28d63…`, asserted), `deploy/systemd/liq-guard.service` (`11bff792…`) and `advisor/adv3.py` (`81ef0112…`).
- **The five staged files** (`01-stage.log`):

  | file | lines | bytes | SHA-256 |
  |---|---|---|---|
  | `research/tz68-liq-guard-v3-clean.py` | 3,323 | 188,399 | `11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7` |
  | `guard/liq-guard.py` | 4,659 | 263,897 | `570cdfe088f2dbdc4d0e5550c32d8368ec82840d365f90acfba88e9d7b1d6658` |
  | `deploy/systemd/liq-guard.service` | 30 | 1,086 | `11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157` |
  | `advisor/adv3.py` | 895 | 51,834 | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
  | `b-deploy.sh` | 149 | 9,000 | `37da6a0361a7c53e18835edb3dfb5a3467cc5730182f2bc162651137a2799a4b` |

- **The running code on the host**, before the replacement: `/root/liq-guard-svc/liq-guard.py` at
  `2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a`, `adv3.py` at `81ef0112…`, both unit files at
  `11bff792…` (`03-host-gate.log`).
- **The guard's record**, `/var/lib/liq-guard/`, read by the guard's `status` alone, and by B-DEPLOY's reads of six
  fields of `state.json` and two of `prove.json`. The journal, `trades.jsonl`, `trades-open.json` and `memory.json`
  were read by the guard's modes alone; no line of them is printed.
- **Binance, Pushover, Telegram and healthchecks.io** were reached by the prove and by the running unit alone, under
  the TZ's written authorization: the prove's requests, as it counted them, `api.binance.com` 1, `fapi.binance.com`
  58, `api.pushover.net` 8, `api.telegram.org` 54, `hc-ping.com` 9.
- **Nothing was re-collected.** This TZ reads no dataset.

---

## 2. Measurements

### 2.1 The readiness and the host gate — `00-ready.log` and `03-host-gate.log`, whole

The host gate's eighth line from its end gives the global IPv4 addresses **counted** (`4`); no address is printed.

```
ready=1: 8845008896 bytes free on /var/lib, 7450000000 needed; MemAvailable 241115136, 100663296 needed; at 1796490197 2026-12-05T17:03:17Z
```

```
Sat Dec  5 05:03:32 PM UTC 2026
2026-08-02 07:24:32
1
MemTotal:         978640 kB
MemAvailable:     193848 kB
SwapTotal:       3174396 kB
SwapFree:        2577192 kB
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8844066816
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

MainPID=565072
NRestarts=0
Id=liq-guard.service
LoadState=loaded
ActiveState=active
SubState=running
UnitFileState=enabled
2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a  /root/liq-guard-svc/liq-guard.py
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
total 316
drwx------  2 root root   4096 Dec  4 22:01 .
drwx------ 33 root root   4096 Dec  5 17:03 ..
-rw-------  1 root root  51834 Dec  4 22:01 adv3.py
-rw-------  1 root root 257328 Dec  4 22:01 liq-guard.py
-rw-------  1 root root   1086 Nov 22 10:01 liq-guard.service

/var/lib/liq-guard:
total 56
drwx------  3 root root  4096 Dec  5 17:03 .
drwxr-xr-x 66 root root  4096 Dec  2 22:04 ..
drwx------  2 root root  4096 Dec  5 00:00 journal
-rw-------  1 root root   128 Dec  5 17:03 memory.json
-rw-------  1 root root  2061 Dec  4 22:01 prove.json
-rw-------  1 root root   474 Dec  4 22:01 service.log
-rw-------  1 root root   857 Dec  5 17:03 state.json
-rw-------  1 root root 21168 Dec  4 22:42 trades.jsonl
-rw-------  1 root root   496 Dec  5 17:03 trades-open.json
STATUS at 2026-12-05T17:03:19Z; started 2026-12-04T22:01:03Z; last_ok 2026-12-05T17:03:18Z; polls_ok 13707; polls_err 0; positions 1; with_liquidation 1; watched 0; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-05T16:01:07Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 565072; version 3; trades_open 1; settling 0; history_done 2026-12-04T22:01:06Z; panel True; effects_ok True; adv3 True
STATUS journal files 15; events in the last two: {'acknowledged': 3, 'command': 8, 'details': 2, 'engaged': 4, 'engaged_end': 4, 'error': 1041, 'heartbeat': 1, 'history': 2, 'key': 9, 'level': 14, 'margin_added': 12, 'morning': 1, 'panel': 1, 'pushed': 13, 'start': 2, 'start_note': 1, 'stop': 2, 'tick': 243, 'trade_adopted': 1, 'trade_margin': 9}
global IPv4 addresses: 4
/usr/sbin/ip
/usr/bin/df
/usr/bin/systemd-run
/usr/bin/install
/usr/bin/cmp
/usr/bin/sha256sum
/usr/bin/stat
```

- **H1** one manifest path. **H2** `/dev/vda2`, `31612203008`, `grep -c` `8`. **H3** `3.12.3`.
- **H4** `liq-guard.service` `loaded`, `enabled`, `active`; the guard `2e1627e1…`, `adv3.py` `81ef0112…`, both unit
  files `11bff792…`; `/etc/liq-guard` holds the six required files, each `-rw-------` root's (and three optional:
  `hc-url`, `pushover-long`, `pushover-short`); `status` `version 3`.
- **H5** four global IPv4 addresses counted; the seven commands found.

### 2.2 The stage, the number and the refs — `01-stage.log` and `04-number.log`, whole

```
2026-12-05T17:03:24.472539225Z
/root/tz68-work/stage/research/tz68-liq-guard-v3-clean.py 3323 188399 11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7 created
/root/tz68-work/stage/guard/liq-guard.py 4659 263897 570cdfe088f2dbdc4d0e5550c32d8368ec82840d365f90acfba88e9d7b1d6658 created
/root/tz68-work/stage/deploy/systemd/liq-guard.service 30 1086 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 created
/root/tz68-work/stage/advisor/adv3.py 895 51834 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 created
/root/tz68-work/stage/b-deploy.sh 149 9000 37da6a0361a7c53e18835edb3dfb5a3467cc5730182f2bc162651137a2799a4b created
exit=0
```

```
2026-12-05T17:03:36.812459387Z
exit=0
2026-12-05T17:03:37.233023055Z
[2026-12-05T17:03:37Z] origin/main 0bb0239b71dd06c69687d6cb9b165d472f61dcce: 153 paths under CryptoTZ/ and CryptoReports/; of the number TZ-68-: ['CryptoTZ/TZ-68-liq-guard-v3-clean.md'] and []
[2026-12-05T17:03:37Z] NUMBER PASS - 2 of 2
[2026-12-05T17:03:37Z] peak memory of this run: 34746368 bytes
[2026-12-05T17:03:37Z] refused by the hook: 0; lookups 0, requests 0
exit=0
2026-12-05T17:03:37.376663785Z
[2026-12-05T17:03:37Z] REF 0bb0239b71dd06c69687d6cb9b165d472f61dcce	HEAD
[2026-12-05T17:03:37Z] REF 0bb0239b71dd06c69687d6cb9b165d472f61dcce	refs/heads/main
[2026-12-05T17:03:37Z] REFS HEAD                                     1
[2026-12-05T17:03:37Z] REFS refs/heads/main                          1
[2026-12-05T17:03:37Z] REFS refs/heads/tz-*                          38
[2026-12-05T17:03:37Z] REFS refs/pull/*/head                         61
[2026-12-05T17:03:37Z] REFS refs/tags/pairbook-streams-*             59
[2026-12-05T17:03:37Z] REFS refs/tags/rewardbook-streams-*           177
[2026-12-05T17:03:37Z] REFS refs/tags/tz-01a-dataset                 1
[2026-12-05T17:03:37Z] REFS refs/tags/tz-01a-dataset^{}              1
[2026-12-05T17:03:37Z] REFS refs/tags/tz-27-pairbook-streams         1
[2026-12-05T17:03:37Z] REFS refs/tags/tz-27-pairbook-streams^{}      1
[2026-12-05T17:03:37Z] REFS refs/tags/tz-44-l0-inputs                1
[2026-12-05T17:03:37Z] REFS refs/tags/tz-45-l0-rule-w-inputs         1
[2026-12-05T17:03:37Z] REFS refs/tags/tz-56a-k0-inputs               1
[2026-12-05T17:03:37Z] REFS refs/tags/tz-57-k0-poly-inputs           1
[2026-12-05T17:03:37Z] REFS refs/tags/tz-62-km0-inputs               1
[2026-12-05T17:03:37Z] REFS refs/tags/tz-63a-k2-records              1
[2026-12-05T17:03:37Z] REFS 347 lines; refs/heads/tz-68-liq-guard-v3-clean absent
[2026-12-05T17:03:37Z] peak memory of this run: 34861056 bytes
[2026-12-05T17:03:37Z] refused by the hook: 0; lookups 0, requests 0
exit=0
```

### 2.3 The branch — `10-worktree.log`, `11-push.log` and `12-pr.log`, whole

```
2026-12-05T17:03:42.275883733Z
Preparing worktree (new branch 'tz-68-liq-guard-v3-clean')
branch 'tz-68-liq-guard-v3-clean' set up to track 'origin/main'.
HEAD is now at 0bb0239 Add files via upload
exit=0
/root/tz68-work/wt/research/tz68-liq-guard-v3-clean.py 3323 188399 11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7 created
/root/tz68-work/wt/guard/liq-guard.py 4659 263897 570cdfe088f2dbdc4d0e5550c32d8368ec82840d365f90acfba88e9d7b1d6658 replaced the running code
exit=0
```

```
2026-12-05T17:03:47.102719715Z
exit=0
remote: 
remote: Create a pull request for 'tz-68-liq-guard-v3-clean' on GitHub by visiting:        
remote:      https://github.com/seahomebatumi-ai/btc-5m-twap/pull/new/tz-68-liq-guard-v3-clean        
remote: 
To https://github.com/seahomebatumi-ai/btc-5m-twap.git
 * [new branch]      tz-68-liq-guard-v3-clean -> tz-68-liq-guard-v3-clean
branch 'tz-68-liq-guard-v3-clean' set up to track 'origin/tz-68-liq-guard-v3-clean'.
exit=0
64eba926122cce1e098b955e6fa575a8b4a4cacc	refs/heads/tz-68-liq-guard-v3-clean
64eba926122cce1e098b955e6fa575a8b4a4cacc
140	49	guard/liq-guard.py
3323	0	research/tz68-liq-guard-v3-clean.py
```

```
2026-12-05T17:03:55.972909426Z
https://github.com/seahomebatumi-ai/btc-5m-twap/pull/63
exit=0
```

### 2.4 The self-tests — `20-checker-selftest.log`'s last lines and `21-guard-selftest.log`, whole

`20-checker-selftest.log`, its last eight lines of 206:

```
[2026-12-05T17:04:03Z] MemAvailable read 1: 2 bytes, floor 1
[2026-12-05T17:04:03Z] available on /: 5 bytes, floor 6
[2026-12-05T17:04:03Z] ok   the floors: a disk under its floor BLOCKS
[2026-12-05T17:04:03Z] ok   the temporary tree removed
[2026-12-05T17:04:03Z] SELFTEST PASS: 141 checks, 141 passed; refused by the hook: 5, each a check's own
[2026-12-05T17:04:03Z] peak memory of this run: 35663872 bytes
[2026-12-05T17:04:03Z] refused by the hook: 5; lookups 0, requests 18
exit=0
```

```
2026-12-05T17:04:03.972180278Z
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
SCAN /tmp/liq-guard-selftest-4yt8vl7m/clean.log: 60 bytes, nothing found
G-PRINT PASS: 1 files, 9 values sought - credentials 8, the host's IPv4 addresses 1; found 0
SCAN /tmp/liq-guard-selftest-4yt8vl7m/clean.log: 60 bytes, nothing found
SCAN /tmp/liq-guard-selftest-4yt8vl7m/dirty.log: 69 bytes, host-ipv4-1 1, pushover-token 1, tg-chat 1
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
SELFTEST PASS: 183 checks
exit=0
```

### 2.5 The scratch — `22-scratch.log` and `23-reclaim-scratch.log`, whole

```
2026-12-05T17:04:12.475441816Z
[2026-12-05T17:04:12Z] running 710109 started 2026-12-05T16:59:01Z claude
[2026-12-05T17:04:12Z] running 710121 started 2026-12-05T16:59:03Z claude
[2026-12-05T17:04:12Z] running 710143 started 2026-12-05T16:59:19Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-05T17:04:12Z] running 710166 started 2026-12-05T16:59:20Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-05T17:04:12Z] running 710682 started 2026-12-05T17:02:55Z /usr/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe
[2026-12-05T17:04:12Z] 1025d5b9-77f5-5daa-a28e-3c219fd1f5d6 born 2026-12-05T16:59:21Z: live, process [710109, 710121, 710143, 710166]
[2026-12-05T17:04:12Z] 2b418511-bd38-447f-b60d-b15bc220b1e2 born 2026-12-05T17:02:55Z: live, process [710682]
[2026-12-05T17:04:12Z] 49807fda-8f66-4ea5-a169-3f25004a85a5 born 2026-12-04T21:44:59Z: earlier
[2026-12-05T17:04:12Z] 81c49ec4-d92f-499c-9016-cdca4b604f91 born 2026-12-04T12:36:15Z: earlier
[2026-12-05T17:04:12Z] b13002a6-69ec-5924-838b-1652bd1fb29f born 2026-12-04T21:44:59Z: earlier
[2026-12-05T17:04:12Z] c561adbf-57c7-4438-8705-1efbc4db15e8 born 2026-12-05T16:59:21Z: live, process [710109, 710121, 710143, 710166]
[2026-12-05T17:04:12Z] peak memory of this run: 34762752 bytes
[2026-12-05T17:04:12Z] refused by the hook: 0; lookups 0, requests 0
exit=0
```

```
2026-12-05T17:04:23.261940894Z
[2026-12-05T17:04:23Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/49807fda-8f66-4ea5-a169-3f25004a85a5, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-05T17:04:23Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3273 -> 3273 files
[2026-12-05T17:04:23Z] peak memory of this run: 35024896 bytes
[2026-12-05T17:04:23Z] refused by the hook: 0; lookups 0, requests 0
exit=0
exit=1
2026-12-05T17:04:23.424692737Z
[2026-12-05T17:04:23Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/81c49ec4-d92f-499c-9016-cdca4b604f91, an earlier session's directory of 0 files: nothing of it is kept
[2026-12-05T17:04:23Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3273 -> 3273 files
[2026-12-05T17:04:23Z] peak memory of this run: 35024896 bytes
[2026-12-05T17:04:23Z] refused by the hook: 0; lookups 0, requests 0
exit=0
exit=1
2026-12-05T17:04:23.557157435Z
[2026-12-05T17:04:23Z] reclaim: /tmp/claude-0/-root-btc-5m-twap/b13002a6-69ec-5924-838b-1652bd1fb29f, an earlier session's directory of 6 files: nothing of it is kept
[2026-12-05T17:04:23Z] RECLAIM PASS: 0 files considered, 0 copied, 0 already held; the forensic store 3273 -> 3273 files
[2026-12-05T17:04:23Z] peak memory of this run: 35160064 bytes
[2026-12-05T17:04:23Z] refused by the hook: 0; lookups 0, requests 0
exit=0
exit=1
```

### 2.6 The running code's errors before the replacement — `24-status-before.log`, whole

```
2026-12-05T17:04:27.912083202Z
STATUS at 2026-12-05T17:04:23Z; started 2026-12-04T22:01:03Z; last_ok 2026-12-05T17:04:23Z; polls_ok 13720; polls_err 0; positions 1; with_liquidation 1; watched 0; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-05T16:01:07Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 565072; version 3; trades_open 1; settling 0; history_done 2026-12-04T22:01:06Z; panel True; effects_ok True; adv3 True; history_skipped None
STATUS journal files 15; events in the last two: {'acknowledged': 3, 'command': 8, 'details': 2, 'engaged': 4, 'engaged_end': 4, 'error': 1041, 'heartbeat': 1, 'history': 2, 'key': 9, 'level': 14, 'margin_added': 12, 'morning': 1, 'panel': 1, 'pushed': 13, 'start': 2, 'start_note': 1, 'stop': 2, 'tick': 244, 'trade_adopted': 1, 'trade_margin': 9}
STATUS errors in the last two by kind: panel HTTP 400 x1033, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2
exit=0
```

### 2.7 B-DEPLOY — `59-deploy-start.log` and `60-deploy.log`, whole

```
2026-12-05T17:04:39.530738883Z
Running as unit: tz68-deploy.service; invocation ID: db173c1888314b3dbf4ae86ba564237a
exit=0
2026-12-05T17:23:58.568053891Z
inactive
exit=4
```

```
2026-12-05T17:04:39.550Z B-DEPLOY BEGIN pid 711315
2026-12-05T17:04:39.656Z B-DEPLOY host: a manifest found; /dev/vda2 31612203008; runtime.jsonl names e3975b5 8 times
liq-guard.py: OK
liq-guard.service: OK
adv3.py: OK
2026-12-05T17:04:39.672Z B-DEPLOY the running code installed: WatchdogUSec=5min MainPID=565072 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=9510912 MemoryPeak=41598976 ActiveState=active SubState=running UnitFileState=enabled 
2026-12-05T17:04:39.675Z B-DEPLOY MemAvailable read 1: 206675968 bytes, the floor 100663296
liq-guard.py: OK
liq-guard.service: OK
adv3.py: OK
liq-guard.py: OK
liq-guard.service: OK
adv3.py: OK
2026-12-05T17:04:40.845Z B-DEPLOY the running code stopped, exit=0: the prove watches the positions until the refined code starts: WatchdogUSec=5min MainPID=0 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=[not set] MemoryPeak=41598976 ActiveState=inactive SubState=dead UnitFileState=enabled 
2026-12-05T17:04:40.846Z B-DEPLOY G-PROVE: the Boss answers twice in Telegram and acknowledges the test alarm, each within 15 minutes
G-CRED PASS - 9 credentials of their form, 0600, root's; the dead-man set; side applications 2
G-TIME PASS - Binance's clock less this host's: 16 ms
G-KEY PASS - enableFixApiTrade False, enableFixReadOnly False, enableFutures False, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False
G-POS PASS - /fapi/v3/positionRisk served; open positions 1, with a liquidation price 1, with an entry price 1
G-BRACKET PASS - leverage brackets of one held symbol: 11
G-ACCOUNT PASS - the account's totals served and parsed
G-ORDERS PASS - open algo and plain orders served; stop and take-profit orders read 0
G-HIST PASS - one symbol's fills of 7 days 7, realized PnL rows 173, liquidation orders 0, daily candles 249; ADV-3 loaded at its SHA-256 and its state read
G-PUSH PASS - the user key and 3 application tokens validated
G-TG PASS - getMe and one message to the pinned chat
G-SEE PASS - the Boss answered yes to «Детали» of 1 positions in 1 messages after 138 s
G-LOOK PASS - four examples, two through 2 side applications; the Boss answered yes after 84 s
G-ALARM PASS - acknowledged after 21 s
G-HC PASS - the dead-man's ping answered OK
PROVE PASS: 14 gates of 14 passed; requests {'api.binance.com': 1, 'api.pushover.net': 8, 'api.telegram.org': 54, 'fapi.binance.com': 58, 'hc-ping.com': 9}
liq-guard.py: OK
liq-guard.service: OK
adv3.py: OK
-rw-r--r-- 1 root root 1086 Nov 22 10:01 /etc/systemd/system/liq-guard.service
-rw------- 1 root root  496 Dec  5 17:04 /var/lib/liq-guard/service.log

/root/liq-guard-svc:
total 324
drwx------  2 root root   4096 Dec  5 17:08 .
drwx------ 33 root root   4096 Dec  5 17:03 ..
-rw-------  1 root root  51834 Dec  5 17:08 adv3.py
-rw-------  1 root root 263897 Dec  5 17:08 liq-guard.py
-rw-------  1 root root   1086 Nov 22 10:01 liq-guard.service
2026-12-05T17:08:50.231Z B-DEPLOY installed: WatchdogUSec=5min MainPID=0 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=[not set] MemoryPeak=41598976 ActiveState=inactive SubState=dead UnitFileState=enabled 
2026-12-05T17:08:51.329Z B-DEPLOY restarted; read in 60 s
2026-12-05T17:09:51.340Z B-DEPLOY G-UNIT read: WatchdogUSec=5min MainPID=711998 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=19488768 MemoryPeak=36827136 ActiveState=active SubState=running UnitFileState=enabled 
STATUS at 2026-12-05T17:09:21Z; started 2026-12-05T17:08:50Z; last_ok 2026-12-05T17:09:21Z; polls_ok 8; polls_err 0; positions 1; with_liquidation 1; watched 0; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-05T17:08:50Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 711998; version 3; trades_open 1; settling 0; history_done 2026-12-04T22:01:06Z; panel True; effects_ok True; adv3 True; history_skipped 0
STATUS journal files 15; events in the last two: {'acknowledged': 3, 'command': 8, 'details': 2, 'engaged': 4, 'engaged_end': 4, 'error': 1042, 'heartbeat': 1, 'history': 2, 'key': 10, 'level': 14, 'margin_added': 12, 'morning': 1, 'panel': 1, 'pushed': 13, 'start': 3, 'start_note': 2, 'stop': 3, 'tick': 244, 'trade_adopted': 1, 'trade_margin': 9}
STATUS errors in the last two by kind: panel HTTP 400 x1034, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2
2026-12-05T17:09:51.620Z B-DEPLOY G-UNIT PASS
2026-12-05T17:09:51.636Z B-DEPLOY G-LIVE read in 840 s
2026-12-05T17:23:51.661Z B-DEPLOY G-LIVE read: WatchdogUSec=5min MainPID=711998 Result=success NRestarts=0 ExecMainStatus=0 MemoryCurrent=7036928 MemoryPeak=36827136 ActiveState=active SubState=running UnitFileState=enabled 
STATUS at 2026-12-05T17:23:41Z; started 2026-12-05T17:08:50Z; last_ok 2026-12-05T17:23:41Z; polls_ok 180; polls_err 0; positions 1; with_liquidation 1; watched 0; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-05T17:08:50Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 711998; version 3; trades_open 1; settling 0; history_done 2026-12-04T22:01:06Z; panel True; effects_ok True; adv3 True; history_skipped 0
STATUS journal files 15; events in the last two: {'acknowledged': 3, 'command': 8, 'details': 2, 'engaged': 4, 'engaged_end': 4, 'error': 1056, 'heartbeat': 1, 'history': 2, 'key': 10, 'level': 14, 'margin_added': 12, 'morning': 1, 'panel': 1, 'pushed': 13, 'start': 3, 'start_note': 2, 'stop': 3, 'tick': 245, 'trade_adopted': 1, 'trade_margin': 9}
STATUS errors in the last two by kind: panel HTTP 400 x1048, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2
2026-12-05T17:23:51.933Z B-DEPLOY G-LIVE PASS
2026-12-05T17:23:51.934Z B-DEPLOY END exit=0
```

`MemAvailable` was read once by B-DEPLOY: `206,675,968` bytes at 17:04:39.675, at or above the floor
`100,663,296` at the first read, so no second read ran.

### 2.8 The unit after — `61-unit-after.log`, whole, with `prove.json` whole

```
2026-12-05T17:23:58.576089347Z
WatchdogUSec=5min
MainPID=711998
NRestarts=0
MemoryCurrent=7041024
MemoryPeak=36827136
ActiveState=active
SubState=running
UnitFileState=enabled
ActiveEnterTimestamp=Sat 2026-12-05 17:08:51 UTC
81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1  /root/liq-guard-svc/adv3.py
570cdfe088f2dbdc4d0e5550c32d8368ec82840d365f90acfba88e9d7b1d6658  /root/liq-guard-svc/liq-guard.py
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
drwx------ 33 root root   4096 Dec  5 17:03 ..
-rw-------  1 root root  51834 Dec  5 17:08 adv3.py
-rw-------  1 root root 263897 Dec  5 17:08 liq-guard.py
-rw-------  1 root root   1086 Nov 22 10:01 liq-guard.service

/var/lib/liq-guard:
total 56
drwx------  3 root root  4096 Dec  5 17:23 .
drwxr-xr-x 66 root root  4096 Dec  2 22:04 ..
drwx------  2 root root  4096 Dec  5 00:00 journal
-rw-------  1 root root   128 Dec  5 17:23 memory.json
-rw-------  1 root root  2057 Dec  5 17:08 prove.json
-rw-------  1 root root   536 Dec  5 17:08 service.log
-rw-------  1 root root   877 Dec  5 17:23 state.json
-rw-------  1 root root 21168 Dec  4 22:42 trades.jsonl
-rw-------  1 root root   496 Dec  5 17:23 trades-open.json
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
STATUS at 2026-12-05T17:23:41Z; started 2026-12-05T17:08:50Z; last_ok 2026-12-05T17:23:41Z; polls_ok 180; polls_err 0; positions 1; with_liquidation 1; watched 0; engaged 0; alarms_open 0; side_apps 2; blind False; key_ok True; key_checked 2026-12-05T17:08:50Z; dead_man True; outbox 0; disk_faults 0; thresholds [3.5, 2.2, 1.1]; target 5.0; profit_from 25.0; pid 711998; version 3; trades_open 1; settling 0; history_done 2026-12-04T22:01:06Z; panel True; effects_ok True; adv3 True; history_skipped 0
STATUS journal files 15; events in the last two: {'acknowledged': 3, 'command': 8, 'details': 2, 'engaged': 4, 'engaged_end': 4, 'error': 1056, 'heartbeat': 1, 'history': 2, 'key': 10, 'level': 14, 'margin_added': 12, 'morning': 1, 'panel': 1, 'pushed': 13, 'start': 3, 'start_note': 2, 'stop': 3, 'tick': 245, 'trade_adopted': 1, 'trade_margin': 9}
STATUS errors in the last two by kind: panel HTTP 400 x1048, telegram other x4, telegram HTTP 429 x2, telegram HTTP 502 x2
status exit=0
{"at": "2026-12-05T17:08:49Z", "code_sha256": "570cdfe088f2dbdc4d0e5550c32d8368ec82840d365f90acfba88e9d7b1d6658", "gates": [{"detail": "9 credentials of their form, 0600, root's; the dead-man set; side applications 2", "gate": "G-CRED", "pass": true}, {"detail": "Binance's clock less this host's: 16 ms", "gate": "G-TIME", "pass": true}, {"detail": "enableFixApiTrade False, enableFixReadOnly False, enableFutures False, enableInternalTransfer False, enableMargin False, enablePortfolioMarginTrading False, enableReading True, enableSpotAndMarginTrading False, enableVanillaOptions False, enableWithdrawals False, ipRestrict True, permitsUniversalTransfer False", "gate": "G-KEY", "pass": true}, {"detail": "/fapi/v3/positionRisk served; open positions 1, with a liquidation price 1, with an entry price 1", "gate": "G-POS", "pass": true}, {"detail": "leverage brackets of one held symbol: 11", "gate": "G-BRACKET", "pass": true}, {"detail": "the account's totals served and parsed", "gate": "G-ACCOUNT", "pass": true}, {"detail": "open algo and plain orders served; stop and take-profit orders read 0", "gate": "G-ORDERS", "pass": true}, {"detail": "one symbol's fills of 7 days 7, realized PnL rows 173, liquidation orders 0, daily candles 249; ADV-3 loaded at its SHA-256 and its state read", "gate": "G-HIST", "pass": true}, {"detail": "the user key and 3 application tokens validated", "gate": "G-PUSH", "pass": true}, {"detail": "getMe and one message to the pinned chat", "gate": "G-TG", "pass": true}, {"detail": "the Boss answered yes to «Детали» of 1 positions in 1 messages after 138 s", "gate": "G-SEE", "pass": true}, {"detail": "four examples, two through 2 side applications; the Boss answered yes after 84 s", "gate": "G-LOOK", "pass": true}, {"detail": "acknowledged after 21 s", "gate": "G-ALARM", "pass": true}, {"detail": "the dead-man's ping answered OK", "gate": "G-HC", "pass": true}], "pass": true, "requests": {"api.binance.com": 1, "api.pushover.net": 8, "api.telegram.org": 54, "fapi.binance.com": 58, "hc-ping.com": 9}}

exit=0
```

### 2.9 G-PRINT on the logs — `62-print.log`, whole

```
2026-12-05T17:24:01.863429293Z
SCAN /root/tz68-work/logs/00-ready.log: 140 bytes, nothing found
SCAN /root/tz68-work/logs/01-stage.log: 680 bytes, nothing found
SCAN /root/tz68-work/logs/02-fingerprint.log: 15871 bytes, nothing found
SCAN /root/tz68-work/logs/03-host-gate.log: 3717 bytes, nothing found
SCAN /root/tz68-work/logs/04-number.log: 1995 bytes, nothing found
SCAN /root/tz68-work/logs/10-worktree.log: 494 bytes, nothing found
SCAN /root/tz68-work/logs/11-push.log: 659 bytes, nothing found
SCAN /root/tz68-work/logs/12-pr.log: 94 bytes, nothing found
SCAN /root/tz68-work/logs/20-checker-selftest.log: 19535 bytes, nothing found
SCAN /root/tz68-work/logs/21-guard-selftest.log: 10275 bytes, nothing found
SCAN /root/tz68-work/logs/22-scratch.log: 1371 bytes, nothing found
SCAN /root/tz68-work/logs/23-reclaim-scratch.log: 1395 bytes, nothing found
SCAN /root/tz68-work/logs/24-status-before.log: 1018 bytes, nothing found
SCAN /root/tz68-work/logs/59-deploy-start.log: 171 bytes, nothing found
SCAN /root/tz68-work/logs/60-deploy.log: 5947 bytes, nothing found
SCAN /root/tz68-work/logs/61-unit-after.log: 5642 bytes, nothing found
SCAN /root/tz68-work/logs/62-print.log: 1146 bytes, nothing found
G-PRINT PASS: 17 files, 13 values sought - credentials 9, the host's IPv4 addresses 4; found 0
exit=0
```

### 2.10 The instants, and the Boss's answers, as the logs carry them

| what | when (UTC, 2026-12-05) | source |
|---|---|---|
| B-DEPLOY started | 17:04:39.53 | `59-deploy-start.log` |
| the running code stopped | 17:04:40.845 | `60-deploy.log` |
| G-SEE answered «да» | 138 s after its ask | the gate's line |
| G-LOOK answered «да» | 84 s after its ask | the gate's line |
| G-ALARM acknowledged | 21 s after the alarm | the gate's line |
| the refined code installed | 17:08:50.231 | `60-deploy.log` |
| the refined code started | 17:08:51 UTC | `ActiveEnterTimestamp`, `61-unit-after.log` |
| G-UNIT PASS | 17:09:51.620 | `60-deploy.log` |
| G-LIVE PASS | 17:23:51.933 | `60-deploy.log` |
| B-DEPLOY END exit=0 | 17:23:51.934 | `60-deploy.log` |

From the running code's stop to the refined code's start, about 250 s, the prove read the positions and called
their stages itself (TZ §1.7).

---

## 3. Publication

- **Branch:** `tz-68-liq-guard-v3-clean`, commit `64eba926122cce1e098b955e6fa575a8b4a4cacc`, on `origin` at the
  worktree's `HEAD` (`11-push.log`). Its parent is `main` at `0bb0239`.
- **Pull request:** #63, https://github.com/seahomebatumi-ai/btc-5m-twap/pull/63 — against `main`, open, not merged.
- **Numstat, myers, `origin/main` to the branch:** `140 49 guard/liq-guard.py`, `3323 0 research/tz68-liq-guard-v3-clean.py`.
- **No Release:** no file of this run is held by a Release (map §7 item 167).
- **`b-deploy.sh`:** SHA-256 `37da6a0361a7c53e18835edb3dfb5a3467cc5730182f2bc162651137a2799a4b`, 9,000 bytes; never
  committed; its forensic copy `/root/btc-forensics/tz68-work--stage--b-deploy.sh`, made by B-RECLAIM-OWN below.

**Contract §4.2's self-check**, run before the report's commit:

```
$ git rev-list origin/main | grep -c 64eba926122cce1e098b955e6fa575a8b4a4cacc
0
$ git diff --name-only origin/main origin/tz-68-liq-guard-v3-clean
guard/liq-guard.py
research/tz68-liq-guard-v3-clean.py
$ git ls-tree -r --name-only origin/main | grep -E '\.parquet|\.zip'
```

Run at `origin/main` `0bb0239`; the third command printed nothing.

**B-RECLAIM-OWN (§9)**, run in the session with this report drafted and before G-PRINT read it. Its output, quoted
whole from the session:

```
$ (cd /root/tz68-work && nice -n 19 /root/tz04a-env/venv/bin/python -B /root/tz68-work/wt/research/tz68-liq-guard-v3-clean.py reclaim /root/tz68-work); echo "reclaim exit=$?"
[2026-12-05T17:24:34Z] reclaim: /root/tz68-work/wt skipped: no file but its HEAD's, and HEAD 64eba926122cce1e098b955e6fa575a8b4a4cacc is its upstream's
[2026-12-05T17:24:34Z] R copied 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 /root/btc-forensics/tz68-work--first--adv3.py
[2026-12-05T17:24:34Z] R copied 2e1627e17b326badbd4a3eb1724f0c2b90c3d07a206a2a9bb8b6770edaa7553a /root/btc-forensics/tz68-work--first--liq-guard.py
[2026-12-05T17:24:34Z] R copied 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 /root/btc-forensics/tz68-work--first--liq-guard.service
[2026-12-05T17:24:34Z] R copied 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 /root/btc-forensics/tz68-work--inst--adv3.py
[2026-12-05T17:24:34Z] R copied 570cdfe088f2dbdc4d0e5550c32d8368ec82840d365f90acfba88e9d7b1d6658 /root/btc-forensics/tz68-work--inst--liq-guard.py
[2026-12-05T17:24:34Z] R copied 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 /root/btc-forensics/tz68-work--inst--liq-guard.service
[2026-12-05T17:24:34Z] R copied c3b448084bbc80265216277f4ca3e675ac2bc83fa29c4cf968bd176582502730 /root/btc-forensics/tz68-work--logs--00-ready.log
[2026-12-05T17:24:34Z] R copied 4eb58ca0312b2cb2660995d9cc0090fc500b8aeb2ccf1cf7f45965606808d947 /root/btc-forensics/tz68-work--logs--01-stage.log
[2026-12-05T17:24:34Z] R copied 6e59defe93b51dedfe44c0c86c952b45819c26cfe101104872bf4f2ac44ed159 /root/btc-forensics/tz68-work--logs--02-fingerprint.log
[2026-12-05T17:24:34Z] R copied 25fb3668af4726bc67ae5c3c0ce810362d66865464937503e2a60320f4add6ee /root/btc-forensics/tz68-work--logs--03-host-gate.log
[2026-12-05T17:24:34Z] R copied 3e73d6cd57cfb4969151a3260b281e974bf3c971b7e63807406dada91fc64b59 /root/btc-forensics/tz68-work--logs--04-number.log
[2026-12-05T17:24:34Z] R copied 25891051e19e979b7f4fbc1ac9645a3e76698f8eaae8f5aa6cb03e2146157f71 /root/btc-forensics/tz68-work--logs--10-worktree.log
[2026-12-05T17:24:34Z] R copied 0c13e5cd5903204384e5c0ab4259460eaf3767e6e5f719d1052be5d0525389b1 /root/btc-forensics/tz68-work--logs--11-push.log
[2026-12-05T17:24:34Z] R copied 0ff9b909a00fa7d44bfc76ad052dbcb3c0cf16448fc9fc88639df9bc971b757a /root/btc-forensics/tz68-work--logs--12-pr.log
[2026-12-05T17:24:34Z] R copied 72c41fa46f3580b6485cfe7e4d8d69594fabc4f5f2355eb8b64ccd6d1a4ead19 /root/btc-forensics/tz68-work--logs--20-checker-selftest.log
[2026-12-05T17:24:34Z] R copied 39546094aec0c21a9a4679c40bd20e47c72f61e4a65b384e2c66d7738273b037 /root/btc-forensics/tz68-work--logs--21-guard-selftest.log
[2026-12-05T17:24:34Z] R copied 654b5857448522e46aa55990c50ae71b3b93dbac392caa3a955f842141519363 /root/btc-forensics/tz68-work--logs--22-scratch.log
[2026-12-05T17:24:34Z] R copied ac4c55c94b5cf17d1d0fecdc8d3f1f43f22aa02a937e85ab86f537f210e08a8d /root/btc-forensics/tz68-work--logs--23-reclaim-scratch.log
[2026-12-05T17:24:34Z] R copied c529a71efce6d5b84fde85a497f43d846e38bde7a14fdedfff11fa16cd3e57e5 /root/btc-forensics/tz68-work--logs--24-status-before.log
[2026-12-05T17:24:34Z] R copied f34ae214c8eedb09406770157c17bf67402b9709f5050560f8ef2e01f9b34b32 /root/btc-forensics/tz68-work--logs--59-deploy-start.log
[2026-12-05T17:24:34Z] R copied cbb618fcf44e2d6cd584954e77b1e7422d2ed990fe06cf49fb9eb0bd2f837b0b /root/btc-forensics/tz68-work--logs--60-deploy.log
[2026-12-05T17:24:34Z] R copied 9658ed02bc778f001233c607c48ab3ceac9fbd3d2c4d05461c7af697c4c2182f /root/btc-forensics/tz68-work--logs--61-unit-after.log
[2026-12-05T17:24:34Z] R copied ed6d91ba986c169194b043a580e20f4b95158ce311f564711e082bd62baf6be2 /root/btc-forensics/tz68-work--logs--62-print.log
[2026-12-05T17:24:34Z] R copied 37da6a0361a7c53e18835edb3dfb5a3467cc5730182f2bc162651137a2799a4b /root/btc-forensics/tz68-work--stage--b-deploy.sh
[2026-12-05T17:24:34Z] R copied 81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1 /root/btc-forensics/tz68-work--stage--advisor--adv3.py
[2026-12-05T17:24:34Z] R copied 11bff792d802cbf1abe9ee4f496c24517cce0e63a0dbf6aa49f277b7cdc55157 /root/btc-forensics/tz68-work--stage--deploy--systemd--liq-guard.service
[2026-12-05T17:24:34Z] R copied 570cdfe088f2dbdc4d0e5550c32d8368ec82840d365f90acfba88e9d7b1d6658 /root/btc-forensics/tz68-work--stage--guard--liq-guard.py
[2026-12-05T17:24:34Z] R copied 11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7 /root/btc-forensics/tz68-work--stage--research--tz68-liq-guard-v3-clean.py
[2026-12-05T17:24:34Z] RECLAIM PASS: 28 files considered, 28 copied, 0 already held; the forensic store 3273 -> 3301 files
[2026-12-05T17:24:34Z] peak memory of this run: 35155968 bytes
[2026-12-05T17:24:34Z] refused by the hook: 0; lookups 0, requests 0
reclaim exit=0
$ cd /root/btc-5m-twap && git -C /root/btc-5m-twap worktree remove /root/tz68-work/wt; echo "exit=$?"
exit=0
$ rm -rf /root/tz68-work; echo "exit=$?"
exit=0
$ test -e /root/tz68-work; echo "exit=$?"
exit=1
$ git -C /root/btc-5m-twap worktree prune; git -C /root/btc-5m-twap worktree list
/root/btc-5m-twap       0bb0239 [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
$ find /root/btc-forensics -type f | wc -l
3301
$ df -B1 --output=source,size,avail /var/lib/btc-recorder
Filesystem       1B-blocks      Avail
/dev/vda2      31612203008 8821559296
```

Each copy was made by exclusive create and its hash verified by `reclaim` itself; the stage's five and the `inst` copies read at §0.1's SHA-256, the `first` copies at TZ-66's. Free space after the removals `8,821,559,296` bytes, above §9's `7,400,000,000`.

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
| G-SELF | §3 step 7 | `SELFTEST PASS: 183 checks` | asserted by the guard | **PASS** |
| SCRATCH | §3 step 8 | every directory named earlier reclaimed and gone; none named live touched | `reclaim` asserted; `exit=0` and `exit=1` by eye, three of three | **PASS** |
| STATUS-BEFORE | §3 step 9 | `exit=0` and its errors-by-kind line printed | by eye | **PASS** |
| G-RUNNING | B-DEPLOY 1 | the running code at TZ-66's hashes, ADV-3's file beside it, its unit file equal | asserted by B-DEPLOY | **PASS** |
| G-MEM | B-DEPLOY 2 | `MemAvailable` ≥ `100,663,296` at one of five reads | asserted by B-DEPLOY: `206,675,968` at read 1 | **PASS** |
| G-STAGE | B-DEPLOY 3 | the refined code's three files and the running code's three at their SHA-256 | asserted by B-DEPLOY | **PASS** |
| G-PROVE | B-DEPLOY 4 | `PROVE PASS: 14 gates of 14 passed`, `"pass": true` with this code's SHA-256 | asserted by the guard and B-DEPLOY | **PASS** |
| G-INSTALL | B-DEPLOY 5 | the three files at §0.1's SHA-256, the unit file equal, `loaded`, `enabled` | asserted by B-DEPLOY | **PASS** |
| G-UNIT | B-DEPLOY 6 | at 60 s, as §4 states | asserted by B-DEPLOY: `polls_ok 8` | **PASS** |
| G-LIVE | B-DEPLOY 7 | at 900 s, as §4 states | asserted by B-DEPLOY: `polls_ok 180` ≥ `150` | **PASS** |
| G-DEPLOY | §3 step 10 | `B-DEPLOY END exit=0` | by eye, from the log | **PASS** |
| G-AFTER | §3 step 11 | the unit `active`, `NRestarts` `0`; its files at §0.1's SHA-256; `service.log` `0600`; `prove.json` `"pass": true`; `status` `version 3`, `adv3 True` | by eye, from `61-unit-after.log` | **PASS** |
| G-PRINT | §3 steps 12 and 13 | `G-PRINT PASS` on every log, and on the report before it is committed | asserted by the guard's `scan` | **PASS** on the logs; on the report, its two lines given in the chat |

---

## 5. Validation

- **The guard's self-test, the TZ's §7:** `SELFTEST PASS: 183 checks`, each an `assert` that ends the run.
  - It ran on the stage's bytes, `570cdfe0…`, under Python 3.12.3, with exit `0` (`21-guard-selftest.log`).
  - Its stand-ins kept it off the network.
  - It loaded ADV-3 from the stage's `advisor/adv3.py`.
  - It ran `secrets` at a pseudo-terminal of its own and removed its temporary tree.
  - The count `183` is the self-test's own. This run did not count it a second time.
- **The checker's self-test:** `SELFTEST PASS: 141 checks, 141 passed; refused by the hook: 5, each a check's own`,
  asserted, exit `0` (`20-checker-selftest.log`).
- **The prove:** `PROVE PASS: 14 gates of 14 passed`, each gate asserted in `mode_prove`, its record `"pass": true`.
- **Determinism:** this TZ produces no research output. The staged files are byte-equal to §0.1's SHA-256 at both
  writes, `stage` and `branch`, each asserted.

---

## 6. What could not be implemented as written

1. **§0.1's script ran from a file, not pasted.** For `stage` and for `branch`, the Executor extracted the script
   from this TZ's file by `sed`, between its first line and `EOF3`, into a temporary file under `/root/tz68-work`,
   ran it with `bash`, and deleted the file before the next step. For `branch` the first line's two arguments were
   changed to `/root/tz68-work/wt branch`, as §3 step 6 says. The script's bytes were otherwise the TZ's; its asserts
   ran and passed. Each run's output went to its log with a `date` line before and an `exit=` line after.
2. **B-RECLAIM-SCRATCH ran in its paste form.** For each of the three directories, `reclaim … && rm -rf …; echo
   "exit=$?"`, then `test -e …; echo "exit=$?"`. So `23-reclaim-scratch.log` carries no separate exit line for
   `reclaim`; each `reclaim` printed `RECLAIM PASS` before its `rm -rf` ran, and each directory then read `exit=1`.
   Nothing was refused.
3. **`04-number.log` also carries the `git fetch`'s own `date` and `exit=0` lines,** in front of the two modes.
4. **The errors are named, not fixed.** Every read of `status` in this run found `panel HTTP 400` the most frequent
   error kind, at about one a minute, with the refined code as with the running code. No gate of this TZ reads it.
   **Recorded, not judged; a finding for the next TZ.** `polls_err` was `0` at every read.
5. **`history_done` read `2026-12-04T22:01:06Z` at every read of this run.** TZ-66's audit, as the TZ quotes it, read
   `None` at G-LIVE and after; by this run the history had ended under the running code. `history_skipped` read
   `None` under the running code — its record had no such field — and `0` under the refined code. Recorded, not
   judged.
6. **Some gates were read by eye.** These were READY, HOST (H1 to H5), BRANCH's push, `HEAD` and numstat, SCRATCH's
   `exit=` lines, STATUS-BEFORE, G-DEPLOY and G-AFTER. Each was read against §4's literals, and each is named so in §4.
7. **The instant of the refined code's start is given to the second.** systemd's `ActiveEnterTimestamp` reads
   `17:08:51 UTC`; the guard's own `status` reads `started 2026-12-05T17:08:50Z`. B-DEPLOY's `installed` line is at
   17:08:50.231 and its `restarted` line at 17:08:51.329. The gap in §2.10, about 250 s, is taken from the stop at
   17:04:40.845 to 17:08:51.
8. **`61-unit-after.log` carries a `date` line, a `status exit=0` line after `status`, and a last `exit=0` that is an
   `echo`'s.** That `echo` ends the JSON's line after `cat`, so the last `exit=0` carries no step's result.
9. **`62-print.log` was scanned by the run that wrote it.** The shell glob named it after the shell had opened it,
   so `scan` read it while it held only the lines written up to then. Its own final line, `G-PRINT PASS`, was
   written after that read.

Nothing else. The classifier refused no block, the Boss ran no block, and no second B-DEPLOY ran.
