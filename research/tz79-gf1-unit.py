#!/usr/bin/env python3
"""TZ-79 - the run that puts GF1's unit on the Kalshi host: what the run itself reads on either host. The unit's own
modes prove it and read it live (engine/gf1-bot.py); B-DEPLOY installs it (TZ-79 Appendix D).

On the capture host, from /root/tz79-work, over TZ-56a's committed instrument loaded by its SHA-256 from beside it:
    fingerprint     contract section 1 steps 3 and 4, asserted
    number          CANON hard rule 2, of the number TZ-79
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    reclaim TREE... CANON hard rule 15
On the Kalshi host, from /root/tz79-work there, under /usr/bin/python3, standard library alone:
    studio          a report, exit 0 whatever it reads: the room on `/`, the memory, each unit's state, and G-STUDIO -
                    map section 7 item 233's conditions - by TZ-72's committed reader, loaded by its SHA-256
On both:
    selftest        this file's own checks; on the capture host TZ-56a's after them

Nothing of the unit's rule, of its records or of its credentials is read here, and no request is made.

Written for CryptoTZ/TZ-79-gf1-unit.md. The TZ is the specification.
"""

import hashlib
import os
import re
import resource
import subprocess
import sys
import time
import types

if not __debug__:
    sys.stderr.write("tz79: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = "/root/tz79-work"
DISK_FLOOR = 4361691000                   # free bytes while writing: the capture host's 2,000,000,000 and a day's drain
DISK_GATE = 5661691000                    # the floor and TZ-56a's 1,300,000,000 over it; this run writes a tenth of it
K0 = ("tz56-k0-favourite.py", "7241a14afe5bde0bdeed37fb17bb9a45d59cc88e83ac319789eebedc07b335db")
T72 = ("tz72-km1-v3.py", "3444b1f7e3c42a5ca49775ffbd585bfca54ef566c33a42ddfcf206f6c36c2a34")
UA = "btc-5m-twap-tz79"
K0_SET = {"WORK": WORK, "WT": WORK + "/wt", "STATE": WORK + "/state.json", "LEDGER": WORK + "/read-ledger.jsonl",
          "RELEASE_DIR": WORK + "/release", "RELEASE_SET": WORK + "/release-set.json",
          "RELEASE_NOTES": WORK + "/release-notes.md", "VERIFY_FILE": WORK + "/verify.json", "BRANCH": "tz-79-gf1-unit",
          "TAG": "none: this run publishes no Release", "UA": UA,
          "HEADERS": {"User-Agent": UA, "Accept": "application/json", "Accept-Encoding": "gzip"},
          "MAP_REVISION": "2026-12-21-d", "MAP_ROWS": {"frozen": 99, "tracked": 2, "reported": 1}, "NUMBER": "TZ-79-",
          "OWN_TZ": "CryptoTZ/TZ-79-gf1-unit.md", "ST_ROOT": WORK + "/selftest-k0", "DISK_FLOOR": DISK_FLOOR,
          "DISK_GATE": DISK_GATE}
CAPTURE = ("fingerprint", "number", "scratch", "reclaim")
UNITS = ("km1-bot.service", "gf1-bot.service", "k2-bot.service", "kalshi-attest.timer")
SHOW_ENV = {"TZ": "UTC", "LC_ALL": "C", "SYSTEMD_COLORS": "0", "SYSTEMD_PAGER": ""}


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


def is_kalshi_host():
    return os.path.isdir("/etc/kalshi-bot") and not os.path.exists("/var/lib/btc-recorder")


def capture():
    """TZ-56a's instrument from its committed bytes, its paths and its identity this TZ's."""
    k0 = load_file(HERE, *K0)
    for name, value in K0_SET.items():
        assert hasattr(k0, name), name
        setattr(k0, name, value)
    return k0


def run(argv):
    cp = subprocess.run(argv, capture_output=True, text=True, errors="replace", timeout=60,
                        env=dict(os.environ, **SHOW_ENV))
    return cp.returncode, cp.stdout, cp.stderr


def host_lines(root="", runner=run):
    """The Kalshi host's room, memory and units, each fact under a guard of its own (CANON PART VI, its eighth rule)."""
    got = []

    def fact(name, fn):
        try:
            got.append("HOST %s: %s" % (name, fn()))
        except Exception as exc:
            got.append("HOST %s: unread, %s: %s" % (name, type(exc).__name__, str(exc)[:160]))

    def room():
        st = os.statvfs(root or "/")
        return "%d bytes, %d available" % (st.f_blocks * st.f_frsize, st.f_bavail * st.f_frsize)

    def memory():
        with open(root + "/proc/meminfo", encoding="ascii") as fh:
            m = dict(re.findall(r"^(\w+):\s+(\d+) kB$", fh.read(), re.M))
        return " ".join("%s=%d" % (k, int(m[k]) * 1024) for k in ("MemTotal", "MemAvailable", "SwapTotal", "SwapFree"))

    def state(unit):
        rc, so, se = runner(["systemctl", "show", unit, "-p", "ActiveState", "-p", "UnitFileState", "-p", "NRestarts",
                             "-p", "MainPID", "-p", "MemoryPeak"])
        assert rc == 0, "exit %s %s" % (rc, se[:80])
        return " ".join(so.split())
    fact("`/`", room)
    fact("memory", memory)
    for unit in UNITS:
        fact(unit, lambda u=unit: state(u))
    return got


def studio_lines(root="", runner=run):
    t72 = load_file(HERE, *T72)
    t72.MODE[0] = "studio"
    try:
        return t72.studio_report(t72.studio_facts(root=root or "/", runner=None if runner is run else runner))
    finally:
        t72.MODE[0] = None


def mode_studio():
    lines, rc = studio_lines()
    for ln in host_lines() + lines:
        out(ln)
    out("STUDIO READ: a report, which the run goes on past; TZ-72's reader ended %d" % rc)
    return 0


def mode_selftest():
    n = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        n[0] += 1

    root = "%s/selftest-%d" % (WORK, os.getpid())
    os.makedirs(root + "/proc")
    asked = []

    def runner(argv, timeout=60):
        asked.append(argv[0])
        return (1, "", "none") if argv[2:3] == ["k2-bot.service"] or argv[0] != "systemctl" else (
            0, "ActiveState=active\nNRestarts=0\n", "")
    try:
        got = host_lines(root, runner)
        ok(re.fullmatch(r"HOST `/`: \d+ bytes, \d+ available", got[0]) and got[1].startswith("HOST memory: unread, F") and
           len(got) == 2 + len(UNITS) and got[2] == "HOST km1-bot.service: ActiveState=active NRestarts=0" and
           "HOST k2-bot.service: unread, AssertionError: exit 1" in got[4], "a fact unread is named, and the read goes on")
        with open(root + "/proc/meminfo", "w", encoding="ascii") as fh:
            fh.write("MemTotal: 10 kB\nMemAvailable: 4 kB\nSwapTotal: 2 kB\nSwapFree: 1 kB\n")
        ok(host_lines(root, runner)[1] == "HOST memory: MemTotal=10240 MemAvailable=4096 SwapTotal=2048 SwapFree=1024",
           "the memory in bytes")
        lines, rc = studio_lines(root, runner)
        ok(rc == 4 and lines[-1].startswith("G-STUDIO FAIL: ") and set(asked) == {"systemctl"},
           "G-STUDIO by TZ-72's reader over a host of its own that keeps none of the conditions")
        try:
            load_file(HERE, T72[0], "0" * 64)
            said = ""
        except AssertionError as exc:
            said = str(exc)
        ok("BLOCKED" in said, "a file at another hash refused")
    finally:
        for d, _sub, files in os.walk(root, topdown=False):
            for f in files:
                os.remove(os.path.join(d, f))
            os.rmdir(d)
    out("SELFTEST PASS: %d checks" % n[0])
    return 0


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    assert mode in CAPTURE + ("studio", "selftest"), "modes: %s" % " ".join(CAPTURE + ("studio", "selftest"))
    assert (len(rest) >= 1) if mode == "reclaim" else len(rest) == (mode == "scratch"), argv
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    assert mode == "selftest" or (mode == "studio") == is_kalshi_host(), "BLOCKED: %s on the other host" % mode
    k0, rc = None, 1
    try:
        if mode in ("studio", "selftest"):
            rc = mode_studio() if mode == "studio" else mode_selftest()
            if mode == "studio" or is_kalshi_host():
                return rc
        k0 = capture()
        k0.MODE[0] = mode
        rc = {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch,
              "reclaim": lambda *t: k0.mode_reclaim(list(t)), "selftest": k0.mode_selftest}[mode](*rest) or 0
        return rc
    finally:                              # printed on every exit, a BLOCK's and a failed assert's included
        out("PEAK %d bytes; refused by the hook %d; exit %s" % (
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024, len(k0.REFUSED) if k0 else 0, rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
