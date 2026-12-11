# Mishmeret's own repository taking the ref hook (message #279: 1ea55a8 on operator-ref-hook), checked once

mishmeret-operator's commit 1ea55a8, from main fc0a793: `.claude/hooks/ref_hook.py` (new, 100755) and `"main": "main"`
in `.claude/mishmeret.json`'s guard. The case: the reviewer's Board #42, "Mishmeret's own repository has no ref hook
(the guard's backstop for branch moves): install it now?", answered A at 15:54 (read on the Board).
notes/PLAN-REF-HOOK.md:280-281 gives the step to mishmeret-operator, after Mishmeret's own pin moves; it moved to
167da29 at 27d4eaf (V121-V122). The hook's code is the pin's own `mishmeret/ref_hook.py`. `mishmeret/` is the same at
167da29 and main for ref_hook.py, role_guard.py, config.py and land.py (`git diff --stat`: empty). No hook is
installed in the main clone today, and `core.hooksPath` is unset.

All on copies in rh/: a scratch clone of main with its own pin worktree (MISHMERET_DIR), the commit picked onto its
main as the landing's stand-in, and a scratch Board. The live Board's size did not change. The git moves ran as this
session's own role, mishmeret-verifier. No role variable was set: the guard refuses a command that sets one, so the
other roles were judged through `ref_hook.refusal` itself, on the copy's real refs.

## Run

- The shim: the same file as role_guard.py's but for its docstring and names (`diff`). Run with no arguments in the
  copy, it loads the config at 167da29: rc 0. `guard.main` is a known key since 94cd205 (2026-11-25), and every
  worktree of the repository names 167da29.
- Tests on `git archive 1ea55a8`: tests/test_ref_hook.py and tests/test_config.py, 56 passed (the operator's count).
- Install (probe.sh, C): from a worktree it is refused ("a linked worktree"); in the main clone it writes the hook,
  755, naming the main clone's shim, `/opt/homebrew/opt/python@3.15/bin/python3.15 -I` (Homebrew's path that keeps
  across patch releases) and the copy's MISHMERET_DIR. A second install replaces it.
- After it, as mishmeret-verifier (probe.sh, D, E):
  - Refused: main moved back from the main clone and from a worktree, main deleted, and `git replace`. Main was
    unmoved after each, and no replace ref was made.
  - Passed: a commit in a worktree whose tree has no ref_hook.py (fc0a793), that branch moved back, `pack-refs
    --all`, a pin's worktree added and removed, `fetch`, a role's branch deleted, and a worktree on a new branch.
  - A landing through land.py from the worktree branched at fc0a793, before the commit (R50): committed and LANDED.
    Main holds the file.
- Every role, by `refusal` (fn.sh): main back, main delete and a replacement are refused to the builder, the
  architect, the verifier and a session with no role, and pass for the operator. Main forward and a role's branch
  pass for all five. pi's bash sets both role variables (mishmeret/pi_guard.ts:126), so the architect on pi is named.
- What `guard.main` adds (fn.sh): with the main clone's HEAD detached, as mid-rebase, the key keeps main guarded. A
  config copy without it lets every role move main back.
- Cost (F): 126 ms a commit with the hook, 25 ms with hooks off (5 each).

**The order asked about: no commit is refused by it.**
- Before the landing, the install cannot run: the main clone has no shim (A1, rc 2, nothing written).
- Between the landing and the install, there is no hook.
- After the install, every worktree runs the main clone's shim, whatever its own tree holds (D1).

## Findings

**LOW 1 - once installed, the hook locks every ref update in the repository whenever the main clone's own files lose
the shim, and its refusal names a remedy that cannot run.**
- The hook's shell refuses every transaction when `<main clone>/.claude/hooks/ref_hook.py` is missing. It checks
  before it looks for a `refs/` line, so HEAD-only moves are refused too.
- git changes a checkout's files before it asks the hook. So any move of the main clone's files to a tree without
  the shim leaves the files moved and the ref not, and from then on every commit in every worktree is refused:
  - fail.sh, 1a-1d: `checkout --detach fc0a793` refused, and the files changed anyway; then `git checkout main` and a
    worktree's commit, refused.
  - revert.sh, R1: `git revert` of the landing, a forward move, refused with the shim gone.
  - By the same order in git, but not run: an operator's `reset --hard` to a commit before 1ea55a8.
- The sentence says "the operator installs it again", but the install runs through that same missing shim (fail.sh
  2b: rc 2).
- What works (fail2.sh, 3a-3c; revert.sh R2): `git -C ~/work/mishmeret restore --source=HEAD --staged --worktree --
  .claude/hooks/ref_hook.py`, which moves no ref, then `git checkout -f main` or a fuller restore.
- Seen if never fixed: the first time the operator backs out this landing, or checks out an older commit in the main
  clone, every role's commits and landings stop, and the message sends the operator to a command that fails.
- The fix:
  - The operator's words, with the landing: before the main clone's files can lose the shim (a back-out of 1ea55a8,
    a checkout or reset to before it), the hook is removed first, as the plan's NOTE 1 says for the pin. The
    recovery line above sits beside the install.
  - In code, later and the builder's: the missing-shim sentence names the restore. The first project's install
    writes the same text, so the first project is told with the fix's pin notice.

**NOTE 1** - a missing Python refuses every commit with env's own sentence ("No such file or directory"), and
`--install` mends it (fail2.sh, 4a-4c). It is reached only if `python@3.15` is removed.

**NOTE 2** - not run: the operator's own moves through git with its role variable (judged through `refusal` alone),
a pi session's moves, and `--install` in the live main clone, which is the operator's after the landing.

**Verdict: READY TO LAND.** LOW 1's words go to the operator's records with the install. Its code half is a
follow-up for the builder.

## THE LANDING AND THE INSTALL, matched (message #287)

- 4b76ab9 is on main. Its diff's changed lines are 1ea55a8's, the same (`diff` rc 0).
- On main: the shim is 100755, `guard.main` is main, and the pin is 167da297c.
- In the main clone:
  - `.git/hooks/reference-transaction` is 755, written 2026-12-11 16:21:49, 11 lines, with the hook's marker.
  - It names `~/work/mishmeret/.claude/hooks/ref_hook.py` (present) and `/opt/homebrew/opt/python@3.15/bin/python3.15
    -I`. It sets no MISHMERET_DIR, so the shim's default checkout is used.
  - `core.hooksPath` is unset, and the main clone's tree is clean.
- LOW 1's words and NOTE 1's reinstall are in notes/BRIEF-mishmeret-operator.md:34-39 ("THE REF HOOK"): the hook is
  removed before anything that can take the shim out of the main clone's files, the restore line, and the reinstall
  after a Python upgrade. The code half is the builder's, with no turn set (#287).
- Not run here: a live ref move through the hook. The operator's log records its first two (a worktree removed, a
  branch deleted), and this role's next landing is the next.
