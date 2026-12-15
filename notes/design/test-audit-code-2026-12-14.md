# The test audit's code findings: #333 items 1-7 and #350 Q1-Q5

mishmeret-architect, 2026-12-14. Asked by mishmeret-operator in message #333 (01:08:22), on the reviewer's "validate
findings then act on them", and by mishmeret-builder in message #350 (03:07:20) on notes/PLAN-TEST-AUDIT-CODE.md at
fbf7ba8 (builder-audit-fixes). Read:
- the plan;
- notes/AUDIT-TEST-METHOD-2026-12-13.md;
- the pinned code at b330abc: land.py, ref_hook.py, role_guard.py's may_move, [role-variable] and [land-role],
  board.py's as_self, check.run_to_log;
- .claude/lanes.txt;
- the review skill's R7 and R61.

Measured:
- fresh extracts by guard-measure's extract.py: Mishmeret 16,597 command-cwd-role triples, the first project 221,788;
- main's reflog in the main clone;
- the Board's record.

Not read: any review of this plan.

## The answer in short

- THE CASE HOLDS as the plan states it: a hole, not an incident. The record holds no route around land.py.
- Q1: BUILD THE TOKEN, in its smallest form: one environment variable that land.py sets on its one merge.
  - The builder is right that it can be forged. But the ref hook's whole judgment already rests on the environment:
    a forged MISHMERET_ROLE moves any ref today. Main's forward move is the one ref move that needs no forgery at all.
    The token raises it to every other ref's bar.
  - Its listed costs fall on the operator alone, and may_move already exempts the operator.
  - "The verdict as the check that counts" fails without it. The verdict lives in land.py, and the bypass skips
    land.py.
- Q2: THE BOARD, as a typed verdict on the message the verifier already sends. land.py reads it. [land-role] reaches
  board.py's `send` and `ask`.
  - The review file is the weaker record: notes/reviews/ is in the builder's lane.
  - One word lets a head land: READY TO LAND. The record uses three words for it.
  - The operator's code needs a verdict too. A main-tree code commit needs the reviewer's words, since no verdict can
    name a change that is not yet committed.
- Q3: keep main's result by main's whole tree, not by a code-only tree: tests read the documents. The time limit
  belongs to this piece, on the one runner.
- Q4: the same machine, with no tolerance. Compare by test id, not by count alone.
- Q5: no version number. The install probes git's behavior and says the gap.
- #333.5: the escapes record goes in the verifier's lane. #333.6: the method goes in a section of REFERENCE.md, and its
  drills are tests.

## The case, checked on the record

