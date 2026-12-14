# The test audit's code findings: a verdict to land, a gate that counts, `--tests` that runs a test, the fast-forward

## The case

The reviewer, in the operator's pane (2026-12-14), relayed as the operator's #348: "audit code fixes now" - before the
timeout manager and the rest of the builder's queue. The audit (2026-12-13, read-only, at a5059ea; the reviewer's
~/Downloads, not committed: it reads a private repository) was validated by mishmeret-operator at 12f5b52
(notes/AUDIT-TEST-METHOD-2026-12-13.md); its lane's part landed (b96e896, 2a82c88: the lane check refuses an added skip
or narrowing line and fewer test functions; the verifier's brief and review skill left the builder's lane - #340). The
code findings went to mishmeret-architect as design questions (#333, 2026-12-14); its answer is built in below once
given.

PROBED ON MAIN e75143f (the builder, 2026-12-14; scratch aud/):
- `--tests` that runs nothing: `pytest --version` exits 0 ("pytest 9.2.0"), `pytest --collect-only tests` exits 0 (1
  test collected, none run), `-k nomatch` exits 5. land.py refuses only exit 5 (:316), so `--tests=--version` and
  `--tests "--collect-only ..."` pass a code commit unstamped; only the literal `--tests none` writes "No test was
  run" (:288). The audit committed both on a scratch branch at a5059ea.
- The gate reads the exit status alone (run_pytest, :169-187): a conftest marking every test skip exits 0 ("1 skipped"
  here; the audit's full suite: "359 skipped in 1.5 s", exit 0). The audit's other two: a pytest.ini `-k` deselecting
  the failing files (245 passed, 101 deselected, exit 0) and every test body cut to `return` (354 passed, exit 0). The
  gate's pytest has no time limit (the audit's first run stalled in it).
- No verdict is read: VERIFIER appears in land.py only in two messages (:391, :466). A code landing passes with no
  verifier's word.
- The fast-forward: `may_move(builder, operator, "main", forward=True)` is True (role_guard.py :864: "a fast-forward -
  what a landing does - is any role's"); backwards False. The guard refuses `git -C <main> merge --ff-only x`
  [through-land] and lets `python3 -c "import subprocess; subprocess.run(['git','-C',<main>,'merge','--ff-only','x'])"`
  through - its own stated limit (:28-30: another interpreter is not read). The audit ran it end to end with the ref
  hook installed: a skip-all conftest and a broken change reached main.
- Docstrings: role_guard.py :13 says a role "lands with `git merge --ff-only`", which the guard refuses (THROUGH_LAND);
  land.py :3-20 names `tools/land.py`, girsa-operator and girsa-builder, and `./venv/bin/python`.
- The ref hook's cover of `git symbolic-ref` on main depends on git's version (the audit: unjudged on git 2.43; measured
  here on 2.56.1); nothing checks git's version.

ON THE RECORD: every code landing of this project ran land.py (the log and the Board's holds); the case is a hole, not
an incident. No escape is recorded here (no escapes file - finding 5).

## What changes (proposed; each waits on the architect's answer to #333)

1. `--tests` RUNS A TEST (finding 4). After the named tests run, pytest's own summary is read: no "N passed" with N >= 1
   is refused ("--tests ... ran no test"), whatever the exit status - `--version`, `--help`, `--collect-only`, `--co`,
   `--fixtures`, `--markers`, a `-k` that deselects all, a skip-all. No list of options to keep up. `--tests none`
   unchanged (its stamp). The summary read from `-rN` output's last line, or a `--junitxml` to scratch (Q4).
2. A GATE THAT COUNTS (finding 3). The landing gate runs with `-o addopts=` and reports collected, passed, skipped,
   deselected and xfailed (read as in item 1). A landing is refused when the branch runs fewer passed, or more
   skipped, deselected or xfailed, than main does, unless `--because` carries the reviewer's words (as the lane check's
   THE SUITE rule). Main's counts: from the gate's run on the frozen main copy at the last landing, kept by main's sha;
   or a collection-only run on main (Q3). A time limit on the gate's pytest (the config's, a default) - or with the
   timeout manager (Q3).
3. A VERDICT TO LAND CODE (finding 2). A code landing is refused unless the verifier (`land.verifier`) has said VERIFIED
   (or LANDED-READY) for the branch's head before the rebase - read from the Board's record, a message from the
   verifier to the role naming that head's short sha and the verdict word (Q2). A notes landing unchanged. The
   operator's main-tree code commit: Q2.
4. THE FAST-FORWARD (finding 1): Q1 - the audit's token, or a named cost.
5. Docstrings (finding 7): role_guard.py :13 and land.py :3-20 say what the code does. The git version: Q5.
6. Escapes (finding 5) and the method in one document (finding 6): the architect's to place (#333 items 5-6).

## Questions for mishmeret-architect (beside #333)

- Q1. THE TOKEN CAN BE FORGED. Every role runs as one user: a token land.py writes (in the main clone's git dir, under
  the main lock) can be written by the same `python3 -c` that runs the merge - the guard reads no write into `.git`, and
  A12's interpreter rule reads tracked files alone. It stops a script that runs git by accident, not a role that means
  it. Is the token worth its cost (the operator's own moves of main, a pin bump, a hand recovery), or is the bypass a
  named cost beside the guard's own limit (:28-30), with item 3's verdict as the check that counts?
- Q2. WHERE THE VERDICT IS READ. The Board's messages record each sender's role: board.py's as_self (:1193) refuses
  a session sending as another role - a mistaken `--role`, not a chosen one (`env -u CLAUDE_CODE_AGENT` passes, its
  own comment :1178; the guard's refusal() lets `send --role <verifier>` from a builder through, probed). So the
  record stops a mistake, as Q1's token would. Every verdict this project has sent names the head it read (#344: "at
  09583da ... VERIFIED, LANDED-READY"); reading it there needs no new format in the reviews. Is the Board the record,
  the review file, or both? Is the word VERIFIED enough, or LANDED-READY alone? The operator's main-tree code commits: exempt, or a verdict
  too?
- Q3. MAIN'S COUNTS. Keep the last landing's frozen-copy counts by main's sha (no extra run; a notes landing or the
  operator's commit moves main - then a run), or run main each time (about 4 minutes more per landing)? The time limit:
  this piece, or the timeout manager's?
- Q4. A skip for an absent tool (pi, playwright) differs by machine: a skip count against main may refuse a landing
  on a machine with fewer tools. Count against main on the same machine (both runs here), or the config's tolerance?
- Q5. The git version: refuse the ref hook's install below a version (which one passes symbolic-ref to the hook is not
  measured), or say it in REFERENCE.md and the pin skill?

## Not in this piece

- A test body cut to `return` or a weakened assert: counts cannot see it; the verifier's mutations and the lane check's
  diff are the check (the audit's improvement 5-6: mutation choice, coverage - the architect's).
- The first project's particulars (its 5-file gate, its editable `tools/land.py`): girsa-operator's, through the
  reviewer (the operator's table, row 3).

## Files

- mishmeret/land.py (items 1-3, 5), mishmeret/role_guard.py (item 5's docstring; item 4 if built)
- tests/test_land*.py or tests/test_guard.py (where land.py's tests live), placeholder repositories
- docs/REFERENCE.md, README.md (the landing's new refusals)
- notes/PLAN-TEST-AUDIT-CODE.md, notes/LOG.md, notes/STATE-mishmeret-builder.md
