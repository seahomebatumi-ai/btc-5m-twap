#!/usr/bin/env python3
"""TZ-70a - the capture host's SSH by key alone. TZ-70 added the Boss's key to root's and changed nothing else: his next
login was made by password. This file reads whether sshd accepts that key for root - by a connection that offers its
public line alone and is told so before any signature - and whether he has logged in by it; waits for that login where
he has not; and then installs TZ-58's drop-in, in TZ-70's text, under a guard, and keeps it only where sshd itself
answers that a password is refused and his key accepted: else every change is undone at once. It asks nothing at a
terminal and waits for no login of his once sshd is changed. The reads, the judgements and the changes it shares with
TZ-70 are TZ-70's committed instrument, research/tz70-capture-host-ssh.py, loaded by its SHA-256 from this file's
directory.

On the capture host, from /root/tz70a-work, under /root/tz04a-env:
    fingerprint     map section 0 against the primary checkout (TZ-70's code)
    number          CANON hard rule 2, of the number TZ-70a (TZ-70's code)
    refs            origin's refs by kind; no branch of this TZ yet (TZ-70's code)
    scratch OWN     the UUID directories beside this session's own, each named live or earlier (TZ-70's code)
    reclaim TREE... the work tree's files into the forensic store (TZ-70's code)
    ssh before      TZ-70's facts of sshd and G-PRE; root's logins by a password by the address they came from, each
                    address a number; what every login account but root may do as root; G-KEY
    ssh after       the facts again and G-SSH
    await before    the Boss's next login as root: by his key, KEY; by a password, PASSWORD; none in its bound, NONE
    await after     his next login by his key once sshd is changed; recorded, judging nothing
    harden          B-HARDEN: root by key alone under a guard, kept where sshd's own answers hold, else undone
    selftest        TZ-70's 144 checks under TZ-70's own identity, then this file's own: each mode on a tree of its own
                    under that mode's own audit policy, the host's processes stood in by scripts on PATH

No mode prints an address, a password hash, a key's text, a key's comment or a token. Two audit hooks, TZ-70's and this
file's, each refuse what TZ-70a section 2 does not give the running mode; no mode opens a socket.

Written for CryptoTZ/TZ-70a-capture-host-ssh.md. The TZ is the specification.
"""

import calendar
import hashlib
import json
import os
import re
import signal
import sys
import time
import types

if not __debug__:
    sys.stderr.write("tz70a: refuses to run with asserts disabled (-O); every check is an assert\n")
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
PYFILE = "tz70a-capture-host-ssh.py"

# ---- TZ-70's instrument, by its SHA-256 (map section 0: a frozen row) ----------------------------------------------

T70_REL = "research/tz70-capture-host-ssh.py"
T70_SHA256 = "e652d4094922a30016c7f6247d86e3522ae05d802e76bfd3789f29e2e0775b07"


def load_t70(path):
    """TZ-70's instrument, executed from the very bytes whose SHA-256 is asserted; its audit hook is installed then and
    governs this process beside this file's."""
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    assert got == T70_SHA256, "BLOCKED: %s sha256 %s, required %s" % (path, got, T70_SHA256)
    mod = types.ModuleType("tz70")
    mod.__file__ = path
    sys.modules["tz70"] = mod
    exec(compile(raw, path, "exec"), mod.__dict__)
    return mod


t70 = load_t70(os.path.join(HERE, os.path.basename(T70_REL)))
out, utc = t70.out, t70.utc
W, ROOT = t70.W, t70.ROOT                 # the work tree and the root every host path is read under: one list, shared

# ---- this TZ's constants: none of them is measured by this run -----------------------------------------------------

MAP_REVISION = "2026-12-19-f"
MAP_ROWS = {"frozen": 96, "tracked": 2, "reported": 1}
NUMBER = "TZ-70a-"
OWN_TZ = "CryptoTZ/TZ-70a-capture-host-ssh.md"
BRANCH = "tz-70a-capture-host-ssh"
WORK = "/root/tz70a-work"
GUARD = "tz70a-ssh-revert"                # the guard's transient timer: t70.GUARD_S, 600 s
BOSS_FP = ["SHA256:MLSVOayuUSvErsCyUFbj8w4HuKspqDpOf/Y5ofv18IE"]     # his key, as TZ-70 added it (its report, 2.6)
KEY_ADDED = 1797442129                    # 2026-12-16 17:28:49 UTC, the instant TZ-70 added it
POLL_S = 5
AWAIT_S = {"before": 6600, "after": 900}  # inside Claude Code's 7,200 s for a background command (map section 7, 254)
AWAIT_EXIT = {"KEY": 0, "PASSWORD": 3, "NONE": 4}
IN_FORCE_TRIES = 5                        # reads of sshd's answers after the reload, a second apart: all hold at one
SHOWN_LOGINS = 5                          # an address with no more logins than these has each instant printed
HARDEN_EXIT = {"HARDENED": 0, "FAILED": 6, "ABORTED": 7, "REFUSED": 8}
SIGNALS = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)
POWER_GROUPS = ("root", "sudo", "admin", "wheel", "docker", "lxd", "disk", "shadow")      # a way to root each
ACCEPTS_RE = re.compile(r"^debug1: Server accepts key: .* (SHA256:[A-Za-z0-9+/]{43})(?: |$)", re.M)

# ---- this file's audit hook: TZ-70a section 2, beside TZ-70's own policy -------------------------------------------

MODE = [None]
REFUSED = []
T70_MODE = {"fingerprint": "fingerprint", "number": "number", "refs": "refs", "scratch": "scratch",
            "reclaim": "reclaim", "ssh": "ssh", "await": "ssh", "harden": "boss", "selftest": "selftest"}
PROCESSES = {"number": ("git",), "refs": ("git",), "scratch": ("stat",), "reclaim": ("git", "stat"),
             "ssh": ("sshd", "ssh", "systemctl", "journalctl", "ip", "sudo"), "await": ("journalctl",),
             "harden": ("sshd", "ssh", "systemctl", "journalctl", "ip", "systemd-run")}


class GuardError(RuntimeError):
    pass


def ssh_directory(p):
    """Whether `p` is an account's .ssh directory or anything in it. Pure."""
    return "/.ssh/" in p + "/"


def policy(mode, event, args):
    """None where TZ-70a section 2 allows the event in this mode; otherwise the reason it is refused. It refuses what
    TZ-70's policy would give the modes this file runs under its names - any change to an account's SSH files, a
    process beyond the mode's own - and leaves every other rule to TZ-70's, which governs the same process. Pure."""
    if event == "subprocess.Popen":
        exe = args[0] if args and args[0] else (args[1][0] if len(args) > 1 and args[1] else "")
        exe = os.path.basename(os.fsdecode(exe) if isinstance(exe, bytes) else str(exe))
        return None if exe in PROCESSES.get(mode, ()) else "a process %s in mode %s" % (exe, mode)
    if event in t70.CHANGE_EVENTS:
        for a in args[:2]:
            if isinstance(a, (str, bytes)) and ssh_directory(os.path.normpath(os.fsdecode(a))):
                return "%s of %s: no account's SSH files are changed" % (event, os.fsdecode(a))
    if event == "open":
        p = t70._path(args[0]) if args and isinstance(args[0], (str, bytes)) else None
        if p and ssh_directory(p) and t70._writing(args[1] if len(args) > 1 else None,
                                                   args[2] if len(args) > 2 else None):
            return "a write to %s: no account's SSH files are changed" % p
    return None