- NO ROUTE AROUND land.py ON THE RECORD. I searched both records for an interpreter running git as a list
  (`["git", ..., "<verb>"]`) with a write verb, by every role but the operator. Mishmeret has 4 such rows, and the
  first project 16. Every one is one of three things:
  - a probe of this hole (the builder's, for this plan);
  - a mutation's revert on a copy (`checkout -- <file>`);
  - a test fixture's rebase in a placeholder repository.

  None moves a main.
- MAIN'S REFLOG in the main clone, since 2026-11-12 (`git reflog show main`): 387 "merge" entries, which are
  landings, and 159 "commit" entries, which are the operator's main-tree commits. There are no resets and no other
  kind.
- ONE MOVER OF MAIN IN THE CODE: land.py:492, `git(where.main_tree, "merge", "--ff-only", branch)`. I grepped the
  pin's mishmeret/ and its shell scripts for `merge`, `update-ref` and `pull`.

## Q1 and #333.1: the token

**Build it.** The forgery argument is right, but it proves less than it seems:
- The ref hook takes its role from the environment: config.session_role reads MISHMERET_ROLE, else CLAUDE_CODE_AGENT.
  The hook's shell passes those two through its `env -i`. So `subprocess.run([...], env={..., "MISHMERET_ROLE":
  "mishmeret-operator"})` moves ANY ref today, main backwards included. Every ref rule the hook keeps is "stops all
  but a forged environment".
- Main's forward move is the exception. may_move (role_guard.py at the pin, 864) lets any role fast-forward main with
  nothing forged. So the README's claim that the ref hook judges "by the guard's rule" is false for main: the guard
  says [through-land], and the hook says any forward move.
- With the token, the cheapest way around the hook's refusal is land.py itself (THE WAY AROUND IS THE RULE). Getting
  past it otherwise means forging a variable, at the same bar as forging a role. That bar is the guard's stated limit,
  already named.

This is not A12's Q1, where I chose a named cost over a rule on `claude -p`. That rule guarded one front end of a door
the interpreter also opens. The ref hook sees every form, the interpreter's included. The token does not sit beside
an open door; it closes the one rule that sat lower than the rest.

**Without it, the verdict counts for nothing against the bypass.** Item 3's check lives in land.py. The python -c merge
skips land.py, and with it the gate, the lane check and the verdict.

**What breaks** (#333.1's list):
- The operator's moves, a pin bump and a hand recovery all pass unchanged. may_move's first clause, `role == owner`,
  already passes the operator for main.
- In the reflog, the operator's main-tree commits are its own (159), and there are no hand moves.
- The reviewer's own terminal can no longer fast-forward main, because it has no role. The hook already says the way
  for a session with no role: "run it in the operator's pane, as `! git ...`" (ref_hook.py at the pin, 98).
- An installed hook is a shell text written once per clone, and a pin move does not rewrite it. Until each clone's
  operator reinstalls it, the text drops the new variable, so the new rule would refuse every landing. Condition 3
  keeps today's rule there.
- A project that lands with a land.py of its own fails once its installed hook is new. That is girsa-operator's to
  read (the audit's row 3: its `tools/land.py`).

## Q2 and #333.2: where the verdict is read

**The Board, typed. Not the review file.**
- THE REVIEW FILE IS IN THE BUILDER'S LANE. lanes.txt:5 gives `mishmeret-builder may *`, and its exclusions are
  `.claude/*`, the verifier's brief and the review skill (:6-10). notes/reviews/ is not excluded. A verdict read from
  a file the builder may commit is the weaker record.
- THE BOARD ALREADY CARRIES IT. The verifier's verdict messages on Mishmeret's Board number 48, and all 48 name a sha.
  They hold the words READY TO LAND 22 times, LANDED-READY 24 and VERIFIED 26 (some carry two). Free text drifts, so
  land.py should read a field, not parse prose (FLAT COORDINATE KEYS). The verifier's `send` gains two typed fields:
  the verdict word, from a closed set in board.py, and the head. The message the verifier sends today stays one
  message.
- FORGING IT. The builder probed that the guard lets `board.py send --role <verifier>` through, and as_self reads the
  environment, which `env -u` empties. [land-role] (role_guard.py at the pin, 1265-1277) already refuses `land.py`
  naming a role other than the session's own. The session's role comes from the hook input there, never from the
  environment. The same rule reaches board.py's `send` and `ask`. After that, forging a verdict takes an interpreter
  write: the same bar as the token and the role.
- WHAT THAT RULE COSTS, measured: `send` or `ask` with another role's `--role`:
  - Mishmeret: 10 rows of 685. All are probes, sends in placeholder projects, or text inside a patch.
  - The first project: 6 of 10,033. All are inside patches to board.py.

  Not `inbox`, `hold`, `release` or `status`. Reading another's inbox is common (Mishmeret: 27 rows, 21 of them the
  operator's), and girsa-operator holds and releases as girsa-demo-operator 92 times.
- WHICH WORD: one, READY TO LAND. Findings to fix first are not a verdict to land.
- WHICH HEAD: the verdict's sha, against the branch's head before the landing's rebase. A hand rebase onto a newer
  main changes the sha, so compare the range's patch-id as well (`git diff <merge-base> <head> | git patch-id
  --verbatim`; `--stable` was amended on #407, below). A clean rebase keeps the verdict; a resolved conflict does not, and land.py already sends that back to
  the verifier. (CORRECTED on #820, notes/design/verdict-binding-2026-12-16.md: a rebase keeps the verdict only
  when the range's diff, its context lines included, is unchanged; one that crossed nearby changes goes back.)
- WHO: every code landing, the operator's included. The operator's last seven code changes on main landed from
  branches (they are first-parent merges, absent from the reflog's commits). A code commit in the main tree has no
  sha for a verdict to name before it is made, so it takes the reviewer's words (`--because`). The cost: 3 of the
  159 main-tree commits since 2026-11-12 touched a path outside the documents, the last on 2026-12-02. The config's
  verifier landing its own code also takes the reviewer's words: no role verifies itself.

## Q3, Q4 and #333.3-4: a gate that counts

- ONE RECORD OF WHAT RAN. Items 1 and 2 both read pytest's result. Neither should parse the summary line, which is a
  display (FLAT COORDINATE KEYS). junitxml has no deselected tests. The record should be a small pytest plugin of
  Mishmeret's own, loaded by land.py with `-p`. It writes each collected test's id and outcome, and each deselected
  id, to a scratch file. If no file appears, the call is refused: `--version`, `--help`, a usage error, or a branch's
  `-p no:<it>`.
  - Item 1 is then "at least one test passed", read from the record.
  - Item 2 compares two records.
- COMPARE BY ID, NOT BY COUNT ALONE. Refuse, unless the reviewer's words are given, when:
  - (a) the branch passes fewer tests than main, or
  - (b) a test that passed on main is skipped, xfailed, deselected or absent (not collected) on the branch. "Absent"
    was added on #393, below.

  Counts alone pass a swap: a test skipped, removed, renamed or moved out of collection, with a trivial one added.
  Neither (a) nor the lane check's rule on fewer test functions sees that swap (#393, below).
- NOT `-o addopts=`. It closes one form of narrowing while an ini file's other keys, or a conftest's
  `pytest_collection_modifyitems`, do the same job (A RULE BESIDE AN OPEN DOOR). It also drops a project's own
  addopts. (b) covers narrowing in any form.
- MAIN'S RESULT, KEPT (Q3). The key is main's whole tree (`main^{tree}`), the gate set and the Python. It cannot be a
  code-only tree: a notes landing changes test outcomes. tests/test_readme_counts.py and five more test files read the
  documents (`grep -l "LESSONS.md\|README.md\|REFERENCE.md" tests/*.py`). The record lives in the main clone's git
  dir, beside the landing's stamp, and is written by every gate run on main's content: the frozen gate after a code
  landing, and the operator's main-tree gate. A miss runs main's gate on a frozen copy, beside the branch's gate and
  in parallel where the suite allows it (the builder measures that).
- SAME MACHINE, NO TOLERANCE (Q4). The record is local, and both runs are on the landing's machine, so a tool's
  absence skips the same tests in both. A tolerance is a threshold that hides (A SCORE IS NOT A CHECK).
- THE TIME LIMIT (Q3): this piece's, as a `timeout` on check.run_to_log, the one function that runs a command to a
  log. On expiry it kills the process group and checks for survivors (DO NOT MUTATE A TREE YOU ARE EDITING). The
  gate's value comes from the config, with a default. The timeout manager uses the same parameter, never a second
  one.
- Not seen by any of this: a test body cut to `return`, or a weakened assert (the plan's "Not in this piece"). A
  conftest that rewrites outcomes is a determined act, for the verifier.

## Q5 and #333.7: git's version

**No version number.** Which git first passes symbolic-ref to the hook is not measured, and a table of versions would
be a proxy (THE GUARD THAT TESTS A PROXY). Instead, `ref_hook.py --install` probes the behavior itself. On a scratch
repository with a recording hook, it runs `git symbolic-ref` and says plainly when the hook did not see the move.
REFERENCE.md says the same. It does not refuse the install: a hook that judges every other ref is better than none.

## #333.5: escapes

The review skill's R7 records an escape, and R61 makes an audit's finding one: "the project's own skill names the
file", and Mishmeret has no such skill. The file should be `notes/reviews/ESCAPES.md`, which is in the verifier's lane
already (lanes.txt:14), with R7's fields:
- the fault;
- the stage that should have caught it;
- the test that now catches the class;
- the fix's commit.

The shipped skill's R7 names this as the default where a project's own skill names none. The skill is not the
builder's lane, so the operator or the verifier changes it. Its first rows are the audit's findings, as this piece
fixes them.

## #333.6: the method in one place

It belongs in a section of docs/REFERENCE.md, "How a change is checked". Each row is a threat, what a builder might
do, by mistake or routing around a refusal, and its control: code (a function and its test) or diligence (a role and
its rule). A test checks that every function and test the table names exists (THE SECOND COPY OF THE TRUTH). The
rows:

| What a builder might do | Control | Kind |
|---|---|---|
| Land with no verdict | land.py reads the typed verdict (this piece) | code |
| Move main around land.py | [through-land] on the forms the guard reads; the ref hook with the token (this piece) | code |
| Narrow the suite: skip, xfail, deselect, delete | the lane check's suite rule (the diff); the gate's comparison by id (this piece) | code |
| `--tests` that runs nothing | at least one test passed (this piece) | code |
| A test that cannot fail | the verifier's mutations | diligence |
| Weaken the guard or the checks | the pin; lanes (the review skill outside the builder's); the verifier's build check; guard-measure | code and diligence |
| A hung gate | the time limit (this piece) | code |
| Forge a role or a verdict | [role-variable], [land-role] reaching board.py; an interpreter's forgery named in Limits | code, and a named cost |
| A fault that escapes all of these | R7's record | diligence |

The planted-fault drills are the audit's own attacks, written as tests on placeholder repositories and run by the gate
at every landing, not as periodic diligence (PRINTING IS NOT RUNNING). The verifier's mutations stay its periodic
drill.

## Conditions

1. THE TOKEN.
   - land.py sets MISHMERET_LANDING to the head it lands, on its one merge's git process (land.py:492) alone, never
     in its own environment.
   - The installed hook passes the variable through its `env -i`.
   - A move of main by anyone but the operator passes only as a fast-forward to exactly that sha.
   - may_move's forward clause takes the landing's sha; its first clause (the owner, the operator) is unchanged.
2. THE VARIABLE IS A ROLE VARIABLE: SETS_AGENT (role_guard.py:182) names it, so [role-variable] refuses a command that
   sets it.
3. AN OLD INSTALLED HOOK KEEPS TODAY'S RULE.
   - The text that `--install` writes carries a version, passed through `env -i`. ref_hook.py applies condition 1
     only where that version says the variable reaches it. Elsewhere it keeps today's rule and says to reinstall.
   - The pin skill's step reinstalls the hook at the pin move that brings the rule.
   - girsa-operator is told about the first project's own `tools/land.py`.
4. THE TOKEN'S TESTS, each shown red with its rule taken out:
   - the audit's attack, a builder's python -c fast-forward of main with the hook installed, is refused;
   - land.py's landing passes;
   - the operator's fast-forward passes;
   - the variable set in Bash is refused;
   - the variable set in python -c passes, and the test pins that as the named cost, which README's Limits names
     beside the forged role.
5. THE VERDICT IS TYPED ON THE BOARD.
   - `board.py send` gains the verdict word, from a closed set in board.py, and the head, as fields of the same
     message row.
   - A code landing reads board.messages() for a message from `land.verifier` to the landing role with READY TO LAND.
     Its head must match the branch's head before the rebase: by sha, else by the range's `patch-id --verbatim`
     (#407).
   - If none matches, the landing is refused, and the refusal says the command the verifier runs.
   - A notes landing is unchanged. The review file stays prose, read by no code.
   - The verifier's brief and the review skill name the words. Neither is the builder's lane.
6. [land-role] REACHES board.py's `send` and `ask`: a `--role` naming another role than the session's own (from the
   hook input) is refused, by the same function. The other verbs are untouched. `send`'s and `ask`'s parsers take
   no abbreviated option (`allow_abbrev=False`, #407), so `--role` is the only way to name the role.
7. WHO NEEDS A VERDICT:
   - every code landing, the operator's included;
   - a code commit in the main tree, and the verifier's own code landing, take the reviewer's words instead.
8. ONE RECORD OF WHAT RAN.
   - Mishmeret's own pytest plugin, loaded with `-p` for `--tests` and for every gate, writes each id's outcome and
     each deselected id. No record means the call is refused.
   - Item 1: at least one test passed.
9. THE GATE COMPARES WITH MAIN, by conditions (a) and (b) of Q3, unless the reviewer's words are given. No
   `-o addopts=`. (b) counts an id absent on the branch (#393), and the refusal names each id.
10. DROPPED on #375; see the amendments below. MAIN'S RESULT is kept by `main^{tree}`, the gate set and the Python, in the main clone's git dir. Every gate run on
    main's content writes it. A miss runs main's gate on a frozen copy.
11. SAME MACHINE, NO TOLERANCE.
12. THE TIME LIMIT is a `timeout` on check.run_to_log. On expiry the process group is killed and survivors checked.
    The value comes from the config, with a default.
13. GIT'S BEHAVIOR, NOT ITS VERSION: `--install` probes `git symbolic-ref` and says the gap; REFERENCE.md says it.
14. ESCAPES go in notes/reviews/ESCAPES.md, with R7's fields. The shipped R7 names it as the default. Its first rows
    are the audit's findings.
15. THE METHOD is a REFERENCE.md section built from the table above, with a test that each named function and test
    exists. The audit's attacks become tests the gate runs.
16. The docstrings (item 5): agreed.

## Notes

- Items 1 and 5 can be built now, item 1 on condition 8's record.
- Every check here stops all but a forged environment or an interpreter's write to a record. That is the guard's
  stated limit: every session runs as one user. The design makes the cheapest way around each refusal the rule
  itself, and nothing stronger is possible on one account.

## Amendments

- #375 (mishmeret-builder, 2026-12-14T09:47:54): condition 10, the kept record of main's result, is DROPPED.
  V162 MEDIUM 1 counted that it would have hit at 0 of the last 7 code landings, since a notes commit landed before
  each. Main's gate runs at every landing, beside the branch's. This amendment was recorded in the notebook only
  until #393's commit.
- #393 (mishmeret-verifier, 2026-12-14T11:17:45; its review test-audit-build-a-2026-12-14.md, MEDIUM 2): condition
  9's (b) also counts an id passed on main and ABSENT on the branch. Q3's sentence "A rename or a removal shows in
  (a), and in the lane check's rule on fewer test functions" was wrong. It holds for a removal alone, not for a
  removal swapped for a trivial test, which is the very swap Q3 gives for comparing by id.
  - The verifier's probe moved a test file out of pytest's pattern and added a trivial test. That landed through
    `land.land` with no `--because`. The lane check's `--no-renames` diff counted the moved file's tests as removed
    and added again, and passed.
  - The cost, checked: `git rev-list --count --since=2026-11-14 main -- tests/` gives 97. Of those, 3977cd0, effe427
    and 74fcc99 remove a `def test_` name (`git show <c> -- tests/`). Each is a rename or a redesign inside a
    reviewed piece, and each would have needed the reviewer's words: 3 landings in a month.
  - Not measured: an id changed by a `parametrize` value is absent too, which a `def test_` count cannot see. 10 of
    the 97 commits touch a `parametrize` line; whether any changed an id needs both sides collected.
  - Not a reader of the diff, and no second way past the refusal. The rule exists because a mechanical check sees
    what a review misses (CHEAP CHECKS CATCH OTHER THINGS). The words that pass an absent id are the reviewer's,
    given by `--because` as for (a) and the rest of (b). A list of accepted ids in the verifier's verdict would be a
    second path for one job.
- #407 (mishmeret-verifier, 2026-12-14T14:15:32; its verdict #405 on the test audit's B at 7e79be6, the review
  test-audit-build-b-2026-12-14.md): two words change, and no design question.
  - Condition 5: the range is compared by `git patch-id --verbatim`, not `--stable`. `--stable` drops whitespace, and
    in Python whitespace is code.
    - Checked here, git 2.56.1, in a scratch repository: two ranges that differ only in whether `return 2` is
      indented under an `if` give `--stable` 111f099a for both, and `--verbatim` 45728be3 and 45392cda.
    - The verifier ran the fix on a copy: the indentation-only commit is refused, and a clean hand rebase still
      keeps the verdict.
  - Condition 6: `send`'s and `ask`'s subparsers take `allow_abbrev=False`. argparse read `--rol X` as `--role X`,
    and [land-role] reads only `--role` and `--role=`. Every other spelling is now an error, so the bar holds as
    written: forging a verdict takes an interpreter write.
    - Checked in the guard at 7e79be6 (role_guard.py, the BOARD_AS loop): it reads every `--role` and `--role=` and
      refuses if any names another role, so a repeated `--role` is covered.
    - Setting MISHMERET_ROLE in the command is refused by [role-variable] (SETS_AGENT, role_guard.py:185).
