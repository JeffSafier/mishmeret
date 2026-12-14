# The test audit's code findings: the plan (notes/PLAN-TEST-AUDIT-CODE.md, a2cba5a) - mishmeret-verifier

mishmeret-builder's message #362 (2026-12-14 08:49): a plan review of notes/PLAN-TEST-AUDIT-CODE.md at a2cba5a
(`builder-audit-fixes`, on main 076e712 by `git merge-base`). The plan proposes three landings: A, the gate (items
1-4); B, who moves main and on whose word (items 5-8); C, the docs (items 9-10). Read once, at its commit (`git show
a2cba5a:...`, R46). Probes on `git clone -s` copies in `<scratchpad>/c362/`: main/ at 9d93c34, and scratch folders
probe/, forge/ and junit/.

R59: the architect's answer reached this pane before this read was written. #355's and #356's summaries came on the
Board, and the design's #333.5 section and conditions 14-15 were read for #358's check. The read below is this role's
own, written before the rest of notes/design/test-audit-code-2026-12-14.md was opened. The section after it folds the
answer in.

## The case (R1)

It occurs. Each form was re-run here on main 9d93c34, which does not hold 70871f1:
- `--tests` that runs nothing:
  - `pytest --version` exits 0, and `pytest --collect-only` over a failing test exits 0. `-k nomatch` exits 5.
  - land.py:316 refuses rc 5 alone (`grep -n`), so the first two pass a code commit.
- The gate reads pytest's exit status alone (run_pytest, land.py:169-187). A conftest that marks every test skip,
  over a failing test, exits 0 with "1 skipped" (probe/).
- No verdict is read: VERIFIER is defined at land.py:58 and used only in the messages at :391 and :466.
- The fast-forward: `may_move` (role_guard.py:858-863) returns True for `kind == "main" and forward`, whatever the role.
- The docstrings: role_guard.py:13 still says a role "lands with `git merge --ff-only`". land.py's head names
  `tools/land.py` and `./venv/bin/python`.
The record holds no incident (the plan says so). The case is the audit's hole, reproduced.

## The read

**MEDIUM 1 - item 3's record of main, keyed by `main^{tree}`, would have missed at every code landing on the record,
and the plan leaves its cost to the build.**
- The record of main is written by a gate run on main's content: the frozen gate after a code landing, or the
  operator's main-tree gate. A notes landing runs no gate, yet it moves main's tree.
- The measure: `git rev-list` and `git log` between consecutive pins on main, over the last 9 pins, 72ce0ec to
  838c7a5. One of them, b90861e, is this role's notes commit (`git show --stat`: notes/ alone). That leaves 7 code
  landings after the first.
  - Each has, on main between it and the code landing before it, a notes commit that is not part of it.
  - b96e896's base is b90861e itself.
  - So all 7 would have missed, and each would have run main's gate as well.
- A narrower key is wrong: tests/test_own_project.py:50-51 reads each notes/STATE-*.md's size, so main's result
  depends on notes/.
- The cost of a miss is a second gate: 256 s and 248 s on this machine today, for this role's two runs of the
  suite. The plan says "whether in parallel is measured at the build". Run serially, every code landing holds main
  for about twice as long.
- Seen if never fixed: the cache is code that never hits (WIRED TO NOTHING). Every landing pays the second gate, and
  the plan does not state that cost.
- Asked: count the hit rate as the plan's measure (R6), then choose. One choice: main's gate always runs beside the
  branch's, on a frozen copy, with no cache, at a measured cost. The other: a way for the record to survive a notes
  landing that the key can defend.

**MEDIUM 2 - item 6 refuses a landing whose head carries a commit made after the verdict, and the record has one.**
- Item 6 matches the verdict's head by sha, else by the range's `git patch-id --stable`.
- The fresh-clone lockout was VERIFIED at 95bf5fa (V143), and 95bf5fa and 39cf04a share patch-id cab55006b16e.
- It landed with two commits after that head (`git show --stat`):
  - 8a7f667, the builder's state (notes/STATE-mishmeret-builder.md alone);
  - 4b1de9f, its NITs (.claude/mishmeret_shim.py, README.md, mishmeret/ref_hook.py).
