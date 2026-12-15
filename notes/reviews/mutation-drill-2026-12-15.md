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

## Scratch

`<scratch>/mw/`: c/ and m/ (clones of 14b3cd4), m2/ (main's mutate.py), at-*/ (the pairs), bases2.out, mrows.out.
`<scratch>/md/`: frozen/ (a0be26e), f2/ (195ee01), dclone/ (the probes, restored), bases.py and bases.out,
drows.py and drows.out, case.out, runs/, v3.out, vall.out.
