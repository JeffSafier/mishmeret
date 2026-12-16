## The case

THE COST (girsa-operator's #964, relayed as #965; the reviewer's #89 A: right after the check.py -- hole; #88 A: the
reviewer's words alone say yes, no verifier's verdict). land.py's gate beside main (land.py:253, `_gate_beside_main`)
refuses a branch that passes fewer of main's tests, or one that passed on main and is skipped, xfailed, deselected or
not collected on it, unless `--because` carries the reviewer's words. It finds that only after both gates have run,
under the hold. In the first project on 12-16, girsa-builder-3's item removed a filter and its three tests (two
rewritten under new names, one replaced), which girsa-verifier-3 had read and accepted: both gates ran green, main was
held 15 minutes, and the landing was refused - "the branch passes 2330 tests and main 2324; passed on main and
skipped, xfailed, deselected or not collected here (3)" - so it took the reviewer's words and a second landing.

THE RECORD: that refusal is the only one of its kind. Mine: rg over every project's Claude Code transcripts, 7 files
name it. The verifier's (#1048, R1): ~/.claude/projects and ~/.pi, 10 files, each tool result holding the words read -
one real refusal, the first project's session dab4e43d at 2026-12-16T10:36:55Z; the rest source reads, diffs, quotes,
a probe's or a test's output. So the case is one landing, and the cost it shows: a whole held gate run spent on a
fact a collection gives before the hold.

THE CHECK'S OWN COST (#1048 LOW 2; #1047). Measured by the verifier on the first project (a `clone -s --no-checkout`
of its main tree, checked out at its main e6a25401, its six landing files collected with its venv's Python; the
machine about 30% idle): clone 0.3 s, checkout 3.5 s, one collection 14.3 s wall ("2355 tests collected in 9.33s").
girsa-operator's own, in its main tree: 12.57 s real, then 4.47 s at once (warm). Mishmeret's landing set collects
its 397 tests in 0.57 s. With the order of item 2 below: about 18 s before the hold at a first-project landing that
removes nothing (a clone, a checkout, two collections side by side), about 36 s at one that does - the landing role's
wait, not main's held time (the architect's NOTE, #1045), against the 15 minutes #964 held main. Measured again at
the build on both projects, and the figures put here.

## The design

