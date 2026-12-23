#!/usr/bin/env python3
"""TZ-83a - EQ0's gate, made from the replies TZ-83 kept: its dates, its rule, its reading and its decisions are TZ-83's,
whose committed instrument, research/tz83-eq0-quakes.py, is loaded by its SHA-256 and executed as it stands. One term is
corrected, the last of its G-READ: it counted a market in which the venue itself counts no contract as a market the venue
no longer serves whole. Here a market counts against the gate where the venue counts contracts in it and its tapes gave
no trade.

    fingerprint     contract section 1 steps 3 and 4, asserted
    number          CANON hard rule 2, of the number TZ-83a
    scratch OWN     the UUID directories beside this session's, each named live or earlier
    selftest        TZ-56a's checks and TZ-83's, then this file's own; no request
    restore         the replies TZ-83 kept, from the forensic store, each file at the SHA-256 its report names
    read            the rehearsal and the 86 dates once more from those replies alone, byte for byte TZ-83's; then G-READ
    score           TZ-83's reading; a second run writes the same bytes
    pack            the Release's set
    verify          the Release proved with no credential
    reclaim TREE... CANON hard rule 15

Requests: GitHub's in verify, git against origin, and no other - the venue is not asked. It writes under
/root/tz83a-work/ and, in reclaim, new files in /root/btc-forensics/. Exit 0: every assert of the mode held. Exit 1: one
failed, and its message names it.

Written for CryptoTZ/TZ-83a-eq0-quakes.md; the TZ is the specification.
"""

import contextlib
import hashlib
import json
import os
import resource
import shutil
import sys
import time
import types
from fractions import Fraction as Fr

