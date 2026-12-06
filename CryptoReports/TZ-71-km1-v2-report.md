# TZ-71 report — KM1's second version: BLOCKED at G-STUDIO (§0.6) — the instrument's `studio` ends on its own `NameError`, `gzip` used and never imported; nothing installed, KM1 running on TZ-64's code untouched

**Status: BLOCKED.** Executor model: Claude Opus 5.5, as the TZ names. Run begun 2026-12-06T19:27:11Z (`ready=1`,
second 70031 of a Sunday; the work tree made at 19:27 UTC), blocked at 2026-12-06T19:28:49Z.

## 0. Fingerprint

Required System Map revision `2026-12-06-d`; `SYSTEM-MAP.md` §0 reads `2026-12-06-d`. Anchors read from map §0 and
required by the TZ header, equal: `A1` `229a944f2d51`, `A2` `6c5089330629`, `A3`
`0-complete / 1-student-5tau-not-disqualified / 2-no-edge-4tau-240-undecidable`, `A4` `6ac6e10aeabc`, `A5`
`0f6c90451cbd`, `A6` `729f0bcdbee3` — `A2`, `A4`, `A5` and `A6` re-derived by `I0 fingerprint` as the first 12 hex
characters of their files' SHA-256. Primary checkout at `origin/main` `076e74f862c8e139c74bd37ccb9ae543cebda511`.

`I0 fingerprint` (`logs/02-fingerprint.log`), asserted:
`FINGERPRINT PASS: revision 2026-12-06-d; anchors 6 of 6, 4 re-derived; rows 88: frozen 85 of 85 equal, tracked 2, reported 1`.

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
| `research/tz66-liq-guard-v3.py` | 3,323 | 188,377 | frozen equal | `9dc28d63215321cf803992d19ebd773a898210a3a7ac9124ff7da338bd7ea681` |
| `research/tz68-liq-guard-v3-clean.py` | 3,323 | 188,399 | frozen equal | `11bfa61a1c31a588e7c4b112a05faf69badd9a13856d723b389d8c25f4c65bc7` |
| `research/tz69-liq-guard-v3-panel.py` | 3,323 | 188,399 | frozen equal | `4b6a5a67ca9f97a6a387e1db51e024cd92e9755197acbe270a8928918d3ea3ab` |
| `research/tz56-k0-favourite.py` | 2,269 | 116,543 | frozen equal | `7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db` |
| `research/tz57-k0-poly-second-look.py` | 751 | 40,826 | frozen equal | `8e09e2fd63a7f3a4892a21c8aea41c31181a57cba350ae1d0acf9909f0d46942` |
| `research/tz58-kalshi-host.py` | 2,359 | 118,906 | frozen equal | `8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07` |
| `research/tz59-k2-unit.py` | 537 | 25,600 | frozen equal | `e16c57b7071f0ad7c70d08bd569714ff5e9e075011d6b89b1d7fa1945aeed5a4` |
| `research/tz62-km0-maker.py` | 895 | 50,054 | frozen equal | `2c67c2e92f2aed61fc7452a5342aded8eb702d311ddf8bc1993d693d2dcc6b72` |
| `research/tz63a-k2-balance.py` | 793 | 40,440 | frozen equal | `6fdd06617cd3be186a163712f34e7bba52af75b5ab75753bc221695d1bd37cb3` |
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
| `guard/liq-guard.py` | 4,693 | 266,328 | frozen equal | `063f22b3e38c99fbd13c231365c3aa2ec069fa65e3415d5885f5dbcac02124bb` |
| `deploy/systemd/k2-bot.service` | 30 | 1,082 | frozen equal | `d828b8f2f462c8e6d311488f383196eda374afe972660ebc140b84f6174d4222` |
| `engine/k2-bot.py` | 3,012 | 160,168 | frozen equal | `bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906` |
| `engine/km1-bot.py` | 2,735 | 151,800 | frozen equal | `800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1` |
| `research/tz64-km1-unit.py` | 1,027 | 57,219 | frozen equal | `eba9f906368f1b0b9ae436d408bedaaf548f655b5d9f33eda1a1ca9c81e46be0` |
| `deploy/systemd/km1-bot.service` | 32 | 1,329 | frozen equal | `4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6` |
| `advisor/RULE-ADV-3.txt` | 33 | 3,203 | frozen equal | `ee206e7ce6649329bc8e03f15e32edde51800cd597b549298b89d916b90ef169` |
| `advisor/adv3.py` | 895 | 51,834 | frozen equal | `81ef0112d3fe4b86566e51a51aab924d9776ff37a927e65982ecb0bb7c1f34e1` |
| `advisor/adv3-bot.py` | 2,548 | 157,438 | frozen equal | `c3d9fff54f3585cfc4c33b5f7e1f93b390e62b03e0b4725fee2d6fdda6d04c11` |
| `advisor/selftest-adv3.py` | 256 | 19,111 | frozen equal | `6f29b82f2b2ca82cd2ff4bbb370e032354dbb4743497330530777429b3af7398` |
| `.gitignore` | 5 | 252 | tracked | `9e50e9f1e0e3245f71d6ccffa0e6c9259b784a4017f12ec54a88cc48580d1f0b` |
| `SYSTEM-MAP.md` | 1,246 | 354,419 | reported | `3f540a141d5ba352eb78b2e9c3362bb184470709ec7766bbb25ff5de91639d94` |

