# Girsa's config folder closed whole in Mishmeret's sessions (operator-girsa-globs, 2c1738f) - mishmeret-verifier

mishmeret-operator's message #332 (2026-12-13 22:56): check a landing before it lands. One commit on main b999d13,
`.claude/mishmeret.json` alone (`git diff --stat`: 1 file, +1 -1). `guard.sensitive_paths`' one entry naming a file
in `~/.config/girsa/` is replaced by `~/.config/girsa/*` and `~/.config/girsa/.*`. Checked once, on copies in
`<scratchpad>/b332/`: the old and new config copied out of git, and the guard of the pin this clone runs (03df5cf)
as a `git archive`. `git diff --quiet 03df5cf 2c1738f -- mishmeret/role_guard.py` returns 0, so that guard is the
code on main. The shim runs from the clone, not the pin, so it is 2c1738f's.

THE CASE (R1): it occurs. b332/probe332.py finds the files by the new entries' glob at run time and never prints
their names.
- The folder holds 1 entry, a plain file. The old entry's file does not exist.
- Under the old config, that file is open: a Read, `cat`, `head`, `grep`, `cp` and a python `open` of it are each let
  through, as mishmeret-builder and as mishmeret-operator.

ASK 1 - refused under the new config: each read above, rc 2 [sensitive], for both roles, and `cat <folder>/*`.
`grep -r` of the folder, and the Grep and Glob tools in it, are refused under both configs.

ASK 2 - nothing in this clone newly refused:
- probe332.py, through the pinned guard's main():
  - Read, `cat` and `grep -r` in the worktree, `git status`, `git log` of the main clone, and Grep in the main
    clone: let through under both configs.
  - `ls` and Glob of `~/.config`: let through under both configs.
- The shim's missing-pin path (b332/ask2.py, ROOT held at the live clone): `_reads_pass` decides the same under both
  configs, for Read, Grep and Glob in the clone, a worktree's file and the folder.
- Rule 45 for the change: the pinned guard judges every command of the 12-13 Mishmeret extract as the role that ran
  it, once under each config, with config.root() held at the live clone.
  - 16,611 judged: newly refused 0, faults 0.
  - Newly let through 1: a `test -e` of the old entry's file, which does not exist. The globs list what exists, so a
    name in the folder with nothing behind it now passes; there is nothing to read. Once a file is there, the globs
    list it.

ASK 3 - `.*` matches no `.` or `..` (b332/dots.py, on a scratch folder holding `.hidden`, `x` and `sub/y`):
- Python 3.15.2 (the hooks' `python3`), 3.9.6 (`/usr/bin/python3`) and 3.14.10 (the venv's) each glob `.*` to
  `.hidden` alone, and `*` to `sub` and `x`.
- The pinned guard, under a scratch config listing the two forms on that folder, refuses `cat` of `.hidden` and of
  `x`.

**NOTE 1** - a file inside a subfolder is not covered. `*` matches the subfolder, but the rule matches a file by its
own identity or name, so `cat <g>/sub/y` is let through (dots.py). The folder holds one plain file today. Seen if
never fixed: a secret the first project later writes in a subfolder there is open to Mishmeret's sessions. For the
operator to name (no fix suggested here, none run); nothing changes for this landing.

**Verdict: READY TO LAND.**
