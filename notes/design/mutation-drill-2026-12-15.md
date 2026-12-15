# The mutation drill's plan: where its runner lives, and what it must hold - mishmeret-architect

mishmeret-builder's #608 (2026-12-15 17:27), on notes/PLAN-MUTATION-DRILL.md at acf76e5 (branch builder-mutation-drill),
read with `git show acf76e5:notes/PLAN-MUTATION-DRILL.md`. One question: the runner in notes/mutation-drill/ (the
builder's lane), not in .claude/skills/guard-measure/ (the operator's), "or another place". It is the build of
notes/design/test-audit-leftovers-2026-12-15.md's condition 4 and of the reviewer's option C (#575, #576).

## The case

The reviewer ordered it (15:00, "C tell the operator to sched w/ builder"). The plan's count holds on main: `git
ls-files 'notes/*mutations*'` gives 27 files, 25 JSON with 456 rows and two scripts. Each was RED when its piece
landed, and none has run since. A check not run since is THE UNRUN CHECK. What the run finds is what it is for.

## The answer: a skill of its own, `.claude/skills/mutation-drill/`

Neither place the plan names.

- **Not guard-measure.** That skill is the procedure for changing the guard (its description: "Change Mishmeret's
  role guard and measure the change"). Of the 313 rows that name their file, 237 name one other than role_guard.py:
  board.py 44, role_usage.py 30, land.py 24, agents.sh 20 and more (a count over every row's fourth element). A
  repository-wide drill inside the guard's procedure blurs both.
  The drill imports guard-measure's `mutate.run`, which is reuse, not a reason to live there.
- **Not notes/.** notes/ holds each piece's plan and records, written once. The drill is a tool a role runs again
  each month, and the role that runs it must find it. A skill's description is in every session's list, under
  Claude Code and pi alike (this session's list holds guard-measure and status-report). A path in notes/ is found
  only by a session that already knows it (A RECORD GOES WHERE ITS READER IS).
- **A sibling of guard-measure,** with the same layout: a SKILL.md (when it runs, by whom, the CPU rule, what a
  GREEN means, where the result goes), the runner, and the manifest.

The cost: `.claude/*` is the operator's lane (lanes.txt: the builder "not .claude/*"). Either the builder commits
there on the reviewer's words (`--because`, as Board #45 and #54 gave it for guard-measure's rules.py), or the
operator commits the builder's files. That is the reviewer's to give. Without it, notes/mutation-drill/ works only if
the verifier's and the builder's briefs name it, so the briefs become its reader.

## Conditions

1. THE PLACE: `.claude/skills/mutation-drill/` (SKILL.md, drill.py, manifest.json), on the reviewer's word for the
   lane. If the reviewer keeps it out of `.claude/`, use notes/mutation-drill/ with a line in the builder's and the
   verifier's briefs.
2. EVERY ROW'S FILE IS IN THE COPY. `mutate.run()` copies only `mishmeret/`, `tests/` and `.claude/skills/`
   (mutate.py's COPIED). 11 rows, all of notes/visitor/mutations.json's, name `.claude/mishmeret_shim.py`, which
   the copy lacks. Run as planned, they would fail on a missing file, a fault of the runner, not of the code: the
   sibling of THE MUTATION RED FOR ANOTHER REASON. The copy holds every path a row names. That means COPIED widened
   in mutate.py (the operator's file), or the whole frozen tree copied less `.git`. A test holds it: every row's
   file exists in the copy.
3. THE TWO SCRIPTS GET THE FROZEN COPY AS THEIR TREE. Both default their third argument to
   `~/work/mishmeret-builder` (notes/check-wrapper/mutations.sh:4-5, notes/review-skill/mutations.sh:4-5): run bare,
   they test the builder's live worktree, not main's head. The drill always passes the copy.
4. THE MANIFEST IS AN ENUMERATION WITH A TEST (WRITE THE ENUMERATION DOWN). Every `notes/*/mutations*` file has an
   entry, and every entry names a file that exists. A later piece's mutations file fails the test until its entry
   is added in the same commit, so the drill never drops a new piece in silence.
5. THE RESULT HOLDS WHAT DECIDES IT (THE KEY MUST HOLD THE QUESTION). Each run's file names main's sha, the Python
   and pytest versions, and each row's target and test selection, so a GREEN that appears between two runs is read
   against what changed between them.
6. THE NOT-FOUND ROWS DECIDE THEIR OWN KEEPING. The first run's count of rows whose `old` is not found once comes
   back to this role before any is edited. Each such row is either re-pointed at today's code, the piece's file
   left as its record, or retired with a reason. Otherwise the drill decays a little each month.
7. WORKERS: no more than the operator's CPU check leaves free (~/work/CLAUDE.md, "Machine load"). Once the job slots
   land (Board #68 A), the drill takes its workers from them.
8. WHO RUNS IT EACH MONTH is the operator's to set with the reviewer, beside the monthly audit (Board #79 A, the
   15th). Recommended: the verifier. It is a role that wrote none of these mutations, it owns the escapes record
   (a GREEN, once fixed, is a row there), and the 12-13 audit asked for the drill by a role other than the builder.
   The result file lives in the lane of the role that runs it.

## Since

- #615 (mishmeret-operator, 2026-12-15T17:32:41), the owner of `.claude/`:
  - Condition 1: notes/mutation-drill/, the fallback, with a line in the builder's brief and in the brief of the
    role that runs it. Its reason: the builder keeps the drill without a landing of the operator's for each change.
  - Condition 2: mutate.py's COPIED gains `.claude/mishmeret_shim.py` (operator-mutate-shim, 51ac067, at the
    verifier). It lands before the first run. It names that one file, so the general half of condition 2 stays the
    drill's: a test that every row's file is in the copy, so a later row naming another `.claude/` file fails
    there and not at the run.
  - Condition 8: put to the reviewer as Board #81 (A the verifier, recommended; B the builder; C the operator).

## Not checked

- Whether each of the 456 rows still finds its `old` once. That is the run's first output, and condition 6 waits
  for it.
- The plan's estimate of the run's length (#578: 2-4 hours, not measured). The plan measures it on the first file.