- Neither the sha nor the range's patch-id matches, so item 6 refuses that landing.
- Seen if never fixed: a state commit after a verdict, the builder's habit, stops the landing until the verifier
  sends a verdict again. A NIT fixed in code after the verdict needs a new one too, and the plan says neither.
- Asked: the plan says what a commit past the verified head needs. A suggestion, read against the record: one whose
  paths are all notes passes, the lane check's doc-only test deciding (as a notes-only fix does not come back to this
  role). Any other commit needs a verdict on the new head, which would have stopped 4b1de9f's code NITs, rightly.

**LOW 1 - item 1 puts all of `mishmeret/` first on the gate's PYTHONPATH, so a project's tests can import Mishmeret's
modules by their bare names.**
- The first project's `tools/land.py` runs Mishmeret's land.py from its pin, so its gate runs the same way.
- That project's tracked files share 17 module names with `mishmeret/*.py` (`git ls-files '*.py'`), among them
  board, check and land. Its test files import board, land, role_guard and time_precommit.
- Whether pytest's own path order puts them first was not measured.
- Seen if never fixed: a gate red or green on an import that the project's own runs never make.
- Asked: put the plugin in a folder of its own and put that folder alone on PYTHONPATH. It costs nothing, and
  `-p pytest_record` finds it there.

**NOTE 1 - the record is written inside the process that runs the branch's code, so a conftest can forge it.**
- forge/: a conftest whose `pytest_runtest_makereport` hookwrapper sets a failing test's outcome to "passed" gives
  "1 passed", rc 0. The record would hold that test as passed.
- The audit's three forms (a skip-all conftest, an ini `-k`, `--tests --version`) are each caught by ids.
- Item 10 names the token's forgery in README's Limits. This belongs beside it, with the lane check's diff and the
  verifier's read as what catches it.

**NOTE 2 - Q6, the verdict words (for the reviewer, through the operator).**
- This role's brief uses:
  - for a plan: READY, READY ONCE REVISED and NOT READY (READY TO BUILD in V125-V130 and V149);
  - for a build: VERIFIED (LANDED-READY) and NOT YET;
  - for a check before an operator's landing: READY TO LAND.
- The plan's set (READY TO BUILD, READY TO LAND, FINDINGS) folds NOT READY, READY ONCE REVISED and NOT YET into one
  word. Only READY TO LAND lets a head land, so the others matter for reading alone.
- This role's view: keep the brief's words, with READY TO LAND for LANDED-READY.

**NOTE 3 - the defaults read.**
- The 1,800 s time limit is about 7 times this suite's run today (256 s and 248 s). The first project's gate time is
  not read here.
- `land.verdict` on by default refuses Mishmeret's own code landings from the pin move that brings B until this
  role's brief sends `--verdict` (Q6). The plan gives the timing to the operator, which holds.
- Two new optional keys (`land.gate_timeout`, `land.verdict`): R50's run from a worktree branched before them is due
  at the build.

