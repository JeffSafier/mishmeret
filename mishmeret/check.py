#!/usr/bin/env python3
"""A check run with its own exit status kept (notes/PLAN-CHECK-WRAPPER.md; the first project's request, Mishmeret's
message #25): COMMAND runs with its output and errors to a log; the log's last N lines are printed, then `rc=<its
status>` and the log's path, and this exits with that status - the end of a long output, as `| tail` gives it, without
the pipe that hides a failure.

    python3 check.py [LOG] [-n N] -- COMMAND [ARG ...]   # LOG: a new temporary file when absent; N: 20, 0 the status alone

No shell runs COMMAND: a pipeline or a redirect is `-- bash -c '...'`. A command killed by a signal reads 128 + the
signal's number, as a shell gives it; one that cannot be started, 127 (not found) or 126 (not runnable).
`run_to_log` is the one function that runs a command to a log, for this and for land.py's gate and `commit --tests`
(mishmeret-architect's condition 2, notes/design/check-wrapper-2026-12-03.md)."""
import collections
import os
import signal
import subprocess
import sys
import tempfile
import time

import plat

USAGE = "usage: check.py [LOG] [-n N] -- COMMAND [ARG ...]"


def run_to_log(command, log=None, cwd=None, env=None, timeout=None):
    """Run `command` with its output and errors to the file `log` (a new temporary file when None): (status, path).
    `timeout` (seconds; notes/PLAN-TEST-AUDIT-CODE.md item 4, mishmeret-architect's condition 12): the command runs in
    a process group of its own, killed whole on expiry - status 124, as timeout(1) gives - and a process left in it
    after that is named in the log. Without one, the command stays in the caller's group, so a Ctrl-C reaches it.
    A STOP (V167 MEDIUM 1): a group of its own is out of reach of a stop's SIGTERM to the caller's group, so each is
    kept in LIVE while it runs, and killed whole by the exception the stop raises here, or by `stop_all()` from the
    caller's other thread - one started after that is killed as it starts."""
    out = open(log, "wb") if log else tempfile.NamedTemporaryFile(prefix="check-", suffix=".log", delete=False)
    with out:
        # 127 and 126 for a command that cannot start, only: an OSError after the start is not "not runnable" (the
        # audit's finding 8: a kill's EPERM had read as 126)
        try:
            proc = subprocess.Popen(command, cwd=cwd, env=env, stdout=out, stderr=subprocess.STDOUT,
                                    stdin=subprocess.DEVNULL, **(plat.group_kwargs() if timeout is not None else {}))
        except FileNotFoundError as e:
            out.write(f"check.py: {e}\n".encode())
            return 127, out.name
        except OSError as e:        # not runnable: a permission, a file with no shebang (mishmeret-verifier's NIT 2)
            out.write(f"check.py: {e}\n".encode())
            return 126, out.name
        if timeout is not None:
            LIVE.add(proc.pid)
            if STOPPING:            # stop_all() ran before this group was in LIVE (after: it is killed there)
                _kill_now(proc.pid)
        try:
            rc = proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            rc = 124
            out.write(f"\ncheck.py: timed out after {timeout} s: its process group killed\n".encode())
            out.write(_kill_group(proc).encode())
        except BaseException:       # a Ctrl-C or a stop: the child goes with it, its group too where it has one
            _kill_now(proc.pid) if timeout is not None else proc.kill()
            proc.wait()
            raise
        finally:
            LIVE.discard(proc.pid)
    return (128 - rc if rc < 0 else rc), out.name


# macOS refuses a signal to a group of our own with EPERM while its members are exiting, not ESRCH (the audit's
# finding 8: 63 in 200 right after SIGTERM): taken as gone - an exiting process writes nothing
GONE = (ProcessLookupError, PermissionError)


LIVE = set()            # the process groups of their own run_to_log waits on
STOPPING = []           # non-empty once stop_all() ran: a group started after it is killed as it starts


def _kill_now(pgid):
    try:
        plat.kill_group(pgid, "kill")
    except GONE:
        pass


def stop_all():
    """A stop in a caller with more than one run_to_log in flight (land.py's two gates): every live group killed now,
    and any started after it (a stop's grace is ~1.5 s: notes/PLAN-LAND-SIGNAL.md)."""
    STOPPING.append(True)
    for pgid in list(LIVE):
        _kill_now(pgid)


def _kill_group(proc, grace=5):
    """SIGTERM to `proc`'s process group, SIGKILL after `grace` seconds if it is still there; then a check that nothing
    of the group is left (DO NOT MUTATE A TREE YOU ARE EDITING: a survivor would go on writing): what to log."""
    try:
        plat.kill_group(proc.pid, "term")
        try:
            proc.wait(timeout=grace)
        except subprocess.TimeoutExpired:
            pass
        plat.kill_group(proc.pid, "kill")
    except GONE:
        pass
    proc.wait()
    for _ in range(20):         # the group's last members go a moment after its leader
        try:
            plat.kill_group(proc.pid, "probe")
        except GONE:
            return ""
        time.sleep(0.1)
    return f"check.py: a process of group {proc.pid} SURVIVED the kill: find it (ps -g {proc.pid}) before trusting the tree\n"


def tail(log, n):
    """The last `n` lines of the file `log`, as one string."""
    with open(log, encoding="utf-8", errors="replace") as fh:
        return "".join(collections.deque(fh, maxlen=n)) if n else ""


def main(argv):
    args = argv[1:]
    if "--" not in args:
        print(USAGE, file=sys.stderr)
        return 2
    at = args.index("--")
    head, command, n = args[:at], args[at + 1:], 20
    if len(head) >= 2 and head[-2] == "-n" and head[-1].isdigit():
        head, n = head[:-2], int(head[-1])
    if len(head) > 1 or any(h.startswith("-") for h in head) or not command:
        print(USAGE, file=sys.stderr)
        return 2
    try:
        rc, log = run_to_log(command, head[0] if head else None)
    except OSError as e:            # the LOG cannot be written: said, and nothing run (mishmeret-verifier's NIT 3)
        print(f"check.py: cannot write the log - {e}; nothing was run", file=sys.stderr)
        return 2
    sys.stdout.write(tail(log, n))
    print(f"rc={rc}  (all of it: {log})", flush=True)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
