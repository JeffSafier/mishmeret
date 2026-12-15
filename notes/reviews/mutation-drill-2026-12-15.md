# The mutation drill's build (#651, #655), checked once at 195ee01: NOT YET

Branch builder-mutation-drill, head 195ee0182525b2426e06234375a86a5df4444a23, on main 943c99a (the Norm fix's
landing). The plan, notes/PLAN-MUTATION-DRILL.md, reached this role with the build. Its design review was the
architect's conditions 1-8 (notes/design/mutation-drill-2026-12-15.md; #611, #619, #630); this role gave no plan
review, so the case is read here first. Every run is in `<scratch>/md/` (Scratch, below).

## The case

- `git ls-tree -r --name-only 943c99a`, the notes/ paths holding "mutations": 28 files, 26 JSON with 531 rows. The
  two scripts hold 21 `run` lines (`grep -c '^run '`: 10 and 11). The plan's 456 rows held at 16e85ed. The wrapper
  hole added 57 and the Norm fix 18 (NIT 1).
- The case occurs: nothing re-runs these rows, and the reviewer ordered the drill (#576).
- One file has recorded results: notes/visitor/mutations.json, from the operator's #622 at c6c9d90 with
  `tests/test_visitor.py -k "not demo"`, and v10 RED since b30393f (#630). Re-run here through 195ee01's mutate.py
  with that selection (vall.out): BASELINE passed; RED v5 v7 v9 v10 v11 v14 v15 v17 v18; GREEN v12 v13 (the demo's
  rows); NOT FOUND ONCE v1-v4 v6 v8 v16. That is the record.

## HIGH 1: the drill gives none of the visitor file's nine REDs, and never runs a third of all rows

The drill at 195ee01 on six files (`drill.py FROZEN RUNS SCRATCH --workers 3 --only` the Norm fix, watch-ring,
binary-f, visitor and both scripts; case.out): "rows 69: RED 51, GREEN 3, apart 15, EXIT 0, faults 0", in 696 s. The
51 RED are the Norm fix's 18, watch-ring's and binary-f's 12, and the scripts' 21. The visitor file's nine REDs:
- GREEN v14, v17 and v18. Their targets, role_sessions.py and pi_start.py, get derived selections (test_pi_piece.py,
  test_sessions.py, and for pi_start.py test_setup_project.py) without tests/test_visitor.py, the test that catches
  them. With the recorded selection, the same mutate.py gives RED on all three (v3.out). Condition 2 (#630): a GREEN
  made by the drill's own selection is no finding and is never counted GREEN.
- APART v5 v7 v9 v10 v11 v15: "its selection fails unmutated (exit 1): ... FileNotFoundError".

Across the manifest, each of the 25 distinct selections at a0be26e ran unmutated through mutate.run() with `-q -x`,
as drill.py runs them (bases.py, 3 workers; bases.out): 16 pass and 9 fail. Each of the 9 holds
tests/test_own_project.py, which reads notes/BRIEF-mishmeret-builder.md (:48) and the root agents.sh (:124), or
tests/test_readme_counts.py, which reads README.md. mutate.py copies only mishmeret/, tests/ and .claude/. Those
selections' rows are 176 of the 511 the drill would run:
- the shim's 24, land.py's 32 and config.py's 11;
- role_usage.py's 30, board.py's 44 and agents.sh's 20;
- agents-morning.sh's 8, finish_hook.py's 5 and test_readme_counts.py's 2.

The cause: the plan's build step 1 copies each selection "from the piece's own record". Only where a piece recorded
none are the tests that name the target used, marked derived. The build derived every selection but two (downloads,
the Norm fix), the visitor's included, though its selection is on record (the operator's #622, quoted in the
drill's own plan at :56).
Condition 2 (#619) asks for a test that each file's selection passes its baseline in the drill's copy, and none
exists. The build's trial, watch-ring and binary-f, took two files whose selections pass.

If never fixed: each monthly run lists a third of the rows apart, and calls GREEN rows whose test is sound. A GREEN
is then read as noise, and a real one is lost among them.

To re-check at the round: the drill on the visitor file gives its nine REDs, and a test shows every selection
passing unmutated in the drill's copy.

## LOW 1: a row whose file is not in the copy stops the whole run

A probe on a clone of a0be26e put in a row on the root agents.sh, with a selection that does not read it
(tests/test_term.py). drill.py exits 1 with a traceback from mutate.py:36 (FileNotFoundError) and writes no RUNS
file. The same row with a selection that reads agents.sh (tests/test_own_project.py) is listed apart. The
enumeration test in tests/test_mutation_drill.py passed with both rows in the manifest. Condition 2's general half
(#615: a test that every row's file is in the copy, so a later row fails there, not at the run) is not built. If never
fixed: a later piece's row on a root file or a notes/ file ends an hours-long monthly run with nothing written.

## LOW 2: the enumeration test passes when git does not run

test_the_manifest_names_every_stored_mutations_file reads `git ls-files`' stdout, never its exit status. On a `git
archive` copy of a0be26e with the visitor entry taken out: 1 passed. On the clone with the same change: failed,
`{'notes/visitor/mutations.json'}`. If never fixed: in a copy without .git (mutate.py's copies, a git archive),
condition 4's test passes on an empty list.

## NOTE 1: condition 1's line in the briefs

`git grep -n -i drill 195ee01 -- 'notes/BRIEF-*.md'`: none. Where the drill lives (Board #80) and who runs it (#81)
are open on the reviewer; the lines follow the answers. SETTLED (#672): Board #80 A puts the drill in
`.claude/skills/mutation-drill/` (the builder commits with `--because "Board #80 A"`); #81 A gives the monthly run
to this role, on the operator's REQUEST on the 15th. The three briefs' lines landed in 78d5425.

## NIT 1: the plan's counts

PLAN-MUTATION-DRILL.md:9 says "27 files - 25 JSON", and :83 says "456 rows about 3-4 hours". At 943c99a there are
28 files, 26 of them JSON, with 531 rows.

## What passed

- `git range-diff d9659a5..a0be26e 943c99a..195ee01`: the plan's four commits and a0be26e, five `=`. 195ee01 adds the
  Norm fix's manifest entry and the plan's BUILT line.
- tests/test_mutation_drill.py on a clone of a0be26e: 2 passed. The suite on 195ee01: 387 passed ("The suite").
- The drill's own rows d1-d10, each on a `git clone -s` of a0be26e (notes/ whole), with tests/test_mutation_drill.py
  (drows.py): BASELINE passed, 10 RED.
- The scripts run with the frozen clone as TREE (condition 3), and each copies TREE before mutating
  (`cp -c -R "$TREE" "$S/copy"`, mutations.sh:7), so the frozen copy is left as it was. All 21 RED.
- The Norm fix's 18 rows through the drill, with their recorded selection: 18 RED.
- Condition 5: the result file names main, Python 3.15.2, pytest 9.2.0, and each row's target and selection
  (runs/2026-12-15-195ee01.json).

## The suite

On f2 (a `git clone -s` of 195ee01), as the builder's brief runs it (`pytest tests/ -q`): 387 passed, 4 warnings
in 297.83s (suite.out). The warnings are test_shipped_skills.py:133's "re-read the shipped skill" for push-and-pin,
review, sessions and status-report (role_guard.py, agents.sh, board.py and pi_guard.ts changed after them). The
drill touches none of those files.

## operator-mutate-whole (#661) at 14b3cd4: READY TO LAND

The operator's branch, head 14b3cd494ba5daed741527a23a25c5ae4ab3ec06, one commit on main 9a150a8. It applies
condition 2 as settled (8f334da) on HIGH 1: mutate.run() copies TREE whole, less .git, .pins/ and .venv/ and any
scratch folder inside TREE. All runs are in `<scratch>/mw/`.
- tests/test_guard_measure.py on a `git clone -s` of 14b3cd4: 3 passed. With main's mutate.py in that clone: 1
  failed (BASELINE EXIT 1, FileNotFoundError), as the operator says.
- Mutations, through the branch's mutate.py on its own test (mrows.out): w1 (nothing left out), w2 (.venv copied)
  and w3 (the scratch inside the tree copied) RED; w4 GREEN (NOTE 1).
- THE CASE: the 25 selections run unmutated through the branch's mutate.run() on f2 (195ee01), `-q -x` as drill.py
  runs them (bases2.out): 24 pass, eight of them among this review's nine. The ninth, config.py's selection (its
  11 rows), fails: `test_every_shipped_skill_names_the_config_parts_it_needs_and_is_linked_only_where_they_are`,
  "a link already right is not written again" (NOTE 2).
- The copy costs 0.06 s a row against 0.02 s for the three folders (361 files against 139). The main clone's five
  symlinks, all under .claude/skills/, are untracked, and none dangles. The old copy took .claude/ whole too.
- `git merge-tree --write-tree main 14b3cd4`: rc 0.
- The operator's questions:
  - Leaving out .pins/ and .venv/ is right. Neither is tracked, a frozen clone holds neither, and the old copy never
    held them.
  - LOW 1 needs nothing in mutate.py. A row on a file missing from TREE never reaches run(): the drill counts `old`
    in FROZEN and lists the row apart. A stored row cannot name an untracked folder's file.

NOTE 1. w4: leaving the three names out at every depth, not at the top alone, is GREEN. No test holds that rule,
and a nested folder named .venv is unlikely.

NOTE 2, for the builder's round: an order dependence already on main, since 67aa5cc (12-08). It is not the copy's:
- tests/test_setup_project.py:126's test loads setup_project.py from a temporary checkout (:197). That module puts
  its own folder first on sys.path and imports link_skills from there.
- In a run where nothing imported the real link_skills first, test_shipped_skills.py's link test then gets the
  temporary module. Its SKILLS path is wrong, the link is rewritten, and the inode changes.
- The pair `pytest tests/test_setup_project.py tests/test_shipped_skills.py::<that test>` fails on clones of
  d9659a5, 943c99a and 195ee01 alike. Each of the other nine files in config.py's selection, paired with it, passes.
- The full suite hides it by its order.
- If never fixed: config.py's 11 rows stay apart in every drill run.

## The round (#686) at 6bcfbde: READY TO LAND

builder-mutation-drill, head 6bcfbdea5d39fc562b0f7894d8eacbefab2f7bb6, on main 43c2b5c. `git range-diff
943c99a..195ee01 43c2b5c..a01fdfa`: six `=`. Then 344c8df (the round), 5712771 (NOTE 2), bb3b738 (the skill's
folder, Board #80 A, with `--because`), 6bcfbde (the plan). All runs are in `<scratch>/rd/`, on a `git clone -s` of
6bcfbde (frozen/), one step at a time after the CPU check (round.sh).
- HIGH 1, the case:
  - The drill on the visitor file (case.out): the nine REDs as recorded, v5 v7 v9 v10 v11 v14 v15 v17 v18, under the
    recorded selection `tests/test_visitor.py -k "not demo"`; 0 GREEN; v1-v4 v6 v8 v16 not found and v12 v13 not run
    here.
  - A probe on a second copy (frozen2/) gave v14 its 195ee01 derived selection (test_pi_piece.py, test_sessions.py).
    It is listed "seen only by the whole suite or a clone", RED, "only the whole suite sees it". So a narrow selection
    now reads as a selection to widen, not as a finding.
  - "rows 19: RED 10, GREEN 0, apart 9", 928 s.
- HIGH 1, the baselines: `drill.py ... --baselines` over the whole manifest: "selections 29 (the whole suite and the
  clone's among them), red 0", 1,380 s. Config.py's selection passes with NOTE 2's fix.
- NOTE 2: `pytest tests/test_setup_project.py tests/test_shipped_skills.py::<the link test>`: 5 passed (rc 1 before).
- LOW 1 (a row's fault): guarded() makes an exception FAULT and the run goes on; the test's row a8 holds it. LOW 2:
  on a `git archive` copy, the manifest test fails, rc 128 named.
- Mutations: the drill's 19 rows (d1-d10, d12-d20) through the frozen clone's mutate.py (4529a28) with
  tests/test_mutation_drill.py (drows.out): BASELINE passed, 19 RED.
- tests/test_mutation_drill.py, test_guard_measure.py and test_setup_project.py: 9 passed. The suite on frozen/: 387
  passed. `git merge-tree --write-tree main 6bcfbde`: rc 0.

LOW 1 (round). The two scripts run without the time limit. drill.py's docstring says "Every pytest run has LIMIT",
but `run_script` calls `subprocess.run(["bash", <script>, ...])` with no timeout, and the scripts' own pytest calls
have none. If never fixed: one of their 21 rows whose mutation makes a test loop holds the monthly run forever.

LOW 2 (round). The results are committed outside the runner's lane. SKILL.md step 4 keeps them in
notes/mutation-drill/runs/, committed. By Board #81 A this role runs the drill, and .claude/lanes.txt gives
mishmeret-verifier only `notes/reviews/*`, its state and its log. The design's condition 8 says the result file lives
in the lane of the role that runs it. If never fixed: the first monthly result is refused at commit (OUTSIDE THE
LANE), or lands by a `--because` each month. Either SKILL.md names a folder in the runner's lane, or lanes.txt gains
the row (the operator's file).

NOTE 1 (round). A GREEN's re-run on the whole suite stops at its first failing test (`-x`), so a flaky test reads as
"only the whole suite sees it". The listing names the test, and widening the selection on it shows the truth at the
next run.

## operator-drill-lane (#701) at ebbfe79: READY TO LAND, withdrawn

WITHDRAWN by the operator's #702 (2026-12-15 22:10:49), read after this verdict was sent (#704): on the architect's
#700, no lane widens; the drill's SKILL.md will name notes/reviews/mutation-drill/, already this role's lane, as its
own REQUEST. ebbfe79 does not land. The check below stands for that head as run. LOW 3 holds in either folder:
lane_check scans every committed file's added lines.

The round's LOW 2, answered by its second option: .claude/lanes.txt gains `mishmeret-verifier may
notes/mutation-drill/runs/*`. Head ebbfe79ae650dc5c8606f06a52078b9471ecebd8, one commit on 8218d3b. Checked on a
`git clone -s` (`<scratch>/ln/`).
- tests/test_own_project.py: 11 passed. Only it and .claude/lane_check.py read lanes.txt (grep over tests/ and
  .claude/), so the suite was not run.
- Mutations (mutate.py, the same selection): BASELINE passed; l1, the row taken out, RED ("assert 1 == 0"); l2, the
  row widened to `notes/mutation-drill/*`, RED (the README staged passes).
- lane_check.lane() on the row: runs/<date>.json and runs/x/y.json the verifier's; manifest.json and mutations.json
  not. A subfolder of runs/ is the verifier's too, as the operator says.
- `git merge-tree --write-tree main ebbfe79`: rc 0.

LOW 3 (round), found here and missed at the round's check. Under this row the verifier's result is refused anyway.
Staged on a probe clone at ebbfe79, the round's own result (`<scratch>/rd/runs/2026-12-15-6bcfbde.json`) gave
`lane_check.py mishmeret-verifier` rc 1: "1 added line carries a personal address, a roster name or this machine's
home folder". That line is row v5's `line`, the first failing line of its test (drill.py:146, `said[:200]`). It
holds the venv's absolute path and pytest's temporary folder, named for the login. If never fixed: each month's
result is committed only after a hand edit, or not at all, and the next month has nothing to compare against. A fix:
drill.py writes `line` with the home folder as `~` and the temporary folder as a placeholder. The builder's.

## operator-drill-folder (#717) at 487c836: READY TO LAND

The round's LOW 2, the architect's way (#700, #702): the monthly results go to notes/reviews/mutation-drill/, already
this role's lane; no lane changes. Head 487c8369cf2643ea7270df2e5067ff559d16f170, two commits on f1e08c9: SKILL.md
step 4 and the plan's THE RESULT, one line each. Checked on a `git clone -s` (`<scratch>/df/`).
- `git grep 'mutation-drill/runs'` at the head: what is left is the record (logs, the design notebook, this review)
  and the plan's follow-up section. Nothing in .claude/skills/mutation-drill/ or tests/.
- drill.py takes the folder as RUNS and reads "the last" as the newest `*.json` there (drill.py:231-236). A folder of
  results alone suits it.
- lane_check.lane() on the current lanes.txt: `notes/reviews/mutation-drill/2027-01-15-abcdef0.json` is
  mishmeret-verifier's.
- tests/test_mutation_drill.py: 2 passed. Both changed lines are within 120; the one longer line, SKILL.md:3, is the
  frontmatter's description, unchanged. `git merge-tree --write-tree main 487c836`: rc 0.

NOTE 1. Step 4 names `<runs>` and the folder apart. The comparison reads `<runs>` alone, so it finds last month's
result only when `<runs>` is a copy of notes/reviews/mutation-drill/ (the frozen clone's has it, committed). This was
so with runs/ too. For the monthly run: `<runs>` is `<scratch>/frozen/notes/reviews/mutation-drill`, and the new
file is copied to this role's worktree to commit.

NIT 1. The plan's "At READY TO LAND (#697), left for a follow-up" still lists LOW 2 as open, naming runs/.

LOW 3 still blocks a result's commit in this folder: notes/reviews/* passes the lane rule, but every added line is
scanned all the same.

## The follow-up (#735) at 339edc3: its findings taken in the round below

builder-drill-followup, head 339edc30738592fefd64cabc904dd8b5b9ea1581, two commits on main 9b0e65c: the round's
LOW 1 and LOW 3, the second the architect's way (#707, #708). Checked on `git clone -s` copies (`<scratch>/fu/`).
- LOW 3, the case run (`drill.py ... --workers 3 --only` the visitor file and both scripts): "rows 39: RED 30, GREEN
  0, apart 9, EXIT 0, faults 0, timeouts 0", 519 s. The result staged in a clone at 339edc3 under
  notes/reviews/mutation-drill/: `lane_check.py mishmeret-verifier` rc 0, PASS. Scanned with the main clone's roster
  (forbidden() from this worktree): 0 of its 428 lines carry a name, an address or the home folder. The visitor
  REDs' lines are node ids; the script rows' are empty; said.txt holds the home folder.
- LOW 1: the two scripts run whole in 69.5 s and 31.0 s under load (10 and 11 rows, each rc=1), against
  SCRIPT_LIMIT's 3,600 s. The builder's "not measured" is measured here.
- The 26 stored rows (d1-d10, d12-d27) through mutate.py, `tests/test_mutation_drill.py -k runs_each_row -q -x`:
  BASELINE passed, 26 RED (477 s).
- `git merge-tree --write-tree main 339edc3`: rc 0.

LOW 1 (follow-up). A script row's words are not held out of the result. Probe x1 (`line=said or rest.strip()`) is
GREEN: the test's script prints nothing after `rc=1`. The real check-wrapper script prints the row's FAILED lines and
first `E ` line there (notes/check-wrapper/mutations.sh:14), and 5 of the 21 script rows' words in this run carry the
home folder or the login. If never fixed: a change that puts them back passes every test, and the monthly result is
refused at its commit. A fix: the test's script prints the home folder after `rc=1`, and the scan covers it.

LOW 2 (follow-up). The failing test's choice is not held. Probe x2 (failed_node takes the first test case, failing or
not) is GREEN: the test's failing test is always its report's first case. With `-x`, a real report lists every
passing test before the failing one, so the row would name a test that passed. A fix: a passing test before the
failing one in the test's file.

## The round (#772) at 7ce4e48: READY TO LAND

builder-drill-followup, head 7ce4e4849961f5e570462ec5e7a39de1cea9af2e: one code commit after 339edc3 (and its state,
2f48846). Only tests/test_mutation_drill.py and notes changed: drill.py is as at 339edc3, so the case above stands.
- LOW 1 (follow-up): the test's script prints `$HOME` after `rc=1`; LOW 2: a passing test_e before the failing
  test_f. My x1 and x2 as rows d28, d29.
- The 28 rows (d1-d10, d12-d29) through mutate.py, `-k runs_each_row -q -x`, on `<scratch>/fu2/frozen`: BASELINE
  passed, 28 RED (480 s). d28: the written result's line carries the home folder; d29: `('RED', 'tests/test_m.py::
  test_e')`.
- The suite: 388 passed at 339edc3 (397 s, after #769); tests/test_mutation_drill.py at 7ce4e48, 2 passed, the one
  test file changed. The builder's own serial run at 7ce4e48 (#779): 388 passed.

LOW 3 of the round (#704) is fixed here. It passed the round's check (#697): its ESCAPES row is written.

Landed 854dcd7..6f4c55b as checked: `git range-diff` of the four commits, each `=`.

## Scratch

`<scratch>/fu2/`: frozen/ and t/ (7ce4e48), mut.out, t.out.
`<scratch>/fu/`: frozen/ (339edc3), round.sh (stopped before its suite step by #766), mut.out, probe.json,
probe.out, script-*.out, case.out, runs/, cscr/said.txt (private: the failures' words).
`<scratch>/df/`: c/ (487c836), t.out.
`<scratch>/rd/`: frozen/ and frozen2/ (6bcfbde; frozen2's probe uncommitted), round.sh, drows.out, case.out,
baselines.out, suite.out, runs/.
`<scratch>/mw/`: c/ and m/ (clones of 14b3cd4), m2/ (main's mutate.py), at-*/ (the pairs), bases2.out, mrows.out.
`<scratch>/md/`: frozen/ (a0be26e), f2/ (195ee01), dclone/ (the probes, restored), bases.py and bases.out,
drows.py and drows.out, case.out, runs/, v3.out, vall.out.
