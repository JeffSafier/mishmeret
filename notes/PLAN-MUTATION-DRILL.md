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

## Asked

- The runner in `notes/mutation-drill/` (the builder's lane), not in .claude/skills/guard-measure/ (the operator's):
  it is Mishmeret's own drill, not shipped. The verifier's or the architect's word if another place is meant.
- Its length is measured on the first file and sent before the rest (#578: 2-4 hours, not measured).