def _audit(event, args):
    if MODE[0] in (None, "selftest") or (event not in ("open", "subprocess.Popen") and event not in t70.CHANGE_EVENTS):
        return
    why = policy(MODE[0], event, args)
    if why is not None:
        REFUSED.append((event, str(args[0])[:80] if args else ""))
        raise GuardError("%s refused in mode %s: %s" % (event, MODE[0], why))


sys.addaudithook(_audit)

# ---- TZ-70's code pointed at this TZ: its identity, its work tree, its guard, its log ------------------------------


def literal_reading(sha_by):
    """This file's literals of committed artifacts against map section 0's frozen rows they quote. Pure."""
    return {"T70_SHA256 " + T70_REL: sha_by.get(T70_REL) == T70_SHA256,
            "SSHD_SHA256 t70.SSHD_TEXT": t70.sha256_bytes(t70.SSHD_TEXT.encode("utf-8")) == t70.SSHD_SHA256}


T70_IDENTITY = {k: getattr(t70, k) for k in ("NUMBER", "OWN_TZ", "BRANCH", "GUARD", "EXECS", "literal_reading",
                                             "blog", "MAP_REVISION", "MAP_ROWS")}      # TZ-70's own, its self-test's
T70_SET = {"NUMBER": NUMBER, "OWN_TZ": OWN_TZ, "BRANCH": BRANCH, "GUARD": GUARD, "literal_reading": literal_reading,
           "EXECS": dict(t70.EXECS, ssh=t70.EXECS["ssh"] + ("sudo",)), "blog": out, "MAP_REVISION": MAP_REVISION,
           "MAP_ROWS": MAP_ROWS}


def point(table):
    for k, v in table.items():
        setattr(t70, k, v)


t70.WORK, W[0] = WORK, WORK
point(T70_SET)

# ---- the readings: pure --------------------------------------------------------------------------------------------


def own_line(text, fp):
    """The type and base64 of the key `fp` in an authorized_keys text, on a line that carries no options; else None.
    Pure."""
    for ln in (text or "").split("\n"):
        f = ln.split()
        if len(f) >= 2 and f[0] in t70.KEY_TYPES:
            try:
                if t70.key_of(f[0], f[1])[2] == fp:
                    return f[0], f[1]
            except ValueError:
                continue
    return None


def key_verdict(line, accepted, logins):
    """G-KEY: MISSING - the Boss's key on no line of root's without options; NOT-ACCEPTED - sshd does not take it for
    root; UNPROVEN - accepted, and no login of root by it since it was added; PROVEN - his login by it seen. Pure."""
    if line is None:
        return "MISSING"
    if not accepted:
        return "NOT-ACCEPTED"
    return "PROVEN" if logins > 0 else "UNPROVEN"


def logins_by(rows, fp, floor_us=0):
    """Of the journal's acceptances, root's by the key `fp` after `floor_us`: their realtimes in microseconds. Pure."""
    return sorted(t for t, method, user, _addr, kfp in rows
                  if t > floor_us and user == "root" and method == "publickey" and kfp == fp)


def by_password(rows, floor_us=0, user=None):
    """Of the journal's acceptances, those by a password or keyboard-interactive after `floor_us`, of `user` or of any
    account: their realtimes in microseconds. Pure."""
    return sorted(t for t, method, u, _addr, _kfp in rows if t > floor_us and user in (None, u)
                  and (method == "password" or method.startswith("keyboard-interactive")))


def by_address(rows):
    """Root's logins by a password or keyboard-interactive, by the address they came from: each address a number in the
    order of its first login, its network - an IPv4 address's first two octets, an IPv6 address's first three groups -
    a number too, and its logins' realtimes. No address is returned. Pure."""
    nets, found = {}, {}
    for t, method, user, addr, _kfp in sorted(rows, key=lambda r: r[0]):
        if user == "root" and (method == "password" or method.startswith("keyboard-interactive")):
            net = ".".join(addr.split(".")[:2]) if "." in addr else ":".join(addr.split(":")[:3])
            found.setdefault(addr, (nets.setdefault(net, len(nets) + 1), []))[1].append(t)
    return [{"address": i, "network": net, "at_us": ts} for i, (net, ts) in enumerate(found.values(), 1)]


def next_login(rows, floor_us, fp, label):
    """The Boss's next login as root after `floor_us`: ("KEY", t) by his key; before the change, and only where none
    is by his key, ("PASSWORD", t); else (None, None). Pure."""
    own = logins_by(rows, fp, floor_us)
    if own:
        return "KEY", own[0]
    pw = by_password(rows, floor_us, "root") if label == "before" else []
    return ("PASSWORD", pw[-1]) if pw else (None, None)


def sudo_reading(rc, text):
    """`sudo -l -U <account>`'s answer: (may it, its rules, any without a password) - None where unreadable. Pure."""
    if rc is None:
        return None, 0, False
    m = re.search(r"may run the following commands on [^\n]*:\n((?:[ \t]+[^\n]+\n?)+)", text)
    if m:
        rules = [ln.strip() for ln in m.group(1).split("\n") if ln.strip()]
        return True, len(rules), any("NOPASSWD" in r for r in rules)
    return (False, 0, False) if "is not allowed to run sudo" in text else (None, 0, False)


def groups_of(name, passwd_text, group_text):
    """Every group of an account, its primary one among them. Pure."""
    gid = next((f[3] for f in (ln.split(":") for ln in (passwd_text or "").split("\n")) if len(f) > 3 and
                f[0] == name), None)
    rows = [ln.split(":") for ln in (group_text or "").split("\n") if ln.count(":") == 3]
    return sorted(f[0] for f in rows if f[2] == gid or name in f[3].split(","))


def ssh_reading(dropin, eff_root, eff_others, methods, guard, sshd_t, accepted, logins):
    """G-SSH's six checks: K1 to K5 TZ-70's, and K6 this TZ's own - his key accepted by sshd now and his login by it
    seen. Pure."""
    _good, checks = t70.ssh_reading(dropin, eff_root, eff_others, methods, guard, sshd_t, None, [], [])
    checks = {k: v for k, v in checks.items() if not k.startswith("K6 ")}
    checks["K6 the Boss's key accepted by sshd for root, and his login by it seen since it was added"] = \
        bool(accepted) and logins > 0
    return all(checks.values()), checks

# ---- the reads of the host -----------------------------------------------------------------------------------------


def offer_key(port, tries=5, sleep=None):
    """Whether this host's sshd accepts the Boss's key for root, and who answered. A connection of this host's own ssh
    offers his public line - root's authorized keys hold it; its private half is on his phone - and sshd answers
    `Server accepts key` before any signature, so no login is made: the one answer that reads the key, its file, every
    mode and owner on its path and the configuration in force at once - but PermitRootLogin, which sshd applies after
    the signature and `sshd -T` answers. The line stands in a file of the work tree for the connection and is removed
    with its directory."""
    sleep = sleep or t70.SLEEP[0]
    line = own_line(t70.read_text(ROOT[0] + t70.AUTH_KEYS), BOSS_FP[0])
    if line is None:
        return False, "no line of root's"
    d = W[0] + "/probe"
    pub = d + "/boss-key.pub"
    if os.path.lexists(pub):              # a probe cut short by a killed process left it
        os.remove(pub)
    if not os.path.isdir(d):
        os.mkdir(d, 0o700)
    try:
        with open(pub, "x", encoding="ascii") as fh:
            fh.write("%s %s\n" % line)
        os.chmod(pub, 0o600)
        targets = [("loopback", "127.0.0.1")] + [("a global address of the host, #%d" % (i + 1), a)
                                                  for i, a in enumerate(t70.global_ipv4())]
        for k in range(tries):
            for name, addr in targets:
                _rc, so, se = t70.run_read(
                    ["ssh", "-F", "/dev/null", "-T", "-v", "-p", str(port), "-o", "BatchMode=yes", "-o",
                     "ConnectTimeout=10", "-o", "IdentitiesOnly=yes", "-o", "IdentityAgent=none", "-o",
                     "IdentityFile=" + pub, "-o", "PreferredAuthentications=publickey", "-o",
                     "StrictHostKeyChecking=no", "-o", "UserKnownHostsFile=/dev/null", "-o",
                     "GlobalKnownHostsFile=/dev/null", "root@" + addr, "true"], timeout=40)
                if BOSS_FP[0] in ACCEPTS_RE.findall(se):
                    return True, name
                if t70.methods_of(so + "\n" + se):
                    return False, name
            if k + 1 < tries:
                sleep(1)
        return False, "none answered"
    finally:
        if os.path.lexists(pub):
            os.remove(pub)
        os.rmdir(d)