if not __debug__:
    sys.stderr.write("tz83a: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz83a-eq0-quakes.py"
EQ = ("tz83-eq0-quakes.py", "bde423dfba0cedfb2dcb7e7c142e2595a7933a2091dab039db30cfe8946e7888")
WORK = "/root/tz83a-work"


def load():
    """TZ-83's committed instrument, executed from the very bytes whose SHA-256 is asserted."""
    path = os.path.join(HERE, EQ[0])
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == EQ[1], "BLOCKED: %s sha256 %s, required %s" % (path, got, EQ[1])
    mod = types.ModuleType("tz83")
    mod.__file__ = path
    sys.modules["tz83"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


q = load()
k0, out, was = q.k0, q.out, q.WORK


def moved(value):
    """A path of TZ-83's work tree, in this TZ's; anything else as it is. Pure."""
    return WORK + value[len(was):] if isinstance(value, str) and (value + "/").startswith(was + "/") else value


OWN = {"BRANCH": "tz-83a-eq0-quakes", "TAG": "tz-83a-eq0-inputs", "UA": "btc-5m-twap-tz83a"}
SET = {name: moved(value) for name, value in q.K0_SET.items()}
SET.update(OWN, HEADERS=dict(q.K0_SET["HEADERS"], **{"User-Agent": OWN["UA"]}), MAP_REVISION="2026-12-23-c",
           MAP_ROWS={"frozen": 112, "tracked": 2, "reported": 1}, NUMBER="TZ-83a-",
           OWN_TZ="CryptoTZ/TZ-83a-eq0-quakes.md", NET_MODES=())
for _name in ("WORK", "WT", "RUN", "REH", "REREAD", "ST_ROOT"):
    setattr(q, _name, moved(getattr(q, _name)))
for _name, _value in dict(OWN, PYFILE=PYFILE).items():
    setattr(q, _name, _value)


def settle(names):
    """TZ-56a's instrument, and TZ-83's own table of its names, at `names`."""
    q.K0_SET.update(names)
    for name, value in names.items():
        setattr(k0, name, value)


settle(SET)

# ---- the replies TZ-83 kept, and the files it made of them: the report's own bytes and SHA-256 (TZ-83a section 1.3) --

KEPT = (("run/raw.jsonl.gz", 1640011, "be453a588047a335f3625c2dc413e94ec13ec3689f8187064e821845f807196c"),
        ("run/raw.jsonl.gz.idx", 6173, "1981a37ca0a4035483ea2faa28ecea1a9a3a1161139526a38f758d7228bc8c40"),
        ("rehearsal/raw.jsonl.gz", 874297, "64b93243dfc16de349bd4c96e9f5c83a81e8243bf92ee42f88156b63b4e23299"),
        ("rehearsal/raw.jsonl.gz.idx", 1758, "1a190918fa0f100ad156a999d893d916442eeb94597662b5dc4378596fa6c616"))
MADE = {"rehearsal": ("48fbd0a6b39cfb99dca21063eac31f6f7914e669d15e284aa919b134c2b7b1d9",
                      "9cca652f92c52c939c7a967670278ae532cc42af0c1bf362b99ae511fb9c297f",
                      "42231c72567fb052ba37bbf184e0e5e66b11a10071819d74c31d2cedef976df0"),
        "run": ("48f56ebbf8f3b01fd4d690a5a97d86c9be0b28f51e8fd6f5d6a6c1d5400c8225",
                "1975afeb543f720299b2e15737dc7ec4548552872ef9dea479f42a8788870f02",
                "c929fea12ad343e13a22667cc125ca448fbc179356e9794cff83978a8a25fb94")}


def restore(kept, store, dest):
    """Each kept file from the forensic store to its place under `dest`, asserted at its bytes and SHA-256 first."""
    for rel, size, sha in kept:
        src, path = os.path.join(store, os.path.basename(was) + "--" + rel.replace("/", "--")), os.path.join(dest, rel)
        with open(src, "rb") as fh:
            data = fh.read()
        assert (len(data), k0.sha256_bytes(data)) == (size, sha), "BLOCKED: G-RESTORE: %s is not TZ-83's" % src
        os.makedirs(os.path.dirname(path), exist_ok=True)
        k0.write_once(path, data)
    return len(kept)


def again(days, root, made):
    """A phase's three files once more from its kept replies alone, every reply used, each at TZ-83's SHA-256."""
    src = k0.Source(k0.Sink(os.path.join(root, q.RAW)))
    got = q.read_days(days, src, root)
    assert src.i == src.kept, "DETERMINISM FAIL: %d of %d kept replies used" % (src.i, src.kept)
    same = sum(got["sha256"][name] == sha for name, sha in zip(q.FILES, made))
    assert same == len(q.FILES), "DETERMINISM FAIL: %d of %d files are TZ-83's" % (same, len(q.FILES))
    out("DETERMINISM PASS: %s: %d of %d files TZ-83's byte for byte, from its %d kept replies" % (
        os.path.basename(root), same, len(q.FILES), src.kept))
    return got


def silent(rows):
    """(the markets without a trade; those among them in which the venue counts a contract). Pure."""
    none = [r for r in rows if not r["trades"]]
    return len(none), sum(Fr(r["volume"]) > 0 for r in none)


def read_ok(dates, whole, unserved, need):
    """G-READ: every date, four at most short of a strike, and no market whose trades the venue counts and does not
    serve. Pure."""
    return dates == need and whole >= need - 4 and not unserved


def restored(st):
    """Nothing is read before the kept files are TZ-83's. Pure."""
    assert st.get("restore"), "BLOCKED: no G-RESTORE PASS recorded"


# ---- modes -----------------------------------------------------------------------------------------------------------


def mode_restore():
    k0.floor_check()
    n = restore(KEPT, k0.FORENSICS, WORK)
    st = k0.load_state()
    st["restore"] = k0.utc(time.time())
    k0.save_state(st)
    out("G-RESTORE PASS: %d of %d files, each at the SHA-256 TZ-83's report names" % (n, len(KEPT)))


def mode_read():
    """The rehearsal against the Architect's figures, then the 86 dates, both from the kept replies; G-READ corrected."""
    k0.floor_check()
    st = k0.load_state()
    restored(st)
    got = again(q.REHEARSAL, q.REH, MADE["rehearsal"])
    shocks = q.the_shocks()
    equal, lines = q.compare(q.book_of(q.REH, {d: q.Odds(shocks, d) for d in q.REHEARSAL}), q.EXPECTED)
    for ln in lines:
        out(ln)
    ok = got["dates"] == len(q.REHEARSAL) and equal >= q.REH_EQUAL
    out("G-REHEARSAL %s: %d of %d dates, %d equal" % ("PASS" if ok else "FAIL", got["dates"], len(q.REHEARSAL), equal))
    assert ok, "BLOCKED: G-REHEARSAL"
    got = again(q.UNREAD, q.RUN, MADE["run"])
    none, unserved = silent(q.jsonl(q.RUN, q.FILES[0]))
    ok = read_ok(got["dates"], got["whole"], unserved, len(q.UNREAD))
    out("G-READ %s: %d of %d dates, %d of them with all ten strikes; %d markets, %d without a trade, %d of these with a "
        "contract by the venue's own count; %d trades, %d in their date" % (
            "PASS" if ok else "FAIL", got["dates"], len(q.UNREAD), got["whole"], got["markets"], none, unserved,
            got["trades"], got["inside"]))
    assert ok and none == got["silent"], "BLOCKED: G-READ"
    now = k0.utc(time.time())
    st.update(rehearse={"at": now, "equal": equal}, read=dict(got, at=now), reread=now)
    k0.save_state(st)


# ---- the self-test ---------------------------------------------------------------------------------------------------


@contextlib.contextmanager
def as_tz83():
    """TZ-83's own number and asking modes, for its self-test alone, which asserts them; this TZ's again after."""
    names = ("NUMBER", "NET_MODES")
    settle({"NUMBER": "TZ-83-", "NET_MODES": q.NET_MODES})
    try:
        yield
    finally:
        settle({name: SET[name] for name in names})


def mode_selftest():
    with as_tz83():
        q.mode_selftest()
    n = [0]

    def ok(cond, what):
        assert cond, "SELFTEST FAIL: " + what
        n[0] += 1

    def says(fn, *args):
        try:
            fn(*args)
        except (AssertionError, k0.GuardError, OSError) as exc:
            return str(exc) or "refused"
        return ""
    # this TZ's names stand everywhere, and TZ-83's nowhere
    left = [(m.__name__, name) for m in (q, k0) for name, value in vars(m).items() for v in (
        value.values() if isinstance(value, dict) else value if isinstance(value, (tuple, list)) else (value,))
        if isinstance(v, str) and (v + "/").startswith(was + "/")]
    ok(not left and (k0.NUMBER, k0.OWN_TZ, k0.TAG, k0.BRANCH, k0.UA, k0.HEADERS["User-Agent"], k0.NET_MODES) == (
        "TZ-83a-", "CryptoTZ/TZ-83a-eq0-quakes.md", q.TAG, q.BRANCH, "btc-5m-twap-tz83a", "btc-5m-twap-tz83a", ()) and
       (q.TAG, q.BRANCH, q.PYFILE) == ("tz-83a-eq0-inputs", "tz-83a-eq0-quakes", PYFILE),
       "a name of TZ-83's left standing: %r" % left)
    ok([moved(v) for v in (was, was + "/run", was + "2/run", 7)] == [WORK, WORK + "/run", was + "2/run", 7] and
       (q.RUN, q.REH, k0.STATE, k0.RELEASE_SET) == tuple(WORK + x for x in (
           "/run", "/rehearsal", "/state.json", "/release-set.json")), "a path of the tree moved, and no other")
    # the kept replies
    ok([rel for rel, _n, _s in KEPT] == ["%s/%s%s" % (d, q.RAW, x) for d in ("run", "rehearsal") for x in ("", ".idx")] and
       sorted(MADE) == ["rehearsal", "run"] and all(len(v) == len(q.FILES) for v in MADE.values()) and
       len({s for _r, _n, s in KEPT} | set(sum(MADE.values(), ()))) == 10 and
       all(k0.TOKEN.fullmatch(s) and len(s) == 64 for s in [s for _r, _n, s in KEPT] + list(sum(MADE.values(), ()))),
       "four kept files and six made, each at a SHA-256 of its own")
    root = q.ST_ROOT
    store, dest = root + "/store", root + "/dest"
    os.makedirs(store)
    kept = []
    for rel, src in (("run/raw.jsonl.gz", "/raw"), ("run/raw.jsonl.gz.idx", "/raw.idx")):
        shutil.copyfile(root + src, store + "/tz83-work--" + rel.replace("/", "--"))
        kept.append((rel, os.path.getsize(root + src), k0.sha256_file(root + src)))
    ok(restore(kept, store, dest) == 2 and [k0.sha256_file(dest + "/" + r) for r, _n, _s in kept] == [k[2] for k in kept] and
       restore(kept, store, dest) == 2, "the kept files restored, and once more the same")
    ok(all("is not TZ-83's" in says(restore, [x], store, root + "/other") for x in (
        (kept[0][0], kept[0][1], "0" * 64), (kept[0][0], kept[0][1] + 1, kept[0][2]))) and
       not os.path.exists(root + "/other") and "No such file" in says(restore, [("run/none", 1, "0" * 64)], store, dest),
       "another file refused before a byte of it is written")
    made = tuple(k0.sha256_file(root + "/one/" + x) for x in q.FILES)
    got = again(q.ST_DAYS, dest + "/run", made)
    ok(got["silent"] == 15 and got["markets"] == 19, "a phase again from its kept replies")
    ok("2 of 3 files" in says(again, q.ST_DAYS, dest + "/run", made[:2] + ("0" * 64,)) and
       "is " in says(again, q.ST_DAYS[1:], dest + "/run", made), "a file that is not TZ-83's; another set's requests")
    sink = k0.Sink(dest + "/run/" + q.RAW)
    used = len(sink.lengths())
    sink.append(used, "https://api.elections.kalshi.com/more", b"{}")
    ok("%d of %d kept replies used" % (used, used + 1) in says(again, q.ST_DAYS, dest + "/run", made), "a reply left over")
    # the corrected condition
    rows = list(q.jsonl(root + "/one", q.FILES[0]))
    ok(silent(rows) == (15, 15) and silent([dict(r, volume="0.00") if not r["trades"] else r for r in rows]) == (15, 0) and
       silent([{"trades": 0, "volume": "0"}, {"trades": 0, "volume": "0.01"}, {"trades": 3, "volume": "9"}]) == (2, 1),
       "a market the venue counts nothing in is whole; one whose contracts it counts and does not serve is not")
    ok([read_ok(*x) for x in ((86, 86, 0, 86), (86, 82, 0, 86), (86, 81, 0, 86), (85, 85, 0, 86), (86, 86, 1, 86))] == [
        True, True, False, False, False], "G-READ's three conditions")
    # the order of the modes, and what the hook lets through
    ok("no G-RESTORE PASS" in says(restored, {}) and not says(restored, {"restore": 1}) and
       "a PASS before the score" in says(q.answer_gate, {"restore": 1}), "nothing before the pass it needs")
    ok(not any(k0.policy(mode, "urllib.Request", (q.KALSHI,)) is None for mode in (
        "restore", "read", "score", "pack", "probe", "rehearse", "verify")) and
       k0.policy("verify", "urllib.Request", ("https://api.github.com/x",)) is None, "the venue asked by no mode")
    held = k0.FORENSICS + "/tz83-work--run--raw.jsonl.gz"
    ok(k0.policy("restore", "open", (held, "rb", 0)) is None and k0.policy("restore", "open", (held, "wb", 0)) and
       k0.policy("read", "open", ("/root/tz83-work/run/x", "w", 0)) and
       k0.policy("read", "open", ("/var/lib/wx1-paper/state.json", "r", 0)),
       "the forensic store read and never written, TZ-83's tree and the paper run's record left alone")
    shutil.rmtree(root)
    out("SELFTEST PASS: %d checks of TZ-83a's own" % n[0])


# ---- main ------------------------------------------------------------------------------------------------------------


def main(argv):
    mode, rest = (argv or [""])[0], argv[1:]
    table = {"fingerprint": k0.mode_fingerprint, "number": k0.mode_number, "scratch": k0.mode_scratch,
             "selftest": mode_selftest, "restore": mode_restore, "read": mode_read, "score": q.mode_score,
             "pack": q.mode_pack, "verify": k0.mode_verify, "reclaim": lambda *t: k0.mode_reclaim(list(t))}
    assert mode in table and (len(rest) >= 1 if mode == "reclaim" else len(rest) == (mode == "scratch")), \
        "modes: %s" % " ".join(table)
    assert os.getcwd() == WORK, "run from %s, not %s" % (WORK, os.getcwd())
    k0.MODE[0], rc = mode, 1
    try:
        if mode in ("restore", "read", "score", "pack"):
            rec = {"mode": mode, "at": k0.utc(time.time()), "file": k0.sha256_file(os.path.join(HERE, PYFILE))}
            with open(k0.LEDGER, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, sort_keys=True) + "\n")
        table[mode](*rest)
        rc = 0
        return rc
    finally:                              # printed on every exit, a BLOCK's and a failed assert's included
        out("PEAK %d bytes; refused by the hook %d; exit %d" % (
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024, len(k0.REFUSED), rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (AssertionError, RuntimeError) as failed:
        out("ASSERT %s" % failed)
        sys.exit(1)
