#!/usr/bin/env python3
"""The one place Mishmeret's operating-system differences live (POSIX and native Windows with Git for Windows' bash).

A module that needs a lock, a process lookup, a detached child, an atomic replace, a link or the bash that runs the
session scripts asks here, so the rest of the code holds no `if os.name` of its own. On POSIX each function does what
the code it replaced did. Standard library only."""
import os
import shutil
import signal
import subprocess
import sys
import time
IS_WIN = sys.platform == "win32"
if IS_WIN:
    import msvcrt
else:
    import fcntl
LOCK_OFFSET = 1 << 40        # Windows' byte-range lock is mandatory: lock a byte far past the end, never one a reader reads
COPY_MARK = ".mishmeret-copy-of"      # a folder copied where a link could not be made says here what it is a copy of
def lock(fh, blocking=True):
    """An exclusive lock on the open file `fh`, held until it is closed. Not blocking, a lock held elsewhere raises
    BlockingIOError (as flock's LOCK_NB does)."""
    if not IS_WIN:
        fcntl.flock(fh, fcntl.LOCK_EX | (0 if blocking else fcntl.LOCK_NB))
        return
    fd = fh.fileno()
    here = os.lseek(fd, 0, os.SEEK_CUR)
    try:
        os.lseek(fd, LOCK_OFFSET, os.SEEK_SET)
        while True:
            try:
                msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
                return
            except OSError as e:
                if not blocking:
                    raise BlockingIOError(*e.args) from e
                time.sleep(0.05)
    finally:
        os.lseek(fd, here, os.SEEK_SET)
def _powershell(script, timeout=20):
    """The text PowerShell prints for `script`, or None when it cannot be run."""
    exe = shutil.which("powershell") or shutil.which("pwsh")
    if not exe:
        return None
    try:
        out = subprocess.run([exe, "-NoProfile", "-NonInteractive", "-Command", script], capture_output=True, text=True,
                             timeout=timeout, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError):
        return None
    return out.stdout if out.returncode == 0 else None
def started(pid):
    """When process `pid` started, as one string (equal for the same process, whenever asked), or None."""
    if not IS_WIN:
        try:
            out = subprocess.run(["ps", "-o", "lstart=", "-p", str(pid)], capture_output=True, text=True, timeout=10)
        except (OSError, subprocess.SubprocessError):
            return None
        return (out.stdout.strip() or None) if out.returncode == 0 else None
    text = _powershell(f"(Get-Process -Id {int(pid)} -ErrorAction Stop).StartTime.ToUniversalTime().ToString('o')")
    return (text or "").strip() or None
def win_process(pid):
    """(start, name) of process `pid` - start in seconds since the epoch, name without its extension - or None. Windows
    only: POSIX reads `ps`'s own columns where it needs them."""
    text = _powershell(f"$p = Get-Process -Id {int(pid)} -ErrorAction Stop; "
                       "[string][double](([DateTimeOffset]$p.StartTime).ToUnixTimeMilliseconds() / 1000) + ' ' + $p.ProcessName")
    words = (text or "").split()
    try:
        return float(words[0]), words[1]
    except (IndexError, ValueError):
        return None
def processes():
    """Every process as (pid, parent pid, command line). Raises OSError when the system's lister is missing."""
    if not IS_WIN:
        out = subprocess.run(["ps", "-axo", "pid=,ppid=,command="], capture_output=True, text=True).stdout
        rows = []
        for line in out.splitlines():
            parts = line.strip().split(None, 2) + [""] * (3 - len(line.strip().split(None, 2)))
            rows.append((int(parts[0]), int(parts[1]), parts[2]))
        return rows
    text = _powershell("Get-CimInstance Win32_Process | ForEach-Object { \"$($_.ProcessId)`t$($_.ParentProcessId)`t$($_.CommandLine)\" }", 60)
    if text is None:
        raise FileNotFoundError("powershell: the process list could not be read")
    rows = []
    for line in text.splitlines():
        parts = (line.rstrip("\r\n").split("\t", 2) + ["", ""])[:3]
        if parts[0].isdigit() and parts[1].isdigit():
            rows.append((int(parts[0]), int(parts[1]), parts[2]))
    return rows
def spawn_detached(argv, log=None, **kw):
    """Start `argv` in a session of its own, so it outlives this process; its output to the file `log` (appended) or
    nowhere. Returns the Popen."""
    out = subprocess.DEVNULL
    if log:
        os.makedirs(os.path.dirname(log), exist_ok=True)
        out = open(log, "ab")
    try:
        extra = {"creationflags": subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.CREATE_NO_WINDOW} \
            if IS_WIN else {"start_new_session": True}
        return subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=out, **extra, **kw)
    finally:
        if log:
            out.close()