def modes_on_path():
    """The modes and owners sshd's StrictModes reads on the way to root's authorized keys."""
    return ["%s %s" % (p, t70.file_state(ROOT[0] + p)) for p in ("/root", t70.SSH_DIR, t70.AUTH_KEYS)]


def powers(accounts):
    """What every login account but root may do as root: its groups, sudo's own answer, its keys file's last change."""
    rows = []
    passwd, group = t70.read_text(ROOT[0] + "/etc/passwd", ""), t70.read_text(ROOT[0] + "/etc/group", "")
    for a in accounts:
        if a["name"] == "root":
            continue
        rc, so, se = t70.run_read(["sudo", "-n", "-l", "-U", a["name"]])
        may, n, nopw = sudo_reading(rc, so + "\n" + se)
        try:
            changed = os.stat(ROOT[0] + a["home"] + "/.ssh/authorized_keys").st_mtime
        except OSError:
            changed = None
        groups = groups_of(a["name"], passwd, group)
        rows.append({"name": a["name"], "groups": groups, "power_groups": [g for g in groups if g in POWER_GROUPS],
                     "sudo": may, "rules": n, "nopasswd": nopw, "keys_changed": changed})
    return rows


def state_json(name):
    text = t70.read_text(os.path.join(W[0], "state", name))
    return json.loads(text) if text else None


def port_of(eff):
    return (eff.get("port") or "22").split()[0]


def facts(label):
    """TZ-70's facts and, at `before`, every acceptance its full read of the journal returned - one read for both;
    None where the journal was unreadable, and at `after`."""
    real, kept = t70.journal_accepts, []

    def keep(*a, **kw):
        kept.append(real(*a, **kw))
        return kept[-1]

    t70.journal_accepts = keep
    try:
        f = t70.ssh_facts(with_journal=label == "before")
    finally:
        t70.journal_accepts = real
    return f, kept[0][0] if kept else None


def mode_ssh(label):
    assert label in ("before", "after"), "ssh takes before or after"
    read_at = time.time()
    f, rows = facts(label)
    t70.print_facts(label, f)
    f["read_at"] = read_at
    line = own_line(t70.read_text(ROOT[0] + t70.AUTH_KEYS), BOSS_FP[0])
    accepted, who = offer_key(port_of(f["eff_root"]))
    out("SSH %s sshd accepts the Boss's key %s for root: %s (asked of %s)" % (label, BOSS_FP[0],
                                                                            "yes" if accepted else "NO", who))
    if not accepted:
        out("SSH %s on the way to his key: %s" % (label, "; ".join(modes_on_path())))
    if label == "before":
        own = [k for k in f["accepts_by_key"] if k["user"] == "root" and k["fp"] == BOSS_FP[0]]
        logins = own[0]["count"] if own else 0
        f["root_by_address"] = by_address(rows or [])
        for r in f["root_by_address"]:
            at = [utc(t / 1e6) for t in r["at_us"]]
            out("SSH before root by a password from address %d, network %d: %d logins, %s" % (
                r["address"], r["network"], len(at), ", ".join(at) if len(at) <= SHOWN_LOGINS else
                "the first %s, the last %s" % (at[0], at[-1])))
        pw = by_password(rows or [], KEY_ADDED * 10 ** 6)
        out("SSH before logins by a password since %s: %s%s" % (
            utc(KEY_ADDED), len(pw) if rows is not None else "unreadable", ", from %d addresses, the last %s" % (
                len({r[3] for r in rows if r[0] in pw}), utc(pw[-1] / 1e6)) if pw else ""))
        f["powers"] = powers(f["accounts"])
        for p in f["powers"]:
            out("SSH before account %s as root: groups %s, of them a way to root %s; sudo %s; its authorized keys "
                "changed %s" % (p["name"], ",".join(p["groups"]) or "none", ",".join(p["power_groups"]) or "none",
                                "unreadable" if p["sudo"] is None else ("no" if not p["sudo"] else "%d rules, %s" % (
                                    p["rules"], "without a password" if p["nopasswd"] else "by its password")),
                                utc(p["keys_changed"]) if p["keys_changed"] else "never"))
        f["boss"] = {"fp": BOSS_FP[0], "accepted": accepted, "logins": logins}
        t70.write_json(os.path.join(W[0], "state", "ssh-before.json"), f)
        verdict, why = t70.pre_verdict(f)
        for w in why:
            out("G-PRE reason: %s" % w)
        out("G-PRE %s" % verdict)
        kv = key_verdict(line, accepted, logins)
        out("G-KEY %s: logins of root by the Boss's key since %s: %d%s" % (
            kv, utc(KEY_ADDED), logins, ", the last %s" % utc(own[0]["last"] / 1e6) if own else ""))
        return 0 if verdict != "HOLD" and kv in ("PROVEN", "UNPROVEN") else 4
    before = state_json("ssh-before.json")
    rows, err = t70.journal_accepts(since=KEY_ADDED, timeout=600)
    logins = logins_by(rows or [], BOSS_FP[0])
    out("SSH after logins of root by the Boss's key since %s: %s%s" % (utc(KEY_ADDED), len(logins) if rows is not None
                                                                     else "unreadable " + err,
                                                                     ", the last %s" % utc(logins[-1] / 1e6) if logins
                                                                     else ""))
    h = state_json("harden.json") or {}
    if h.get("reload_at"):
        floor = int(h["reload_at"] * 1e6)
        out("SSH after since the change at %s: logins of root by the Boss's key %d, logins of any account by a "
            "password %d" % (utc(h["reload_at"]), len([t for t in logins if t > floor]),
                             len(by_password(rows or [], floor))))
    f["boss"] = {"fp": BOSS_FP[0], "accepted": accepted, "logins": len(logins)}
    t70.write_json(os.path.join(W[0], "state", "ssh-after.json"), f)
    if before and t70.pre_verdict(before)[0] == "KEYONLY":
        good = f["sshd_t"] == 0 and t70.keyonly(f["eff_root"], f["eff_others"], f["methods"])
        out("G-SSH KEYONLY %s: root and every login account refused a password, as before this run" % (
            "PASS" if good else "FAIL"))
        return 0 if good else 4
    try:
        st = os.lstat(ROOT[0] + t70.DROPIN)
        dropin = (t70.sha_of(ROOT[0] + t70.DROPIN), st.st_mode & 0o7777, st.st_uid)
    except OSError:
        dropin = None
    good, checks = ssh_reading(dropin, f["eff_root"], f["eff_others"] or {"(none but root)": f["eff_root"]},
                               f["methods"], f["guard"], f["sshd_t"], accepted, len(logins))
    for k, v in checks.items():
        out("G-SSH %s: %s" % (k, "PASS" if v else "FAIL"))
    out("G-SSH %s: %d of %d" % ("PASS" if good else "FAIL", sum(checks.values()), len(checks)))
    return 0 if good else 4