## The blocker

**G-STUDIO cannot run as written.** TZ-71 §0.6 requires `LI studio 42-studio` (the instrument's `mode_studio`,
`research/tz71-km1-v2.py` at Appendix E's SHA-256 `176d29f33c1c0cfbb93a2ede11e860dada996dd87811bc3a7d3e00416ae3f6a8`)
to print `G-STUDIO PASS` and exit `0`, or exit `4`, before anything of this TZ's is installed on the Kalshi host, and
states: "Any other end of `studio` is BLOCKED and says nothing of the studio." On the Kalshi host it ended with a
traceback and `exit=1` before judging a condition: `studio_facts` (Appendix E line 651, TZ line 5410) opens every
`/var/log/apt/history.log.N.gz` with `gzip.open`, and Appendix E imports `datetime`, `hashlib`, `json`, `os`, `re`,
`resource`, `shutil`, `socket`, `subprocess`, `sys` and `time` (its lines 25 to 35, TZ lines 4784 to 4794) — never
`gzip` — so it raises `NameError: name 'gzip' is not defined`. TZ-64's instrument, `research/tz64-km1-unit.py` on
`main` (`eba9f906…`, frozen equal above), imports `gzip` at its line 31 for the same call at its line 711. The Kalshi
host holds `/var/log/apt/history.log.1.gz`, written 2026-11-30T06:02:58Z, so the branch runs on every call: the
defect is in the frozen bytes of the instrument and is deterministic on this host while that file stands — G-STUDIO
cannot read PASS or FAIL, and §3.1, §3.2, B-DEPLOY and every gate after it cannot be reached. §10's rehearsal names
§0.1's script, `fingerprint`, `number` and `refs`; it names no run of `studio`. The Executor does not repair a TZ's
code (contract §2, §6); this needs a new TZ. **This is not G-STUDIO's `exit=4`** and says nothing of the studio: no
condition of map §7 item 233 was judged. **State left:** nothing of this TZ's installed on the Kalshi host —
`/root/kalshi-attest-svc` and `/var/lib/kalshi-attest` absent, `kalshi-attest.service` `not-found`; **KM1 untouched
and running** — `km1-bot.service` `active`, `enabled`, MainPID `74995`, `NRestarts` `0`, its installed code
`800d956c…` (TZ-64's), no stop record — the same at §0.6 (19:28:18 UTC) and after the BLOCK (19:29:58 UTC); K2
stopped, its code `bbc0b7ef…`, its stop record standing; no Kalshi or Telegram request made by this run (every mode
run printed `lookups 0, requests 0`); no branch, commit or pull request made; the Kalshi host's work tree removed.
Gates read before it: §0.0 `ready=1`; §0.1 twelve files `created` at their SHA-256; §0.2 FINGERPRINT PASS; §0.3 eight
checks; §0.5 `NUMBER PASS - 2 of 2`, `refs/heads/tz-71-km1-v2 absent`; §0.6 access and the copy; `KH PASS: 5 of 5`;
`G-LOGINS PASS: 5 of 5` — no key need be deleted.

## Evidence

`/root/tz71-work/logs/42-studio.log` on the Kalshi host, as printed by `LI studio 42-studio` and copied to the capture
host (`80-kh-copy.log`: SHA-256 `6bc3d19e74c0781d6b98ec95d473165d15ac8f8da873e225e03fa44fe7ad4bc0` on both hosts,
`cmp` equal), whole — its last eight lines a read beyond the text, named below:

```
2026-12-06T19:28:48.814577664Z
[2026-12-06T19:28:48Z] TZ-71 tz71-km1-v2.py studio , python 3.12.3
[2026-12-06T19:28:49Z] PEAK 20316160 bytes; refused by the hook 0; lookups 0, requests 0; exit 1
Traceback (most recent call last):
  File "/root/tz71-work/research/tz71-km1-v2.py", line 859, in <module>
    sys.exit(main(sys.argv))
             ^^^^^^^^^^^^^^
  File "/root/tz71-work/research/tz71-km1-v2.py", line 850, in main
    rc = fn(args) if nargs == -1 else fn(*args)
                                      ^^^^^^^^^
  File "/root/tz71-work/research/tz71-km1-v2.py", line 682, in mode_studio
    f = studio_facts()
        ^^^^^^^^^^^^^^
  File "/root/tz71-work/research/tz71-km1-v2.py", line 651, in studio_facts
    with gzip.open(p, "rt", encoding="utf-8", errors="replace") as fh:
         ^^^^
NameError: name 'gzip' is not defined. Did you mean: 'zip'? Or did you forget to import 'gzip'?
exit=1
# beyond the text, reading and changing nothing - the file names studio_facts reads under /var/log/apt:
2026-12-06T19:29:26.617112122Z
total 104
-rw-r--r-- 1 root root 31208 2026-12-06T12:03:59Z eipp.log.xz
-rw-r--r-- 1 root root  4959 2026-12-06T12:04:13Z history.log
-rw-r--r-- 1 root root 17453 2026-11-30T06:02:58Z history.log.1.gz
-rw-r----- 1 root adm  28972 2026-12-06T12:04:13Z term.log
-rw-r----- 1 root adm   8002 2026-11-30T06:02:58Z term.log.1.gz
exit=0
```

The lines of Appendix E that meet (TZ lines 5405 to 5411, the instrument's 646 to 652):

```
    hist = []
    for n in sorted(os.listdir("/var/log/apt")) if os.path.isdir("/var/log/apt") else []:
        p = os.path.join("/var/log/apt", n)
        if n == "history.log":
            hist.append(read_text(p, "") or "")
        elif re.fullmatch(r"history\.log\.[0-9]+\.gz", n):
            with gzip.open(p, "rt", encoding="utf-8", errors="replace") as fh:
```

**The gates before it**, each from its log:

- `00-ready.log` — `ready=1: second 70031 … 8627261440 bytes free on /var/lib, 7845535636 needed; MemAvailable
  207003648, 201432000 needed; at 1796585231 2026-12-06T19:27:11Z`, and the read run again verbatim after `mkdir`'s
  `exit=0`: `ready=1 … MemAvailable 407367680 … 2026-12-06T19:27:39Z`.
- `01-stage.log` — the twelve files `created`, each at §0.1's lines, bytes and SHA-256, `exit=0`.
- `03-host-gate.log` — H1 one `manifest.json`; H2 `/dev/vda2` `31612203008`, the runtime's sha counted `8`; H3
  `3.12.3`; H4 four paths; H5 `/root/.ssh/kalshi-host exit=0` and `1`; `MemAvailable` `259944 kB` (`266,182,656`
  bytes) against `201,432,000`; `avail` `8,625,217,536` against `7,845,535,636` — eight of eight. Printed: the six
  units active as before (the recorder, the reward book and the advisor since 2026-12-04 06:37 UTC, the liquidation
  guard since 2026-12-05 18:39:20 UTC, MainPID `724256`, each `NRestarts` `0`; the archive's service inactive, its timer
  active); `telemetry-watch.service` `disabled`, `exit=1`; the reward book's store `801,018,132` bytes, its stream files
  `209,489,365`; the forensic store `832,543,179` bytes, `3,387` files; **the margin `1,089,171,265` bytes** —
  `8,625,217,536 + 209,489,365 − 7,300,000,000 − 445,535,636`; `/root/tz64-work exit=1`; the two worktrees map §3
  registers.
- `05-number.log` — `NUMBER PASS - 2 of 2`; `05-refs.log` — `REFS 362 lines; refs/heads/tz-71-km1-v2 absent`.
- `06-access.log` — `exit=0`; the Executor's key `SHA256:/m0Mmf5kBHvs4KLMt88cQSzfp1BswudyJo1WO8Hl/II`; one pinned
  `ED25519` key `SHA256:3RFxHljzhSv8MfH2NkaATmGeR3L1LtULz8aHackO1nI`, RSA and ECDSA beside it; `root`, `work tree
  exit=1`, KM1's five files and K2's three key files `exit=0`, `reader code exit=1`, `reader record exit=1`,
  `not-found`; KM1 `74995 0 active enabled`, `800d956c…`, `KM1 stop record exit=1`; K2 `bbc0b7ef…`, `failed`, `K2 stop
  record exit=0`; `/` `14,066,810,880` bytes available against `2,247,483,648`.
- `07-copy.log` — `exit=0`, `scp exit=0` twice, the twelve SHA-256 equal to §0.1's.
- `40-host.log` — `KH1` to `KH5` PASS, `KH PASS: 5 of 5`, `END host; peak 52572160 bytes; refused 0; lookups 0,
  requests 0`, `exit=0`.
- `41-logins.log` — `LOGINS booted 2026-11-28T13:23:40Z; the journal's first entry 2026-11-28T13:23:46Z`; `L1` to `L5`
  PASS; `G-LOGINS PASS: 5 of 5; acceptances 268, foreign 0; sessions 176`; `END logins; peak 46170112 bytes; refused 0;
  lookups 0, requests 0`; `exit=0`.

**After the BLOCK**, per TZ-71 §3: §3.5's copy of the Kalshi host's three logs, `cmp` equal (`80-kh-copy.log`);
G-PRINT over the capture host's ten logs then written and the three copied, `ipv4 0 token 0 private-key 0` in all
thirteen lines and `uuid 0` in every line but `03-host-gate.log`'s exempt `-` (`99-selfcheck.log`) — run before
`95-kh-reclaim.log` existed, whose eleven lines hold units' states, one SHA-256 and exit codes; the Kalshi host's work
tree removed, `rm -rf /root/tz71-work`, `exit=1` (`95-kh-reclaim.log`); B-RECLAIM-OWN with `I0`, no worktree to
remove:

`cd /root/tz71-work && I0 reclaim /root/tz71-work` into `S/reclaim.log` (SHA-256 at its close `2bd2d8d4012c975f3f721be77e138853dc4af4ade4d7d24baab3dc35e5555ba9`), then `cd / && rm -rf /root/tz71-work`, `test -e`, `exit=1`, and `git worktree list` printing the two worktrees map §3 registers, appended to the same log — whole; the forensic store `3,387` files before and `3,416` after, the 29 files named in it:

```
Sun Dec  6 07:31:30 PM UTC 2026
[2026-12-06T19:31:30Z] TZ-71 tz71-km1-v2.py reclaim /root/tz71-work, python 3.12.3
[2026-12-06T19:31:30Z] R copied ead8a636f20df741cef2967cdbaf907136a54c3d7615f720f08f1ed8ea828164 /root/btc-forensics/tz71-work--aux--fp-table.md
[2026-12-06T19:31:30Z] R copied 6817fcd72a9b9ed9d223d5418564c3b5bde848b7b6ae0c15e32ff99d61b1ab69 /root/btc-forensics/tz71-work--aux--kh-local.sha
[2026-12-06T19:31:30Z] R copied 6817fcd72a9b9ed9d223d5418564c3b5bde848b7b6ae0c15e32ff99d61b1ab69 /root/btc-forensics/tz71-work--aux--kh-remote.sha
[2026-12-06T19:31:30Z] R copied d604c4a782049a5837a308c8ce4243d7c62b16b6bd148790d7ab7745665f2a75 /root/btc-forensics/tz71-work--kh--logs--40-host.log
[2026-12-06T19:31:30Z] R copied 8ca4ea0b28bfe5a66e482d5a23cdc601eea38d4de9b792302a88289b0d06ae9d /root/btc-forensics/tz71-work--kh--logs--41-logins.log
[2026-12-06T19:31:30Z] R copied 6bc3d19e74c0781d6b98ec95d473165d15ac8f8da873e225e03fa44fe7ad4bc0 /root/btc-forensics/tz71-work--kh--logs--42-studio.log
[2026-12-06T19:31:30Z] R copied 8306049352ad1653270d54b1bb464ed51efdd962c7ec10ea47fcc90e8dbba428 /root/btc-forensics/tz71-work--logs--00-ready.log
[2026-12-06T19:31:30Z] R copied 94c9d9d32f36aea6d294c766d85633d769c927936d2afee4c85eead7ebf17f90 /root/btc-forensics/tz71-work--logs--01-stage.log
[2026-12-06T19:31:30Z] R copied a4644b786ca808fabc068544fb9e454d7260700046a29c3112f1477f3f8364c0 /root/btc-forensics/tz71-work--logs--02-fingerprint.log
[2026-12-06T19:31:30Z] R copied 194f5d91f5f76a879776c4dbbc24f61febfcf100ee2f30d89efbd96fb2bcb31a /root/btc-forensics/tz71-work--logs--03-host-gate.log
[2026-12-06T19:31:30Z] R copied a10f6f76d9f4f037f2d11a30ee55510a0a0bc3cce727a6123c4bf1951bbb94c2 /root/btc-forensics/tz71-work--logs--05-number.log
[2026-12-06T19:31:30Z] R copied f235fd86ec711ee0437c882329f5d460ca92fc6480326b78a9eacfc7fc683b37 /root/btc-forensics/tz71-work--logs--05-refs.log
[2026-12-06T19:31:30Z] R copied fff3b7caca9368c13a70e83eff53bc28d03a630d9ca856fe71bfd879802b8439 /root/btc-forensics/tz71-work--logs--06-access.log
[2026-12-06T19:31:30Z] R copied c58c2483286be9d4960b3b22fa618fece0f1e4759d3d787fdbfcf2dd4385a341 /root/btc-forensics/tz71-work--logs--07-copy.log
[2026-12-06T19:31:30Z] R copied 0cc9d17f38d8b1841020c2b030ada8faadd9e6631585c7e23b92f1f8af72ecd7 /root/btc-forensics/tz71-work--logs--80-kh-copy.log
[2026-12-06T19:31:30Z] R copied 228d50e15664c421c6359cb9e748a85ae17afbdedb1fa63146189842907ef340 /root/btc-forensics/tz71-work--logs--95-kh-reclaim.log
[2026-12-06T19:31:30Z] R copied d02efee36a5c2f2c64fa2faa2eae7083341e53a95a2f983b04f310bc5039a7fa /root/btc-forensics/tz71-work--logs--99-selfcheck.log
[2026-12-06T19:31:30Z] R copied 00ea636d9c7d470c33709b41d3284b4a3a274c43505f16dccd3c0b300f956b7e /root/btc-forensics/tz71-work--stage--b-deploy.sh
[2026-12-06T19:31:30Z] R copied 2e2d7beeb4a22c84aab5c96b2944f8f5325e9ba8e59cb3b6600f7413ab7972e1 /root/btc-forensics/tz71-work--stage--attest--kalshi-attest.py
[2026-12-06T19:31:30Z] R copied 068ab659dfe051348df17c60d881b1d60a451bb40b12ad562bf605e3ab83a642 /root/btc-forensics/tz71-work--stage--attest--kalshi-attest.service
[2026-12-06T19:31:30Z] R copied 64cb32571d017cbfc1a20e2b326c911894b68acee64ef1f319975905d9c6b367 /root/btc-forensics/tz71-work--stage--attest--kalshi-attest.timer
[2026-12-06T19:31:30Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz71-work--stage--attest--tz58-kalshi-host.py
[2026-12-06T19:31:30Z] R copied bbc0b7efa83e8755c9e19447039511632658b4945b33821733a3bcd9afdc4906 /root/btc-forensics/tz71-work--stage--engine--k2-bot.py
[2026-12-06T19:31:30Z] R copied 361887d238780d74be04ffd03c6b2602630dfd9a59e10e2c59122f07cf4bce24 /root/btc-forensics/tz71-work--stage--engine--km1-bot.py
[2026-12-06T19:31:30Z] R copied 4a3da4cc0a3d4dd60030396832c69c808a034b8e547493dffda79e155c50f9f6 /root/btc-forensics/tz71-work--stage--engine--km1-bot.service
[2026-12-06T19:31:30Z] R copied 7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db /root/btc-forensics/tz71-work--stage--engine--tz56-k0-favourite.py
[2026-12-06T19:31:30Z] R copied 8db15b719fe1fc8e0973761120e682ccdb00a7129de6c2f197d0e330eb43bd07 /root/btc-forensics/tz71-work--stage--engine--tz58-kalshi-host.py
[2026-12-06T19:31:30Z] R copied 176d29f33c1c0cfbb93a2ede11e860dada996dd87811bc3a7d3e00416ae3f6a8 /root/btc-forensics/tz71-work--stage--research--tz71-km1-v2.py
[2026-12-06T19:31:30Z] R copied 800d956cd7f850ddba8e3354e633e3baa69a9bd02d697f5c10e9851c858c24f1 /root/btc-forensics/tz71-work--stage--v1--km1-bot.py
[2026-12-06T19:31:30Z] RECLAIM PASS: 29 files considered, 29 copied, 0 already held; the forensic store 3387 -> 3416 files
[2026-12-06T19:31:30Z] PEAK 20185088 bytes; refused by the hook 0; lookups 0, requests 0; exit 0
exit=0
Sun Dec  6 07:31:35 PM UTC 2026
exit=1
/root/btc-5m-twap       076e74f [main]
/root/btc-recorder-svc  e3975b5 (detached HEAD)
```

**Commands beyond the text and departures, each named:**

1. **§0.0's read was run 18 times before the work tree existed.** The first read, 19:26:44 UTC, printed `ready=0` on
   memory alone — `MemAvailable` `191,528,960` against `201,432,000`, this session's own process then holding about
   285 MB. The Executor then ran the read in a loop: once with no pause between reads — 15 reads in the same second,
   each `ready=0`, `MemAvailable` `195,801,088` to `197,754,880` — and once with a 60 s pause, each run of the block
   followed by one added line, `raise SystemExit(0 if ready else 1)`, to end the loop at the first `ready=1`, which the
   first run of that loop printed at 19:27:11 UTC. All 17 lines are copied into `00-ready.log` by `echo`, as §0.0
   allows; the block was run again verbatim after `mkdir` into the same log, `ready=1`.
2. **G-PRINT was run on the BLOCK path**, where §3 names only §3.5's copy and §9: a read of the logs, writing only its own
   `99-selfcheck.log`, so that the logs this report quotes and §9 copies are known to carry no address, token, key or
   UUID.
3. **Reads beyond the text, each changing nothing:** `date -u` before §0.0; `free -b` and `ps -eo pid,rss,comm` on the
   capture host after the first `ready=0`; on the Kalshi host `ls -l /var/log/apt`, into `42-studio.log` (above); and
   `systemctl show` of KM1, K2 and the reader, KM1's code's SHA-256 and the stop records' and the reader's existence,
   into `95-kh-reclaim.log` before the removal; `grep` of `research/tz64-km1-unit.py` on `main` for `gzip`, and `sed`
   of the TZ's Appendix E, in the session.
4. **Not run, as the BLOCK path orders:** §3.1 to §3.4 — no branch, worktree, self-test, B-RECLAIM-SCRATCH or
   B-DEPLOY; the session directories §0.3 listed beside this one stand for the next TZ to reclaim (map §7 item 150).
5. **Nothing was refused by the session's classifier**; the Boss ran no block.
