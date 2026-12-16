## The case

THE COST (girsa-operator's #964, relayed as #965; the reviewer's #89 A: right after the check.py -- hole; #88 A: the
reviewer's words alone say yes, no verifier's verdict). land.py's gate beside main (land.py:253, `_gate_beside_main`)
refuses a branch that passes fewer of main's tests, or one that passed on main and is skipped, xfailed, deselected or
not collected on it, unless `--because` carries the reviewer's words. It finds that only after both gates have run,
under the hold. In the first project on 12-16, girsa-builder-3's item removed a filter and its three tests (two
rewritten under new names, one replaced), which girsa-verifier-3 had read and accepted: both gates ran green, main was
held 15 minutes, and the landing was refused - "the branch passes 2330 tests and main 2324; passed on main and
skipped, xfailed, deselected or not collected here (3)" - so it took the reviewer's words and a second landing.

THE RECORD (rg over every project's Claude Code transcripts for land.py's refusal text): that refusal is the only
one of its kind, named in 7 transcript files. So the case is one landing, and the cost it shows: a whole held gate
run spent on a fact a collection gives in seconds. Mishmeret's landing gate set (`tests/`) collects its 397 tests in
0.57 s; the first project's six files are unmeasured here (its tree is the guard's foreign).

## The design

1. THE NAMES BEFORE THE HOLD. For a code landing, before the hold is taken, land.py collects the landing gate set
   (`pytest --collect-only` with GATE_SETS["landing"] and GATE_ENV["landing"], under the project's Python, through
   run_pytest and its record) three times: at the branch's head (its worktree), and at main's tip and at the branch's
   merge base with it (a `git clone -s --no-checkout` of the main tree in the landing's temporary folder, checked out
   at each). The tests the branch removed are those collected at both the base and the tip and not collected at the
   head: (base & tip) - head. Collected at the tip alone is main's newer test, which the rebase brings; collected at
   the base alone is one main removed since. A test renamed, moved to another file, or deselected by an ini's `-k`
   reads as removed, as the gate beside main reads it.
2. REFUSED IN SECONDS, OR SAID. Any removed and no `--because`: refused before the hold, the same words as the gate
   beside main ("the suite narrowed: restore the tests, or land with the reviewer's words"), naming up to ten ids and
   the count. With `--because`: printed, and the landing goes on. None: one line, and the landing goes on.
3. THE GATE AFTER STAYS. A collection cannot see a test skipped or xfailed at run time (the review of #965's note), so
   the comparison after both gates is unchanged; the early check only moves the common case before the hold.
4. A COLLECTION THAT FAILS DECIDES NOTHING. If any of the three collections exits non-zero (an import error at the
   base, a timeout), the check says which and leaves the decision to the gates, as today. It never refuses on its own
   failure, and never lets through what the gates would refuse.
5. THE RECORD READS COLLECTION. pytest_record gains `pytest_collection_finish`: under `--collect-only` alone, each
   collected item is written as `collected`. In a run that runs tests it writes nothing more, so the gate's record
   and `compared()` read exactly as before (a collected test that never ran is still absent there).

WHAT IT STILL CANNOT READ: a test the branch keeps by name but empties; a conftest that collects differently at run
time; a skip decided at run time (item 3). The early check reads the branch before its rebase; the gate reads it after.

## Files

- mishmeret/land.py: the names check before the hold (`_names_before_hold`), called from land() for a code landing;
  its docstring.
- mishmeret/pytest_record/pytest_record.py: `collected` under --collect-only.
- tests/test_guard.py, beside test_land_compares_the_gate_with_mains_test_by_test: a branch removing a test refused
  before the hold (main never held, no gate run); with --because, landed; a rename refused; main's newer test not read as
  removed; a collection that fails at the base leaves it to the gates; the record's `collected` only under
  --collect-only.
- notes/names-check/mutations.json: one row per rule, each RED; its entry in .claude/skills/mutation-drill/manifest.json
  (Board #80 A).
- docs/REFERENCE.md: land.py's steps name the check.