# ---- the Boss's login, read in the journal -------------------------------------------------------------------------


def mode_await(label, now=None, sleep=None):
    """The Boss's next login as root, read in the journal every 5 s: made since `ssh before` began to read - after the
    change, since the reload - or after the login the last run of this mode ended on. Its last line is
    `AWAIT <KEY|PASSWORD|NONE> exit=<n>`."""
    assert label in AWAIT_S, "await takes before or after"
    now, sleep = now or time.time, sleep or time.sleep
    path = os.path.join(W[0], "state", "await-%s.json" % label)
    last = state_json("await-%s.json" % label)
    source, field = ("ssh-before.json", "read_at") if label == "before" else ("harden.json", "reload_at")
    first = (state_json(source) or {}).get(field)
    assert last or first, "await %s: no %s in state/%s" % (label, field, source)
    floor = last["next_from_us"] if last else int(first * 1e6)
    deadline = now() + AWAIT_S[label]
    out("AWAIT %s: root's logins after %s, for at most %d s" % (label, utc(floor / 1e6), AWAIT_S[label]))
    unread = 0
    while True:
        rows, _err = t70.journal_accepts(since=floor / 1e6, timeout=60)
        unread += rows is None
        kind, t = next_login(rows or [], floor, BOSS_FP[0], label)
        if kind or now() >= deadline:
            break
        sleep(POLL_S)
    kind = kind or "NONE"
    t70.write_json(path, {"kind": kind, "at_us": t, "next_from_us": t if t else floor, "unread": unread})
    if t:
        out("AWAIT %s: a login of root by %s at %s" % (label, "the Boss's key" if kind == "KEY" else "a password",
                                                      utc(t / 1e6)))
    if unread:
        out("AWAIT %s: the journal unreadable at %d reads" % (label, unread))
    out("AWAIT %s exit=%d" % (kind, AWAIT_EXIT[kind]))
    return AWAIT_EXIT[kind]

# ---- B-HARDEN: root by key alone -----------------------------------------------------------------------------------


def answers(others):
    """What sshd answers now, each read made anew: root's four values and every other login account's two from an
    address outside, publickey alone offered, and the Boss's key accepted."""
    eff = t70.sshd_effective("root")
    c = {"root %s %s" % kv: eff.get(kv[0]) == kv[1] for kv in t70.SSHD_IN_FORCE}
    for name in others:
        e = t70.sshd_effective(name)
        c["%s refused a password" % name] = (e.get("passwordauthentication") == "no"
                                             and e.get("kbdinteractiveauthentication") == "no")
    methods, _who = t70.probe_methods(port_of(eff), tries=1)
    c["publickey alone offered"] = methods == t70.METHODS_ONLY
    c["the Boss's key accepted"] = offer_key(port_of(eff), tries=1)[0]
    return c


def refusals():
    """Every reason B-HARDEN may not start: TZ-70's preconditions - G-PRE OPEN in `ssh before`'s record, sshd -t, the
    drop-in and its temporary file absent, the guard inactive, the Include first, no Match - and the Boss's key not
    proved: not accepted now, or no login of root by it in the journal since it was added."""
    why = t70.preconditions()
    accepted, who = offer_key(port_of(t70.sshd_effective("root")))
    if not accepted:
        why.append("sshd does not accept the Boss's key for root (asked of %s)" % who)
    rows, err = t70.journal_accepts(since=KEY_ADDED, timeout=600)
    if not logins_by(rows or [], BOSS_FP[0]):
        why.append("no login of root by the Boss's key since %s %s" % (utc(KEY_ADDED), err))
    return why


def _interrupt(signum, _frame):
    raise KeyboardInterrupt("signal %d" % signum)


def undo(why):
    """TZ-70's undo - the drop-in removed, sshd reloaded, the guard stopped - which no signal interrupts."""
    for s in SIGNALS:
        signal.signal(s, signal.SIG_IGN)
    t70.undo(why)


def mode_harden(now=None, sleep=None):
    """B-HARDEN. Its last line is `B-HARDEN <VERDICT> exit=<n>`: HARDENED - the drop-in in force, the guard stopped;
    REFUSED - not started, nothing changed; FAILED or ABORTED - every change undone."""
    now, sleep = now or time.time, sleep or time.sleep
    root = ROOT[0]
    doc = {"started": now()}

    def final(verdict):
        doc["verdict"], doc["ended"] = verdict, now()
        t70.write_json(os.path.join(W[0], "state", "harden.json"), doc)
        out("B-HARDEN %s exit=%d" % (verdict, HARDEN_EXIT[verdict]))
        return HARDEN_EXIT[verdict]

    why = refusals()
    if why:
        for w in why:
            out("refused: %s" % w)
        return final("REFUSED")
    others = [a["name"] for a in t70.accounts_of(t70.read_text(root + "/etc/passwd", ""), "") if a["name"] != "root"]
    dropin, tmp, armed = root + t70.DROPIN, root + t70.DROPIN + t70.TMP_SUFFIX, False
    handlers = {s: signal.signal(s, _interrupt) for s in SIGNALS}
    try:
        with open(tmp, "x", encoding="utf-8") as fh:
            fh.write(t70.SSHD_TEXT)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        assert t70.sha_of(tmp) == t70.SSHD_SHA256, "the drop-in's text is not its SHA-256"
        revert = "rm -f %s %s; systemctl is-active --quiet ssh.service && systemctl reload ssh.service; true" % (dropin,
                                                                                                                tmp)
        armed = True                      # from here on an interruption undoes, whether the guard was armed or not
        rc, _so, se = t70.run_read(["systemd-run", "--quiet", "--collect", "--unit=" + GUARD, "--on-active=%d" %
                                    t70.GUARD_S, "--timer-property=AccuracySec=1s", "/bin/sh", "-c", revert])
        if rc != 0 or t70.guard_state() != "active":
            undo("the guard not armed: systemd-run exit %s %s" % (rc, t70.mask(se.strip()[:200])))
            return final("FAILED")
        doc["guard_at"] = now()
        out("guard armed: in %d s the drop-in is removed and sshd reloaded, unless this run stops it" % t70.GUARD_S)
        os.rename(tmp, dropin)
        rc, err = t70.sshd_t()
        out("the drop-in installed, %s; sshd -t exit %s %s" % (t70.file_state(dropin), rc, err))
        if rc != 0:
            undo("sshd -t")
            return final("FAILED")
        doc["reload_at"] = now()
        if t70.reload_sshd() != 0:
            undo("the reload")
            return final("FAILED")
        for k in range(IN_FORCE_TRIES):
            c = answers(others)
            if all(c.values()):
                break
            if k + 1 < IN_FORCE_TRIES:
                sleep(1)
        for name, good in c.items():
            out("sshd answers at read %d: %s: %s" % (k + 1, name, "yes" if good else "NO"))
        if not all(c.values()):
            undo("sshd's answers: %s" % "; ".join(n for n, good in c.items() if not good))
            return final("FAILED")
        rc, _so, se = t70.run_read(["systemctl", "stop", GUARD + ".timer"])
        g = t70.guard_state()
        for _k in range(5):
            if g == "inactive":
                break
            sleep(1)
            g = t70.guard_state()
        out("the guard stopped exit %s %s, now %s; the drop-in %s" % (rc, t70.mask(se.strip()[:120]), g,
                                                                     t70.file_state(dropin)))
        if g != "inactive" or t70.sha_of(dropin) != t70.SSHD_SHA256:
            undo("the guard or the drop-in after the answers")
            return final("FAILED")
        for s in SIGNALS:
            signal.signal(s, signal.SIG_IGN)      # kept: no signal from here on is an interruption
        armed = False
        return final("HARDENED")
    except (KeyboardInterrupt, Exception) as exc:
        out("interrupted: %s %s" % (type(exc).__name__, t70.mask(str(exc)[:200])))
        if armed or os.path.lexists(tmp):
            undo("an interruption")
        if isinstance(exc, (GuardError, t70.GuardError)):
            raise
        return final("ABORTED")
    finally:
        for s, old in handlers.items():
            signal.signal(s, old)