def group_kwargs():
    """Popen's keywords that start the child in a process group of its own, whole-killable by kill_group: a session of its
    own on POSIX, a new process group on Windows."""
    return {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if IS_WIN else {"start_new_session": True}
def kill_group(pgid, how="kill"):
    """`how` - "term", "kill" or "probe" - to the process group (on Windows the process tree) a group_kwargs child leads,
    `pgid` its pid. Raises ProcessLookupError when there is none (PermissionError too, where POSIX says so), as os.killpg
    does. "probe" only asks. Windows has no gentle signal for a console process: its "term" ends the tree as "kill" does."""
    if not IS_WIN:
        return os.killpg(pgid, {"term": signal.SIGTERM, "kill": signal.SIGKILL, "probe": 0}[how])
    if how == "probe":
        rows = processes()
        found, grew = {int(pgid)}, True
        while grew:                         # a tree outlives its leader: its members still name the leader as parent
            grew = False
            for pid, ppid, _ in rows:
                if ppid in found and pid not in found:
                    found.add(pid)
                    grew = True
        if len(found) > 1:
            return
        raise ProcessLookupError(pgid)
    done = subprocess.run(["taskkill", "/T", "/F", "/PID", str(int(pgid))], capture_output=True, stdin=subprocess.DEVNULL)
    if done.returncode != 0:
        raise ProcessLookupError(pgid)
def replace(src, dst, tries=40):
    """os.replace; on Windows a target another process has open refuses it for a moment, so it is tried again."""
    for n in range(tries):
        try:
            return os.replace(src, dst)
        except PermissionError:
            if not IS_WIN or n == tries - 1:
                raise
            time.sleep(0.05)
def bash():
    """The bash that runs the session scripts: /bin/bash, or Git for Windows' (never the System32 stub that starts WSL).
    MISHMERET_BASH overrides. Raises FileNotFoundError, saying what to install."""
    if os.environ.get("MISHMERET_BASH"):
        return os.environ["MISHMERET_BASH"]
    if not IS_WIN:
        return "/bin/bash" if os.path.exists("/bin/bash") else (shutil.which("bash") or "/bin/bash")
    cands = []
    git = shutil.which("git")
    if git:
        top = os.path.dirname(os.path.dirname(os.path.realpath(git)))
        cands += [os.path.join(top, "bin", "bash.exe"), os.path.join(os.path.dirname(top), "bin", "bash.exe")]
    for var in ("ProgramFiles", "ProgramFiles(x86)", "LocalAppData"):
        if os.environ.get(var):
            cands.append(os.path.join(os.environ[var], "Git", "bin", "bash.exe"))
    found = shutil.which("bash")
    if found and "system32" not in found.lower():
        cands.append(found)
    for c in cands:
        if os.path.isfile(c):
            return c
    raise FileNotFoundError("bash not found: install Git for Windows (git-scm.com) or set MISHMERET_BASH to its bash.exe")
def run_bash(script, args, **kw):
    """Run the shell script `script` with `args` under bash(); returns the exit status."""
    return subprocess.run([bash(), script] + list(args), **kw).returncode
def is_link(path):
    """True when `path` is a link made by make_link: a symlink, a junction, or a copy marked as one."""
    if os.path.islink(path) or getattr(os.path, "isjunction", lambda p: False)(path):
        return True
    return os.path.isfile(os.path.join(path, COPY_MARK)) and not os.path.islink(path)
def link_target(path):
    """What the link `path` points at (what a copy was copied from), or None."""
    try:
        if os.path.islink(path) or getattr(os.path, "isjunction", lambda p: False)(path):
            return os.readlink(path).removeprefix("\\\\?\\")
        with open(os.path.join(path, COPY_MARK), encoding="utf-8") as fh:
            return fh.read().strip()
    except OSError:
        return None
def make_link(src, dst):
    """A link at `dst` to the folder `src`: a symlink; on Windows without the right to make one, a junction, then a
    marked copy. `dst` must be free."""
    try:
        return os.symlink(src, dst, target_is_directory=True)
    except (OSError, NotImplementedError):
        if not IS_WIN:
            raise
    try:
        made = subprocess.run(["cmd", "/c", "mklink", "/J", dst, src], capture_output=True, stdin=subprocess.DEVNULL)
        if made.returncode == 0:
            return
    except OSError:
        pass
    shutil.copytree(src, dst)
    with open(os.path.join(dst, COPY_MARK), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(src + "\n")
def remove_link(path):
    """Remove what make_link made at `path`, and only that."""
    if os.path.islink(path):
        return os.unlink(path)
    if getattr(os.path, "isjunction", lambda p: False)(path):
        return os.rmdir(path)
    if is_link(path):
        shutil.rmtree(path)
def utf8_stdio():
    """Hooks read and write JSON and say things with more than ASCII: UTF-8 on every standard stream, on Windows."""
    if IS_WIN:
        for s in (sys.stdin, sys.stdout, sys.stderr):
            if hasattr(s, "reconfigure"):
                s.reconfigure(encoding="utf-8")