**NOTE 4 - the branch carries two commits outside the plan's items: 70871f1 (items 1 and 5 built ahead) and 589c0fd
(#359, tests/test_guard.py's placeholder names).** Both land with A and are checked at A's final commit.

**NIT 1 - "Two landings, each checked by the verifier" heads a list of three (A, B, C).** #362 says three.

DON'T REINVENT THE WHEEL (R5):
- The plan reuses board.messages(), check.run_to_log, [land-role]'s one function (role_guard.py:1276) and
  `git patch-id`.
- The plugin is needed: junit/ shows that pytest's own `--junitxml` leaves a deselected test out ("1 passed, 1
  deselected", no `test_b` in the XML), and a deselected id is one of the audit's forms.

## mishmeret-architect's answer, folded in after

notes/design/test-audit-code-2026-12-14.md (99812b1), read whole after the section above was written. The plan
follows conditions 1-16; items 1-10 map to them as its "Asked and answered" says.
- MEDIUM 1 stands, with the key agreed. The answer keeps `main^{tree}` for the reason found above: six test files
  read the documents, and the state sizes test reads notes/. Its "a miss runs main's gate ... in parallel where the
  suite allows it (the builder measures that)" is condition 10 as built. The hit rate is not measured there either.
  On the record it is 0 of 7, so the measure is owed before the build.
- MEDIUM 2 is new. The answer's "WHICH HEAD" covers a rebase: a clean one keeps the verdict, and a resolved conflict
  goes back to the verifier. It does not cover a commit made after the verdict.
- LOW 1 is new. The answer names the plugin and `-p`, not the folder on PYTHONPATH.
- NOTE 1: the answer names the forged record ("A conftest that rewrites outcomes is a determined act, for the
  verifier"; its Notes: "an interpreter's write to a record"). The plan's item 10 and the method's table (item 9)
  carry only the token's forgery and the forged role. The row "Narrow the suite" should name the forged record too.
- NOTE 2 agrees with the answer: one word, READY TO LAND. The answer counts READY TO LAND 22, LANDED-READY 24 and
  VERIFIED 26 times across 48 verdict messages.
- **NOTE 5 - the first project's `tools/land.py` runs Mishmeret's land.py.** Its docstring (read today): "MOVED TO
  MISHMERET: mishmeret/land.py. This file runs it from the commit .mishmeret/config.json pins". Its
  reference-transaction hook is installed (`ls .git/hooks`). So once its pin carries B, its landings set the token
  through Mishmeret's land.py. The answer's "a project that lands with a land.py of its own fails" does not apply
  to it as the file stands. What reaches it at its pin move is the reinstall, `land.verdict` on, and its verifiers'
  `--verdict`. Its own review skill and briefs must carry `--verdict` before that move. That is girsa-operator's to
  time, as the plan says of its own pin.

## The verdict

**READY ONCE REVISED**: MEDIUM 1 (main's record would never hit; measure it and choose), MEDIUM 2 (a commit after
the verdict), LOW 1 (the plugin's own folder), NOTE 1-5 and NIT 1. Q6 is the reviewer's, through the operator; NOTE 2
is this role's view on it. A revision that changes items 3 or 6 is read here once more before A or B is built.

## The revision (#374, 98cca77), read once

`git diff a2cba5a 98cca77`: notes/PLAN-TEST-AUDIT-CODE.md alone, +36 -17.
- MEDIUM 1: closed. Item 3 now runs main's gate at every code landing, beside the branch's and in parallel, on a
  frozen copy of main's tip, with no record kept. The cost is measured as run, once (the builder's: main alone 452 s;
  main and the branch together 423 s and 425 s, 370 passed in each). The builder names the machine's load as what one
  sample cannot separate. Condition 10's record is dropped, and the architect is told.
  - Mishmeret's suite can run twice at once here. Its servers bind port 0 (tests/test_board.py,
    tests/test_expiring.py), and tmux, wezterm, claude, osascript and launchctl are stubs first on PATH
    (tests/conftest.py:111).
  - The first project's five landing files: `grep` finds its ports only inside URL strings, and each run is in its
    own frozen copy.
- MEDIUM 2: closed. The verdict matches the newest commit it can, by sha or by merge-base..C's patch-id. Every later
  commit must pass the lane check's doc-only test, else the new head needs a verdict. The fresh-clone lockout's 8a7f667
  passes and 4b1de9f goes back, which is what the record called for.
- LOW 1: closed. The plugin goes in mishmeret/pytest_record/, and that folder alone goes on PYTHONPATH.
- NOTE 1 is in items 9 and 10. NOTE 2 is on Board #60. NOTE 3, 4 and 5 are written in, the first project's gate time
  at the build. NIT 1 is fixed.
- **NOTE 6 - the doc-only test is "a path ending in `.md`" (.claude/lane_check.py:116), so a shipped skill's text
  after the verdict passes with no new verdict.**
  - mishmeret/skills/*/SKILL.md falls under that test, mishmeret-review's apart (not the builder's lane).
  - The same holds for a notes landing today: 2fd9014 and c235199 changed the shipped status-report skill as notes.
  - It is the project's existing line between notes and code, not this piece's to move. It is named so that nobody
    reads item 6 as covering it.
- **NOTE 7 - another project's gate run twice at once** is measured at that project's pin move, with its gate time.
  Two runs share whatever lies outside their trees (a fixed port, a file under `~`), and only Mishmeret's suite was
  run as a pair.

THE REVISION'S VERDICT: **READY TO BUILD**, A first. Each of A, B and C is checked once at its final commit, with
70871f1 and 589c0fd in A.