# ---- the self-test -------------------------------------------------------------------------------------------------

ST_BOSS = t70.ST_ED                       # the self-test's own key of the Boss's: TZ-70's, its fingerprint ssh-keygen's
ST_CLIENT = """debug1: Authentications that can continue: publickey,password
debug1: Next authentication method: publickey
debug1: Will attempt key: /x/probe/boss-key.pub ED25519 %s explicit
debug1: Offering public key: /x/probe/boss-key.pub ED25519 %s explicit
debug1: Server accepts key: /x/probe/boss-key.pub ED25519 %s explicit
Load key "/x/probe/boss-key.pub": error in libcrypto
root@127.0.0.1: Permission denied (publickey,password).
"""                                       # OpenSSH 9.6p1's own words, read by the Architect from that version's sshd

WRAP = r'''#!/usr/bin/env python3
# ssh, sshd and sudo in TZ-70a's self-test: what TZ-70's stand-ins do not answer, answered here; the rest is theirs.
import base64, hashlib, json, os, signal, sys, time
R = os.environ["TZ70_ST_ROOT"]
S, name, a = os.path.join(R, "standin.json"), os.path.basename(sys.argv[0]), sys.argv[1:]
with open(S) as fh:
    st = json.load(fh)
dropin = os.path.exists(R + "/etc/ssh/sshd_config.d/00-btc-5m-twap.conf")
def theirs():
    os.execv(os.path.join(R, "bin", "t70", name), [os.path.join(R, "bin", "t70", name)] + a)
def say(text, code):
    sys.stderr.write(text)
    sys.exit(code)
if name == "sudo":
    u = a[-1]
    if u in st.get("sudo", {}):
        print("Matching Defaults entries for %s on vultr:\n    env_reset\n\nUser %s may run the following commands "
              "on vultr:\n    %s" % (u, u, st["sudo"][u]))
    else:
        print("User %s is not allowed to run sudo on vultr." % u)
    sys.exit(0)
if name == "sshd":
    if a[:1] == ["-t"] and dropin and st.get("t_fail_dropin"):
        say("line 1: Bad configuration option\n", 255)
    if a[:1] == ["-T"] and st.get("takes_password") and ("user=" + st["takes_password"] + ",") in a[2]:
        print("passwordauthentication yes\nkbdinteractiveauthentication no")
        sys.exit(0)
    theirs()
if st.get("signal") and dropin:
    os.kill(os.getppid(), getattr(signal, st["signal"]))
    time.sleep(5)
if st.get("stale", 0) > 0 and st.get("reloads", 0) > 0:
    st["stale"] -= 1
    with open(S + ".new", "w") as fh:
        json.dump(st, fh)
    os.replace(S + ".new", S)
    say("debug1: Authentications that can continue: publickey,password\n", 255)
pub = [x.split("=", 1)[1] for x in a if x.startswith("IdentityFile=")]
if not pub and dropin and st.get("still_offers"):
    say("debug1: Authentications that can continue: publickey,password\n", 255)
if not pub:
    theirs()
if not st.get("listen", True) or a[-2].split("@")[-1] in st.get("refuse", []):
    say("ssh: connect to host port 22: Connection refused\n", 255)
with open(pub[0]) as fh:
    b64 = fh.read().split()[1]
fp = "SHA256:" + base64.b64encode(hashlib.sha256(base64.b64decode(b64)).digest()).decode().rstrip("=")
with open(R + "/root/.ssh/authorized_keys") as fh:
    held = any(b64 in ln.split() for ln in fh)
refused = st.get("key_refused") or (st.get("key_refused_after") and dropin)
sys.stderr.write("debug1: Authentications that can continue: publickey\ndebug1: Offering public key: %s ED25519 %s "
                 "explicit\n" % (pub[0], fp))
if held and not refused:
    sys.stderr.write("debug1: Server accepts key: %s ED25519 %s explicit\n" % (pub[0], fp))
say("root@127.0.0.1: Permission denied (publickey).\n", 255)
'''


def st_host(base, name, case="vultr", keys=None, login=False, **state):
    """A capture host of the self-test's own: TZ-70's tree of `case`, the Boss's key among root's as TZ-70 left it, an
    account of another project with a key and sudo, this file's stand-ins before TZ-70's, `state` set in theirs."""
    tmp = os.path.join(base, name)
    os.makedirs(tmp)
    t70.st_tree(tmp, case)
    with open(tmp + "/etc/passwd", "a") as fh:
        fh.write("ai_developer:x:1001:1001::/home/ai_developer:/bin/bash\n")
    with open(tmp + "/etc/shadow", "a") as fh:
        fh.write("ai_developer:$y$j9T$abcdefghijklmnop$qrstuvwxyz0123456789ABCDEFGHIJKLM:20000:0:99999:7:::\n")
    with open(tmp + "/etc/group", "w") as fh:
        fh.write("root:x:0:\nsudo:x:27:ai_developer\nlinuxuser:x:1000:\nai_developer:x:1001:\n")
    os.makedirs(tmp + "/home/ai_developer/.ssh")
    with open(tmp + "/home/ai_developer/.ssh/authorized_keys", "w") as fh:
        fh.write("%s %s theirs\n" % t70.ST_EC[:2])
    os.utime(tmp + "/home/ai_developer/.ssh/authorized_keys", (1796000000, 1796000000))
    with open(tmp + t70.AUTH_KEYS, "w") as fh:
        fh.write("%s %s boss-termius-tz70\n" % ST_BOSS[:2] if keys is None else keys)
    os.makedirs(tmp + "/bin/t70")
    for n in ("ssh", "sshd"):
        os.rename(tmp + "/bin/" + n, tmp + "/bin/t70/" + n)
    with open(tmp + "/bin/wrap.py", "w") as fh:
        fh.write(WRAP)
    os.chmod(tmp + "/bin/wrap.py", 0o755)
    for n in ("ssh", "sshd", "sudo"):
        os.symlink(tmp + "/bin/wrap.py", tmp + "/bin/" + n)
    t70.st_set(tmp, sudo={"ai_developer": "(ALL : ALL) NOPASSWD: ALL"}, **state)
    if login:
        t70.st_login(tmp, KEY_ADDED + 3600, "publickey", ST_BOSS[2])
    ROOT[0], W[0] = tmp, tmp + "/work"
    os.environ["TZ70_ST_ROOT"] = tmp
    os.environ["PATH"] = tmp + "/bin" + os.pathsep + ST_PATH[0]
    return tmp


ST_PATH = [""]


def in_mode(mode, fn, *a, **kw):
    """fn under `mode`'s own audit policies, this file's and TZ-70's, its printed lines kept in t70.LAST_OUT."""
    prev, MODE[0] = MODE[0], mode
    try:
        return t70.in_mode(T70_MODE[mode], fn, *a, **kw)
    finally:
        MODE[0] = prev