1. THE NAMES BEFORE THE HOLD. For a code landing, land.py collects the landing gate set (`pytest --collect-only`, with
   GATE_SETS["landing"] and GATE_ENV["landing"], under the project's Python, through run_pytest and its record) at the
   branch's head (its worktree), at the branch's merge base with main, and at main's tip (a `git clone -s
   --no-checkout` of the main tree, checked out at each). It runs inside land()'s `try`, after the landing's folder is
   made and before `_held` (#1048 LOW 1): its clone is `<copy>/names`, apart from `<copy>/tip` (the gate beside main)
   and `<copy>/main` (the frozen gate), and the `finally` that removes the folder removes it on a refusal too. Main's
   tip is read without the lock: the gate after reads it again under the hold.
2. THE ORDER (#1048 LOW 2). The head and the base are collected side by side (the head in the worktree, the base in
   the clone). Main's tip is collected only when the base holds an id the head does not: with none, compared() finds
   nothing lost whatever the tip holds, and the tip's checkout and collection are not run.
3. ONE DEFINITION OF "REMOVED" (the architect's (a), #1045): the early check calls compared() (land.py:243). Main's
   side is {id: "passed"} for each id whose value is `collected` at both the base and the tip; the branch's side is the
   head's record whole, so a test deselected at the head (an ini's `-k`) reads as lost, as at the gate (#1048 NOTE 1).
   Its `lost` is then (base & tip) - head. A test only at the tip is main's newer one, which the rebase brings; one
   only at the base is one main removed since: neither is the branch's. A test renamed or moved to another file reads
   as removed, as the gate reads it.
4. REFUSED BEFORE THE HOLD, OR SAID. Any lost and no `--because`: refused before the hold, with the gate's own words
   from one function both call (#1048 NOTE 2) - "... (N): ids - the suite narrowed: restore the tests, or land with the
   reviewer's words". With `--because`: printed, and the landing goes on. None: one line, and it goes on.
5. ONE CLONE (#1048 NOTE 2). The clone and detached checkout `_gate_beside_main` makes become one helper, called by
   both.
6. THE GATE AFTER STAYS. A collection cannot see a skip or xfail decided at run time, so the comparison after both
   gates is unchanged; the early check moves the common case before the hold. It only refuses, never lets through:
   what it misses, the gate reads after the rebase (the architect's (b)).
7. A COLLECTION THAT FAILS DECIDES NOTHING. If any collection exits non-zero or writes no record (an import error at
   the base, a timeout), the check says which and leaves the decision to the gates, as today.
8. THE RECORD READS COLLECTION. pytest_record gains `pytest_collection_finish`: under `--collect-only` alone, each
   collected item is written `collected`; `pytest_deselected` writes `deselected` there as in a run. In a run that runs
   tests it writes nothing more, so the gate's record and compared() read exactly as before.

THE ARCHITECT'S CONDITION (#1045 (b)): a test holds the early check's lost ids a subset of compared()'s lost ids on
the gates' outcomes for the rebased branch, over main's newer test, main's own removal since the base, a rename and
the branch's removal (notes/design/names-check-2026-12-16.md, 4cd6d60).

WHAT IT STILL CANNOT READ: a test the branch keeps by name but empties; a conftest that collects differently at run
time; a skip decided at run time (item 6). The early check reads the branch before its rebase; the gate reads it after.
Main's tip is read without the lock (#1053 NOTE 4): main removing the very test the branch removes, between that read
and the hold, is the one way left for the early check to refuse what the gate lets through - a second landing clears
it; no test.

## The build

- land.py: `_names_before_hold` (items 1-4, 6-7), called in land()'s `try` before `_held`; `collect_names`, one
  collection, the function the tests replace; `_clone_at`, the one clone (the gate beside main's too); `_listed` and
  `_narrowed`, the narrowed suite's words for both (the gate's text unchanged). A stop in the head's collection kills
  the base's (`check.stop_all()`, the gate beside main's pattern; #1053 NOTE 3). The module docstring's `land` names it.
- pytest_record: `pytest_collection_finish` writes `collected` under --collect-only alone.
- The landing tests' fixture replaces `_names_before_hold` (none of the 22 landings there removes a test); the four new
  tests put the real one back (`_names_landing`): 1-3, 6, 10, 11 in
  test_a_test_the_branch_removed_is_refused_before_the_hold; 4, 5, 7, 9 in
  test_the_names_before_the_hold_leave_mains_own_changes_to_main (main's own removal made on the branch too - the case
  where base and head alone would refuse what the gate lets through); 8 in
  test_the_record_reads_a_collection_only_under_collect_only, with a run cut short by `-x` (its unrun test absent, not
  `collected`); the stop in test_a_stop_in_the_names_before_the_hold_kills_the_bases_collection.
- MUTATIONS: notes/names-check/mutations.json, 12 rows on a snapshot - baseline passed, all 12 RED, each on the
  failure meant for it (n1 no check, n2 the check before the `try`, n3 the tip every time, n4 the base alone as main's
  side, n5 a deselected id read as collected, n6 a failed collection deciding, n7 run_pytest's refusal not caught, n8
  the refusal only said, n9 no stop_all - 61.7 s against 20, n10 the words not read, n11 no `collected`, n12
  `collected` in a run too).
- THE CHECK'S COST ON MISHMERET (this branch against main 7f8e6c8): the head and the base, with the clone and its
  checkout, 3.32 s ("401 tests collected in 0.15s", "397 tests collected in 0.91s"); the tip, when needed, 0.39 s more.
  The first project's is the verifier's figure (the case): its tree is the guard's foreign for this role.

## The code round (#1062, NOT YET at ea30025: LOW 1, NIT 1)

- LOW 1: collect() caught run_pytest's Refused alone; any other error (a record unread, an OSError) died with the base's
  thread - the check then said "the head collects every test the base does" - or ended the landing at the head's. It
  now takes any Exception as a failed collection, said with its type, and the gates decide. The test's failure loop
  runs each side: the base at exit 1, a Refused and a ValueError, and the head at a ValueError. Row n13 (only Refused
  caught) beside n7: 13 rows on a new snapshot, baseline passed, all RED.
- NIT 1: the fixture's `noon =` spacing; the landing skill's step 3 lines joined again.

## The review (#1048, READY ONCE REVISED) and where each is met

- LOW 1, the landing's folder left on a refusal before the hold: item 1 (inside the `try`; its own clone name).
- LOW 2, the check's cost: THE CHECK'S OWN COST in the case; item 2's order.
- LOW 3, the texts that give land.py's order of steps: Files (README, the landing skill, land.py's docstring).
- NOTE 1, `deselected` beside `collected`, and two sentences without a test: item 3; tests 5 and 6 below, each a row.
- NOTE 2, one clone and one refusal's words: items 4 and 5.

## Files

- mishmeret/land.py: `_names_before_hold` and its call in land(); the clone helper; the narrowed-suite words in one
  function; the module docstring's `land` paragraph (:20-24) names the check before the hold.
- mishmeret/pytest_record/pytest_record.py: `collected` under --collect-only; its docstring.
- tests/test_guard.py, beside test_land_compares_the_gate_with_mains_test_by_test:
  1. a branch removing a test is refused before the hold (main never held, no gate run);
  2. with --because, said and landed;
  3. a rename refused;
  4. main's newer test not read as removed;
  5. main's own removal since the base not read as the branch's;
  6. a test deselected at the head by an ini's `-k` read as removed;
  7. a collection that fails at the base leaves it to the gates;
  8. the record's `collected` only under --collect-only;
  9. the architect's condition, over the fixtures of 3-5 and the branch's removal;
  10. the landing's folder gone after a refusal before the hold;
  11. the tip not collected when the base holds nothing the head lacks.
- notes/names-check/mutations.json: one row per rule, each RED; its entry in .claude/skills/mutation-drill/manifest.json
  (Board #80 A).
- README.md:85-87, mishmeret/skills/mishmeret-landing/SKILL.md step 3, docs/REFERENCE.md's land.py steps: the check
  before the hold.
