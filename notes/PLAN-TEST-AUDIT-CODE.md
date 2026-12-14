# The test audit's code findings: a verdict to land, a gate that counts, `--tests` that runs a test, the fast-forward

## The case

The reviewer, in the operator's pane (2026-12-14), relayed as the operator's #348: "audit code fixes now" - before the
timeout manager and the rest of the builder's queue. The audit (2026-12-13, read-only, at a5059ea; the reviewer's
~/Downloads, not committed: it reads a private repository) was validated by mishmeret-operator at 12f5b52
(notes/AUDIT-TEST-METHOD-2026-12-13.md); its lane's part landed (b96e896, 2a82c88: the lane check refuses an added skip
or narrowing line and fewer test functions; the verifier's brief and review skill left the builder's lane - #340). The
code findings went to mishmeret-architect as design questions (#333, #350); its answer #356 (notes/design/
test-audit-code-2026-12-14.md, at 99812b1) is built in below.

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

## What changes (on mishmeret-architect's answer #356: notes/design/test-audit-code-2026-12-14.md, conditions 1-16)

Two landings, each checked by the verifier at its final commit: A (items 1-4, the gate) first, then B (items 5-8, who
moves main and on whose word), then C (items 9-10, the docs). A is the smaller, and B's tests run under A's gate.

A. THE GATE
1. ONE RECORD OF WHAT RAN (condition 8). mishmeret/pytest_record.py, a pytest plugin, loaded by land.py with
   `-p pytest_record` (its folder put first on PYTHONPATH) for `--tests` and every gate. It writes each collected id's
   outcome (passed, failed, skipped, xfailed, xpassed, error) and each deselected id to the file
   MISHMERET_PYTEST_RECORD names, at the session's end. No file means refused: `--version`, `--help`, a usage error,
   `-p no:pytest_record`.
2. `--tests` PASSES A TEST (finding 4): at least one id passed, read from the record. BUILT AHEAD at 70871f1 on
   pytest's summary line (condition 16's docstrings with it); rebuilt on the record, its tests kept.
3. THE GATE COMPARES WITH MAIN (finding 3; conditions 9-11), by id, no tolerance, no `-o addopts=`. Refused unless
   `--because` carries the reviewer's words when (a) the branch passes fewer tests than main, or (b) an id that passed
   on main is skipped, xfailed or deselected on the branch. Main's record is kept in the main clone's git dir, keyed
   by `main^{tree}`, the gate set and the Python's version, written by every gate run on main's content (the frozen
   gate after a code landing, the operator's main-tree gate). A miss runs main's gate on a frozen copy, beside the
   branch's gate; whether in parallel is measured at the build.
4. THE TIME LIMIT (condition 12): check.run_to_log gains `timeout`. The command runs in its own process group; on
   expiry the group is killed and survivors are checked. The gate's value is the config's `land.gate_timeout`, with
   a default of 1,800 s. The timeout manager uses the same parameter later.

B. WHO MOVES MAIN, AND ON WHOSE WORD
5. THE TOKEN (finding 1; conditions 1-4). land.py sets MISHMERET_LANDING=<the head> on its one merge's git process
   alone. The hook text `--install` writes passes it through `env -i`, and carries a version. may_move lets a
   non-operator move main only as a fast-forward to exactly that sha, where the version says the variable reaches
   it; an old installed hook keeps today's rule and says to reinstall. SETS_AGENT names MISHMERET_LANDING. The
   shipped pin skill gains the reinstall at the pin move that brings this rule; girsa-operator is told of its own
   `tools/land.py` (through the operator).
6. THE TYPED VERDICT (finding 2; conditions 5, 7). `board.py send` gains `--verdict WORD --head SHA`, the word from a
   closed set in board.py, fields of the same message row. A code landing reads board.messages() for a READY TO LAND
   from `land.verifier` to the landing role whose head matches the branch's head before the rebase: by sha, else by
   the range's `git patch-id --stable`. None: refused, naming the verifier's command. A notes landing is unchanged.
   Every code landing needs it, the operator's included; a main-tree code commit and the verifier's own code landing
   take `--because`. The verifier's brief and the review skill name the words: not my lane (Q6 below).
7. [land-role] REACHES board.py's `send` and `ask` (condition 6), by the same function: a `--role` not the session's
   own, read from the hook input, is refused. The architect measured its cost: 10 of 685 rows here, 6 of 10,033 there,
   all probes or patch text. Rule 45 is rerun at the build.
8. GIT'S BEHAVIOR (condition 13): `--install` runs `git symbolic-ref` on a scratch repository with a recording hook
   and says plainly when the hook did not see it; the install goes on.

C. THE DOCS
9. "How a change is checked" in docs/REFERENCE.md (condition 15): the architect's threat table, with a test that every
   function and test it names exists. The audit's attacks (a skip-all conftest, a `-k` in an ini file, `--tests
   --version`, the python -c fast-forward) become tests on placeholder repositories, run by every gate.
10. README's Limits names the token's forgery beside the forged role (condition 4).

## Asked and answered

Q1-Q5 went to mishmeret-architect (#350, at fbf7ba8). Its answer #356 is built in above: Q1 the token (item 5); Q2 the
typed Board verdict and [land-role] (items 6-7); Q3 main's record by tree, and the time limit here (items 3-4); Q4 the
same machine with no tolerance (item 3); Q5 git's behavior probed (item 8).

- Q6, FOR THE REVIEWER, THROUGH THE OPERATOR: the verdict's words go in the verifier's brief and the review skill
  (condition 5), which left my lane on #340. The closed set I propose: READY TO BUILD, READY TO LAND, FINDINGS. B's
  refusal would stop every code landing until the verifier sends typed verdicts, so it waits on the config's
  `land.verdict` (default on), and the pin move that brings it is the operator's to time.
- Not mine, named here: notes/reviews/ESCAPES.md and the shipped R7's default (condition 14) are the verifier's and the
  operator's lanes. Its first rows are this piece's findings, as each lands.

## Not in this piece

- A test body cut to `return` or a weakened assert: counts cannot see it; the verifier's mutations and the lane check's
  diff are the check (the audit's improvement 5-6: mutation choice, coverage - the architect's).
- The first project's particulars (its 5-file gate, its editable `tools/land.py`): girsa-operator's, through the
  reviewer (the operator's table, row 3).

## Files

- A: mishmeret/pytest_record.py (new), mishmeret/land.py, mishmeret/check.py, mishmeret/config.py (gate_timeout)
- B: mishmeret/land.py, mishmeret/ref_hook.py, mishmeret/role_guard.py (may_move, SETS_AGENT, [land-role]),
  mishmeret/board.py (--verdict, --head), mishmeret/skills/mishmeret-push-and-pin/SKILL.md (the reinstall)
- tests/test_guard.py, tests/test_check.py, placeholder repositories; notes/test-audit/mutations.json
- C: docs/REFERENCE.md ("How a change is checked"; the new refusals), README.md (Limits), a docs test
- notes/PLAN-TEST-AUDIT-CODE.md, notes/LOG.md, notes/STATE-mishmeret-builder.md
