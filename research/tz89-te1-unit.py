#!/usr/bin/env python3
"""TZ-89 - the run that puts TE1's unit on the Kalshi host in KM1's place: TZ-79's committed instrument, by its SHA-256,
pointed at this run. The unit's own modes prove it and read it live (engine/te1-bot.py); B-DEPLOY installs it.

On the capture host, from /root/tz89-work, over TZ-56a's committed instrument, which TZ-79's loads by its SHA-256:
    fingerprint     contract section 1 steps 3 and 4, asserted
    number          CANON hard rule 2, of the number TZ-89
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    reclaim TREE... CANON hard rule 15
On the Kalshi host, from /root/tz89-work there, under /usr/bin/python3, standard library alone:
    studio          a report, exit 0 whatever it reads: the room on `/`, the memory, each unit's state, TE1's and WX2's
                    among them, and G-STUDIO by TZ-72's committed reader
On both:
    selftest        TZ-79's own checks, with this run's paths and units; on the capture host TZ-56a's after them

Written for CryptoTZ/TZ-89-te1-unit.md. The TZ is the specification.
"""

import hashlib
import os
import sys
import types

if not __debug__:
    sys.stderr.write("tz89: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = "/root/tz89-work"
T79 = ("tz79-gf1-unit.py", "83102f1199483f8b4f35e21c5c527cf194a610a5c655bd10a6c8af756539acb9")
UA = "btc-5m-twap-tz89"
SET = {"WORK": WORK, "WT": WORK + "/wt", "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl",
       "RELEASE_DIR": WORK + "/release", "RELEASE_SET": WORK + "/release-set.json", "RELEASE_NOTES": WORK +
       "/release-notes.md", "VERIFY_FILE": WORK + "/verify.json", "BRANCH": "tz-89-te1-unit", "UA": UA, "HEADERS": {
           "User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"}, "MAP_REVISION": "2026-12-25-b",
       "MAP_ROWS": {"frozen": 119, "tracked": 2, "reported": 1}, "NUMBER": "TZ-89-", "OWN_TZ":
       "CryptoTZ/TZ-89-te1-unit.md", "ST_ROOT": WORK + "/selftest-k0"}


def pointed():
    """TZ-79's instrument from its committed bytes, its paths, its identity and its units this run's."""
    path = os.path.join(HERE, T79[0])
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == T79[1], "BLOCKED: %s sha256 %s, required %s" % (path, got, T79[1])
    mod = types.ModuleType("tz79")
    mod.__file__ = path
    exec(compile(raw, path, "exec"), mod.__dict__)
    assert set(SET) < set(mod.K0_SET), sorted(set(SET) - set(mod.K0_SET))
    mod.WORK, mod.UNITS = WORK, mod.UNITS + ("te1-bot.service", "wx2-bot.service")
    mod.K0_SET = dict(mod.K0_SET, **SET)
    return mod


if __name__ == "__main__":
    t79 = pointed()
    try:
        sys.exit(t79.main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as exc:
        t79.out("ASSERT %s" % exc)
        sys.exit(1)