def mode_selftest():
    n = [0, 0]

    def ok(cond, what):
        n[0] += 1
        if not cond:
            sys.stderr.write(t70.LAST_OUT[0][-4000:])
        assert cond, "SELFTEST FAIL: " + what
        n[1] += 1

    said = lambda: t70.LAST_OUT[0]
    # ---- TZ-70's own checks, under TZ-70's identity and this TZ's work tree; then this TZ's identity again
    heard, t70_out = [], t70.out
    point(T70_IDENTITY)
    t70.out = lambda msg: (heard.append(msg), t70_out(msg))
    try:
        rc = t70.mode_selftest()
    finally:
        t70.out = t70_out
        point(T70_SET)
    ok(rc == 0 and heard[-1:] == ["SELFTEST PASS: 144 checks, 144 passed; refused by the hook: 0"],
       "TZ-70's 144 checks on this host, under its own identity")
    ok(all(getattr(t70, k) == v for k, v in T70_SET.items()) and t70.WORK == W[0] == WORK and
       t70.EXECS["ssh"] == ("sshd", "ssh", "systemctl", "journalctl", "ip", "sudo") and "sudo" not in
       t70.EXECS["boss"], "this TZ's identity, work tree, guard and log in TZ-70's code")
    # ---- the literals
    ok(KEY_ADDED == calendar.timegm((2026, 12, 16, 17, 28, 49)) and sum(MAP_ROWS.values()) == 99 and
       re.fullmatch(r"SHA256:[A-Za-z0-9+/]{43}", BOSS_FP[0]) is not None and t70.GUARD_S == 600 and
       max(AWAIT_S.values()) + 2 * 60 + POLL_S < 7200, "the key's instant, the map's rows, the waits inside 7,200 s")
    good = {T70_REL: T70_SHA256}
    ok(all(literal_reading(good).values()) and len(literal_reading(good)) == 2 and
       not all(literal_reading({T70_REL: "0" * 64}).values()), "the literals")
    ok(t70.number_reading([OWN_TZ, "CryptoTZ/TZ-70-capture-host-ssh.md", "CryptoReports/TZ-70-capture-host-ssh-"
                           "report.md"], OWN_TZ)[0] and not t70.number_reading([OWN_TZ, "CryptoReports/TZ-70a-capture-"
                                                                               "host-ssh-report.md"], OWN_TZ)[0],
       "NUMBER: TZ-70's file and report are not this TZ's")
    ok(t70.refs_reading("a\trefs/heads/tz-70a-capture-host-ssh\n")[1] and
       not t70.refs_reading("a\trefs/heads/tz-70-capture-host-ssh\n")[1], "refs: this TZ's branch alone")
    # ---- the key, the logins, the readings
    boss, other = "%s %s" % ST_BOSS[:2], "%s %s" % t70.ST_EC[:2]
    ok(own_line(other + " a\n" + boss + " b c\n", ST_BOSS[2]) == ST_BOSS[:2] and own_line(other + "\n", ST_BOSS[2])
       is None and own_line('from="10.0.0.1" ' + boss + "\n", ST_BOSS[2]) is None and own_line(None, ST_BOSS[2])
       is None and own_line("# " + boss + "\n", ST_BOSS[2]) is None, "the key's line: no options, no comment line")
    ok(ACCEPTS_RE.findall(ST_CLIENT % ((ST_BOSS[2],) * 3)) == [ST_BOSS[2]] and
       ACCEPTS_RE.findall((ST_CLIENT % ((ST_BOSS[2],) * 3)).replace("Server accepts", "Server refuses")) == [],
       "`Server accepts key` in the client's own words; the offer alone is not it")
    ok([key_verdict(*a) for a in ((None, True, 3), (ST_BOSS[:2], False, 3), (ST_BOSS[:2], True, 0),
                                  (ST_BOSS[:2], True, 1))] == ["MISSING", "NOT-ACCEPTED", "UNPROVEN", "PROVEN"],
       "G-KEY's four verdicts")
    rows = [(5, "password", "root", "a", None), (9, "publickey", "root", "a", ST_BOSS[2]),
            (7, "publickey", "root", "a", t70.ST_EC[2]), (8, "publickey", "linuxuser", "a", ST_BOSS[2]),
            (6, "keyboard-interactive/pam", "ai_developer", "a", None), (3, "password", "root", "a", None)]
    ok(logins_by(rows, ST_BOSS[2]) == [9] and logins_by(rows, ST_BOSS[2], 9) == [] and by_password(rows) == [3, 5, 6]
       and by_password(rows, 4, "root") == [5], "root's logins by his key; the logins by a password")
    far = [(4, "password", "root", "203.0.113.9", None), (2, "password", "root", "198.51.100.1", None),
           (6, "keyboard-interactive/pam", "root", "198.51.7.7", None), (8, "password", "root", "203.0.113.9", None),
           (1, "publickey", "root", "192.0.2.1", ST_BOSS[2]), (3, "password", "linuxuser", "192.0.2.2", None)]
    ok(by_address(far) == [{"address": 1, "network": 1, "at_us": [2]}, {"address": 2, "network": 2, "at_us": [4, 8]},
                           {"address": 3, "network": 1, "at_us": [6]}] and by_address([]) == [],
       "root's logins by a password by address: numbered, their networks too, no other account's and none by a key")
    ok(next_login(rows, 0, ST_BOSS[2], "before") == ("KEY", 9) and next_login(rows[:1] + rows[2:], 0, ST_BOSS[2],
                                                                              "before") == ("PASSWORD", 5)
       and next_login(rows[:1] + rows[2:], 0, ST_BOSS[2], "after") == (None, None) and
       next_login(rows, 9, ST_BOSS[2], "before") == (None, None), "his next login: his key first, then a password")
    may = "User u may run the following commands on h:\n    (ALL : ALL) ALL\n    (root) NOPASSWD: /bin/x\n"
    ok(sudo_reading(0, may) == (True, 2, True) and sudo_reading(0, may.replace("NOPASSWD: ", "")) == (True, 2, False)
       and sudo_reading(1, "User u is not allowed to run sudo on h.\n") == (False, 0, False)
       and sudo_reading(None, "") == (None, 0, False) and sudo_reading(1, "sudo: error") == (None, 0, False),
       "sudo's answer")
    ok(groups_of("u", "u:x:7:7::/:/bin/sh\n", "root:x:0:\nsudo:x:27:v,u\nu:x:7:\nuu:x:8:uu\n") == ["sudo", "u"],
       "an account's groups")
    e = dict(t70.SSHD_IN_FORCE)
    full = ((t70.SSHD_SHA256, 0o644, 0), e, {"u": e}, ["publickey"], "inactive", 0, True, 1)
    ok(ssh_reading(*full)[0] and len(ssh_reading(*full)[1]) == 6, "G-SSH 6 of 6")
    for i, bad in ((0, None), (1, dict(e, permitrootlogin="yes")), (2, {"u": {"passwordauthentication": "yes"}}),
                   (3, ["publickey,password"]), (4, "active"), (5, 255), (6, False), (7, 0)):
        ok(not ssh_reading(*(full[:i] + (bad,) + full[i + 1:]))[0], "G-SSH FAIL on its condition %d" % i)
    # ---- this file's policy, pure, and TZ-70's beside it
    for mode, event, args, allowed in (
            ("harden", "os.rename", ("/root/.ssh/authorized_keys.tz70", "/root/.ssh/authorized_keys"), False),
            ("harden", "open", ("/root/.ssh/authorized_keys.tz70", "x", 0), False),
            ("harden", "open", ("/root/.ssh/authorized_keys", "r", 0), True),
            ("harden", "os.mkdir", ("/root/.ssh",), False), ("harden", "os.chmod", ("/root/.ssh",), False),
            ("harden", "os.rename", (t70.DROPIN + t70.TMP_SUFFIX, t70.DROPIN), True),
            ("harden", "subprocess.Popen", ("systemd-run", ["systemd-run"]), True),
            ("harden", "subprocess.Popen", ("sudo", ["sudo"]), False),
            ("ssh", "subprocess.Popen", ("sudo", ["sudo"]), True),
            ("ssh", "subprocess.Popen", ("systemd-run", ["systemd-run"]), False),
            ("await", "subprocess.Popen", ("journalctl", ["journalctl"]), True),
            ("await", "subprocess.Popen", ("ssh", ["ssh"]), False),
            ("fingerprint", "subprocess.Popen", ("git", ["git"]), False)):
        ok((policy(mode, event, args) is None) == allowed, "the hook: %s %s %s" % (mode, event, args[0]))
    ok(t70.policy("boss", "open", (t70.DROPIN, "w", 0)) is not None and
       t70.policy("ssh", "open", (t70.DROPIN + t70.TMP_SUFFIX, "x", 0)) is not None and
       t70.policy("ssh", "socket.__new__", (None, 2, 1)) is not None, "TZ-70's policy governs beside it")
    # ---- the modes, each on a tree of its own, under its own policies, the host's processes stood in
    base = WORK + "/selftest-tmp" if t70.is_capture_host() else "/tmp/tz70a-selftest"
    assert not os.path.lexists(base), "BLOCKED: %s stands" % base
    saved = (ROOT[0], W[0], os.environ.get("PATH", ""), os.environ.get("TZ70_ST_ROOT"), t70.SLEEP[0], BOSS_FP[0])
    t70.SELF_TMP[0], t70.SLEEP[0], ST_PATH[0], BOSS_FP[0] = base, lambda s: None, saved[2], ST_BOSS[2]
    os.mkdir(base)
    before = lambda: in_mode("ssh", mode_ssh, "before")
    harden = lambda now=None: in_mode("harden", mode_harden, now=now, sleep=lambda s: None)
    gone = lambda tmp: not os.path.lexists(tmp + t70.DROPIN) and not os.path.lexists(tmp + t70.DROPIN + t70.TMP_SUFFIX)
    guard = lambda tmp: t70.st_state(tmp)["units"].get(GUARD + ".timer", {}).get("ActiveState", "absent")
    caught = [signal.getsignal(s) for s in SIGNALS]
    try:
        with open(base + "/t70.py", "wb") as fh, open(os.path.join(HERE, os.path.basename(T70_REL)), "rb") as src:
            fh.write(src.read() + b"# one more line\n")
        try:
            load_t70(base + "/t70.py")
            refused = False
        except AssertionError as exc:
            refused = str(exc).startswith("BLOCKED: ")
        ok(refused, "TZ-70's file at another SHA-256: BLOCKED before it runs")
        tmp = st_host(base, "whole")
        keys, journal = t70.read_text(tmp + t70.AUTH_KEYS), t70.journal_accepts
        ok(before() == 0 and "G-PRE OPEN" in said() and "G-KEY UNPROVEN: logins of root by the Boss's key since "
           "2026-12-16T17:28:49Z: 0" in said() and "for root: yes (asked of loopback)" in said(),
           "ssh before: OPEN, the key accepted and not proved")
        ok("account ai_developer as root: groups ai_developer,sudo, of them a way to root sudo; sudo 1 rules, without "
           "a password; its authorized keys changed 2026-11-30T" in said() and "account linuxuser as root: groups "
           "linuxuser, of them a way to root none; sudo no; its authorized keys changed never" in said(),
           "ssh before: what each other account may do as root")
        ok("root by a password from address 1, network 1: 1 logins, 2026-09-21T14:13:20Z\n" in said() and "root by a "
           "password from address 2, network 1: 1 logins, 2026-12-11T14:40:00Z\n" in said() and
           len([c for c in t70.st_state(tmp)["calls"] if c[:2] == ["journalctl", "-o"]]) == 1 and
           t70.journal_accepts is journal and t70.IPV4.search(t70.read_text(W[0] + "/state/ssh-before.json")) is None,
           "ssh before: root's logins by a password by address, from the one read of the journal; no address kept")
        ok(not os.path.lexists(W[0] + "/probe") and t70.IPV4.search(said()) is None and ST_BOSS[1] not in said() and
           ST_BOSS[1] not in t70.read_text(W[0] + "/state/ssh-before.json") and
           "logins by a password since 2026-12-16T17:28:49Z: 0\n" in said(),
           "ssh before: the probe's file removed; no address and no key's text printed or kept; no password since")
        ok(harden() == HARDEN_EXIT["REFUSED"] and "refused: no login of root by the Boss's key" in said() and gone(tmp)
           and t70.st_state(tmp).get("reloads", 0) == 0, "B-HARDEN refused before his login: nothing changed")
        doc = state_json("ssh-before.json")
        doc["read_at"] = t1 = KEY_ADDED + 7200.0
        t70.write_json(W[0] + "/state/ssh-before.json", doc)
        clock = t70.Clock(t1 + 10, [(t1 + 50, lambda t: t70.st_login(tmp, t, "password"))])
        wait = lambda label, pace=1: in_mode("await", mode_await, label, now=clock.now,
                                             sleep=lambda s: clock.sleep(pace * s))
        ok(wait("before") == 3 and "AWAIT PASSWORD exit=3" in said() and clock.t < t1 + 60,
           "await: a login by a password ends it")
        clock = t70.Clock(t1 + 100, [(t1 + 300, lambda t: (t70.st_login(tmp, t, "password"),
                                                           t70.st_login(tmp, t, "publickey", ST_BOSS[2])))])
        ok(wait("before") == 0 and "AWAIT KEY exit=0" in said() and "by the Boss's key at" in said(),
           "await again, from the last read on: his login by his key, though a password's stands beside it")
        ok(harden(lambda: t1 + 400) == 0 and "B-HARDEN HARDENED exit=0" in said() and
           t70.sha_of(tmp + t70.DROPIN) == t70.SSHD_SHA256
           and t70.file_state(tmp + t70.DROPIN).startswith("file mode 0644") and guard(tmp) == "inactive" and
           t70.st_state(tmp)["reloads"] == 1, "B-HARDEN: HARDENED, the drop-in in place, the guard stopped")
        ok(t70.read_text(tmp + t70.AUTH_KEYS) == keys and t70.st_state(tmp)["guard_cmd"].startswith(
            "rm -f %s %s;" % (tmp + t70.DROPIN, tmp + t70.DROPIN + t70.TMP_SUFFIX)) and t70.IPV4.search(said()) is None,
           "root's authorized keys unchanged; the guard removes the drop-in; no address printed")
        ok(in_mode("ssh", mode_ssh, "after") == 0 and "G-SSH PASS: 6 of 6" in said() and "logins of any account by a "
           "password 0" in said(), "ssh after: G-SSH 6 of 6")
        clock = t70.Clock(t1 + 405, [(t1 + 460, lambda t: t70.st_login(tmp, t, "publickey", ST_BOSS[2]))])
        ok(wait("after") == 0 and "AWAIT KEY exit=0" in said(), "await after: his next login by his key")
        ok(wait("after", 12) == 4 and "AWAIT NONE exit=4" in said() and clock.t >= t1 + 460 + 900,
           "await after: none more in its bound")
        ok(harden() == HARDEN_EXIT["REFUSED"] and t70.sha_of(tmp + t70.DROPIN) == t70.SSHD_SHA256,
           "B-HARDEN refused once the drop-in stands, and it stands")
        tmp = st_host(base, "silent")
        for t in (60, 90):
            t70.st_login(tmp, KEY_ADDED + t, "password")
        os.makedirs(W[0] + "/probe")
        with open(W[0] + "/probe/boss-key.pub", "w") as fh:
            fh.write("cut short\n")
        ok(wait("after") == "BLOCKED" and before() == 0 and "for root: yes" in said() and "logins by a password since "
           "2026-12-16T17:28:49Z: 2, from 1 addresses, the last 2026-12-16T17:30:19Z" in said(),
           "ssh before after a probe cut short; the passwords since the key counted; await before the change BLOCKED")
        clock = t70.Clock(time.time(), [])
        t0 = clock.t
        ok(wait("before", 12) == 4 and 6600 <= clock.t - t0 < 6700, "await: none in its bound, 6,600 s")
        # HARDENED where sshd's first answers after the reload are the old ones, and where the guard lags its stop
        for name, st in (("stale", {"stale": 4}), ("lag", {"stop_lag": 3})):
            tmp = st_host(base, name, login=True, **st)
            ok(before() == 0 and "G-KEY PROVEN" in said() and harden() == 0 and not gone(tmp) and
               guard(tmp) == "inactive", "B-HARDEN on %s: HARDENED" % name)
        # every failure undone: the drop-in gone, sshd reloaded again, the guard stopped
        for name, st, why in (("t-fails", {"t_fail_dropin": True}, "sshd -t"), ("reload", {"reload_exit": 1}, "reload"),
                              ("stays-old", {"stale": 99}, "publickey alone offered"),
                              ("still-offered", {"still_offers": True}, "sshd's answers: publickey alone offered)"),
                              ("key-lost", {"key_refused_after": True}, "the Boss's key accepted"),
                              ("another", {"takes_password": "ai_developer"}, "ai_developer refused a password"),
                              ("guard-stays", {"stop_lag": 99}, "the guard or the drop-in")):
            tmp = st_host(base, name, login=True, **st)
            ok(before() == 0 and harden() == HARDEN_EXIT["FAILED"] and gone(tmp) and why in said() and
               guard(tmp) == "inactive" and "B-HARDEN FAILED exit=6" in said(), "B-HARDEN on %s: FAILED, undone" % name)
        tmp = st_host(base, "no-guard", login=True, run_exit=1)
        ok(before() == 0 and harden() == HARDEN_EXIT["FAILED"] and gone(tmp) and "the drop-in installed" not in said(),
           "B-HARDEN, the guard not armed: FAILED before the drop-in")
        for sig in ("SIGTERM", "SIGHUP"):
            tmp = st_host(base, sig.lower(), login=True, signal=sig)
            ok(before() == 0 and harden() == HARDEN_EXIT["ABORTED"] and gone(tmp) and guard(tmp) == "inactive" and
               "interrupted: KeyboardInterrupt signal %d" % getattr(signal, sig) in said(),
               "B-HARDEN on %s: ABORTED, undone" % sig)
        # G-PRE's HOLD, the key missing, under options, or not accepted: nothing handed on
        for name, kw, want in (("match", {"case": "match"}, "G-PRE HOLD"),
                               ("other", {"case": "other-password"}, "G-PRE HOLD"),
                               ("missing", {"keys": other + " x\n"}, "G-KEY MISSING"),
                               ("options", {"keys": 'command="x" ' + boss + "\n"}, "G-KEY MISSING"),
                               ("refused", {"key_refused": True}, "G-KEY NOT-ACCEPTED")):
            tmp = st_host(base, name, login=True, **kw)
            ok(before() == 4 and want in said(), "ssh before on %s: %s" % (name, want))
            ok(harden() == HARDEN_EXIT["REFUSED"] and gone(tmp), "B-HARDEN refused on %s" % name)
        ok(before() == 4 and "on the way to his key: /root dir mode 0" in said(), "a key refused: the modes printed")
        tmp = st_host(base, "keyonly", case="keyonly-file")
        ok(before() == 0 and "G-PRE KEYONLY" in said() and in_mode("ssh", mode_ssh, "after") == 0 and
           "G-SSH KEYONLY PASS" in said(), "a host key-only already: KEYONLY before and after")
        tmp = st_host(base, "loopback-closed", login=True, refuse=["127.0.0.1"])
        ok(before() == 0 and "asked of a global address of the host, #1" in said() and t70.IPV4.search(said()) is None,
           "loopback closed: the key offered at the host's global address, never printed")
        try:
            in_mode("harden", os.remove, tmp + t70.AUTH_KEYS)
            refused = False
        except (GuardError, t70.GuardError):
            refused = True
        ok(refused and (REFUSED or t70.REFUSED) and os.path.isfile(tmp + t70.AUTH_KEYS),
           "root's authorized keys removed in mode harden: refused by the hook")
        del REFUSED[:], t70.REFUSED[:]
        ok([signal.getsignal(s) for s in SIGNALS] == caught, "the signals' handlers as before B-HARDEN's runs")
    finally:
        ROOT[0], W[0], t70.SLEEP[0], BOSS_FP[0] = saved[0], saved[1], saved[4], saved[5]
        os.environ["PATH"] = saved[2]
        if saved[3] is None:
            os.environ.pop("TZ70_ST_ROOT", None)
        else:
            os.environ["TZ70_ST_ROOT"] = saved[3]
    t70.remove_tree(base)
    t70.SELF_TMP[0] = None
    assert not os.path.lexists(base), "the self-test's tree stands"
    refused = len(REFUSED) + len(t70.REFUSED)
    out("SELFTEST %s: %d checks, %d passed; refused by the hooks: %d" % ("PASS" if n[0] == n[1] else "FAIL", n[0], n[1],
                                                                       refused))
    return 0 if n[0] == n[1] and not refused else 1

