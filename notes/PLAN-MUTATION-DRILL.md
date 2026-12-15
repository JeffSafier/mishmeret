# The mutation drill: every stored mutation again on main's head, kept (#576, #587)

The reviewer's word through mishmeret-operator (#576, 2026-12-15 15:00): every stored mutation is run again on one
head of main. #587: kept as a DRILL (notes/design/test-audit-leftovers-2026-12-15.md section 4, condition 4). Its
turn (#581, #584): beside the Norm fix's check. Branch: its own, from main, after the Norm fix's build.

## The case

`git ls-files 'notes/*mutations*'`: 27 files - 25 JSON (`[name, old, new, file?]` rows, run by
.claude/skills/guard-measure/mutate.py) and two scripts (notes/check-wrapper/mutations.sh,
notes/review-skill/mutations.sh), each from a landed piece, each RED when it landed. Nothing has run them since. A
row now GREEN is a test that no longer sees its rule. A JSON file records neither its default target (mutate.py's
FILE) nor the tests its piece ran it with: each piece gave them on the command line, in its plan or log.

## The build

1. A MANIFEST, `notes/mutation-drill/manifest.json`, one entry per JSON file: its default target and its pytest
   selection, each copied from the piece's own record (the plan or log line that ran mutate.py, named in the entry).
   Where a piece recorded none, the test files that name the target, marked `derived`. A wider selection can turn
   no RED into GREEN; it costs time only.
2. THE RUNNER, `notes/mutation-drill/drill.py`: on a frozen copy of main's head (`git archive`, never a tree being
   edited), every JSON row through mutate.py's own `run()` (imported, not copied), each file's selection run once
   unmutated first; the two scripts run as they are, their `rc=` lines read (1 RED, 0 GREEN, `NOT APPLIED` not
   found, else EXIT). N workers (default 3), each its own scratch; the CPU check is the operator's rule, before it.
   A row whose `old` is not found exactly once is listed apart, not run.
3. THE RESULT, `notes/mutation-drill/runs/<date>-<main's short sha>.json`, committed: each row's file, name and
   result. The run compares itself with the newest earlier result and prints: rows run, RED, GREEN (file and row),
   not found (apart), EXIT, faults; then what changed since the last run (newly GREEN, newly not found, rows added
   or gone).
4. THE REPORT to mishmeret-architect and mishmeret-operator, those counts copied from the output. A GREEN is a
   finding; once fixed, a row of notes/reviews/ESCAPES.md (the verifier's record, condition 1).

## The tests (tests/test_mutation_drill.py)

A placeholder tree with one rule and its test: a RED row, a GREEN row, a row whose `old` is not found, a script row;
the result file's rows; the comparison with an earlier result (a newly GREEN row named). Each shown red with its rule
taken out.

## The design's conditions (mishmeret-architect's #611, #619; notes/design/mutation-drill-2026-12-15.md, cc83b19)

TO BE MET AT THE BUILD, the plan above read with them:
1. The place: Board #80 (the reviewer's): a skill, .claude/skills/mutation-drill/, or notes/mutation-drill/ with a
   line in the builder's brief and the runner's (the operator's #616 keeps notes/ until the answer).
2. AMENDED (#619): the copy holds what each row's tests read - `.claude/` whole (the verifier's fix to mutate.py,
   the operator's, 51ac067 at the verifier, #614) or the frozen tree less `.git`. Its test: each file's selection
   passes its baseline in the drill's copy. The visitor rows' selection is `-k "not demo"` (the demo test needs a
   clone with an origin), in the manifest. AND (#630): a GREEN made by the drill's own selection is no finding -
   the manifest marks a row whose catching test needs a clone; it runs on a `git clone -s` of the frozen head (the
   verifier ran the demo there: 10 passed), or is listed apart as "not run here", never counted GREEN (v12, v13).
3. The two scripts always get the frozen copy as TREE: bare, they default to the builder's live worktree.
4. The manifest is an enumeration with a test: every notes/*/mutations* file has an entry, every entry's file exists.
5. Each result names main's sha, the Python and pytest versions, and each row's target and selection.
6. A not-found row is RE-POINTED when its rule still exists (by the rule's text today, found once, expected RED), or
   RETIRED with its reason when the rule was removed or another row takes it out. Both in the drill's own data; the
   piece's file stays as its record. The list, each with its reason, goes to the architect with the first report.
   Known now (the operator's #622, mutate.py at c6c9d90, `tests/test_visitor.py -k "not demo"`): BASELINE passed;
   RED v5 v7 v9 v11 v14 v15 v17 v18; GREEN v10 v12 v13 (v12, v13 demo rows, their test left out); NOT FOUND ONCE
   v1-v4 v6 v8 v16. To read at the build. v10 RED since the operator's b30393f (#630).
7. Workers under the CPU check, then the job slots.
8. Who runs it each month: Board #81 (the reviewer's).

## Asked

- The runner in `notes/mutation-drill/` (the builder's lane), not in .claude/skills/guard-measure/ (the operator's):
  it is Mishmeret's own drill, not shipped. The verifier's or the architect's word if another place is meant.
- Its length is measured on the first file and sent before the rest (#578: 2-4 hours, not measured).
