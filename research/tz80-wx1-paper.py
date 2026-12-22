#!/usr/bin/env python3
"""TZ-80 - the run that puts WX1, the weather rule's paper run, on the capture host: what the run itself reads there.
The unit's own modes prove it and read it live (research/wx1-paper.py); B-DEPLOY installs it (TZ-80 Appendix E).

From /root/tz80-work, over TZ-56a's committed instrument loaded by its SHA-256 from beside it:
    fingerprint     contract section 1 steps 3 and 4, asserted
    number          CANON hard rule 2, of the number TZ-80
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    reclaim TREE... CANON hard rule 15
    selftest        this file's own check, then TZ-56a's

It makes no request but git's, and reads nothing of the unit's record. Written for CryptoTZ/TZ-80-wx1-paper.md; the TZ
is the specification.
"""

import hashlib
import os
import resource
import sys
import time
import types

if not __debug__:
    sys.stderr.write("tz80: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = "/root/tz80-work"
DISK_FLOOR = 4361691000                   # free bytes while writing: the capture host's 2,000,000,000 and a day's drain
DISK_GATE = 5661691000                    # the floor and TZ-56a's 1,300,000,000 over it; this run writes a tenth of it
K0 = ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db")
UA = "btc-5m-twap-tz80"
K0_SET = {"WORK": WORK, "WT": WORK + "/wt", "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl",
          "RELEASE_DIR": WORK + "/release", "RELEASE_SET": WORK + "/release-set.json",
          "RELEASE_NOTES": WORK + "/release-notes.md", "VERIFY_FILE": WORK + "/verify.json", "BRANCH": "tz-80-wx1-paper",
          "TAG": "none: this run publishes no Release", "UA": UA,
          "HEADERS": {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"},
          "MAP_REVISION": "2026-12-21-h", "MAP_ROWS": {"frozen": 102, "tracked": 2, "reported": 1}, "NUMBER": "TZ-80-",
          "OWN_TZ": "CryptoTZ/TZ-80-wx1-paper.md", "ST_ROOT": WORK + "/selftest-k0", "DISK_FLOOR": DISK_FLOOR,
          "DISK_GATE": DISK_GATE}


def out(msg):
    sys.stdout.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg))
    sys.stdout.flush()


def load_file(here, name, sha):
    """A committed Python file executed as a module from the very bytes whose SHA-256 is asserted."""
    path = os.path.join(here, name)
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == sha, "BLOCKED: %s sha256 %s, required %s" % (path, got, sha)
    mod = types.ModuleType(name.split("-")[0])
    mod.__file__ = path
    sys.modules[mod.__name__] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


def capture():
    """TZ-56a's instrument from its committed bytes, its paths and its identity this TZ's."""
    k0 = load_file(HERE, *K0)
    for name, value in K0_SET.items():
        assert hasattr(k0, name), name
        setattr(k0, name, value)
    return k0


def mode_selftest(k0):
    try:
        load_file(HERE, K0[0], "0" * 64)
        said = ""
    except AssertionError as exc:
        said = str(exc)
    assert "BLOCKED" in said and (k0.NUMBER, k0.WORK, k0.OWN_TZ) == ("TZ-80-", WORK, K0_SET["OWN_TZ"]), "SELFTEST FAIL"
    out("SELFTEST PASS: 2 checks")
    k0.mode_selftest()


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    modes = ("fingerprint", "number", "scratch", "reclaim", "selftest")
    assert mode in modes and (len(rest) >= 1 if mode == "reclaim" else len(rest) == (mode == "scratch")), "modes: %s" % (
        " ".join(modes))
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    k0, rc = None, 1
    try:
        k0 = capture()
        k0.MODE[0] = mode
        {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch,
         "reclaim": lambda *t: k0.mode_reclaim(list(t)), "selftest": lambda: mode_selftest(k0)}[mode](*rest)
        rc = 0
        return rc
    finally:                              # printed on every exit, a BLOCK's and a failed assert's included
        out("PEAK %d bytes; refused by the hook %d; exit %s" % (
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024, len(k0.REFUSED) if k0 else 0, rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as failed:
        out("ASSERT %s" % failed)
        sys.exit(1)