# ---- main ----------------------------------------------------------------------------------------------------------


MODES = {"fingerprint": (0, t70.mode_fingerprint), "number": (0, t70.mode_number), "refs": (0, t70.mode_refs),
         "scratch": (1, t70.mode_scratch), "reclaim": (-1, t70.mode_reclaim), "ssh": (1, mode_ssh),
         "await": (1, mode_await), "harden": (0, mode_harden), "selftest": (0, mode_selftest)}


def main(argv):
    assert len(argv) >= 2 and argv[1] in MODES, "modes: %s" % " ".join(sorted(MODES))
    mode, args = argv[1], argv[2:]
    nargs, fn = MODES[mode]
    assert nargs == -1 and args or len(args) == nargs, "%s takes %s argument(s)" % (mode, nargs)
    assert mode == "selftest" or t70.is_capture_host(), "BLOCKED: %s runs on the capture host" % mode
    assert mode == "selftest" or os.getcwd() == WORK, "run from %s" % WORK
    assert mode in ("selftest", "fingerprint", "number", "refs") or os.geteuid() == 0, "run as root"
    MODE[0], t70.MODE[0] = mode, T70_MODE[mode]
    out("TZ-70a %s %s %s, python %s" % (PYFILE, mode, " ".join(args), sys.version.split()[0]))
    rc = 1
    try:
        rc = fn(args) if nargs == -1 else fn(*args)
        return rc
    finally:
        out("PEAK %d bytes; refused by the hooks %d; exit %s" % (t70.peak(), len(REFUSED) + len(t70.REFUSED), rc))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except AssertionError as exc:
        out("ASSERT %s" % exc)
        sys.exit(1)
