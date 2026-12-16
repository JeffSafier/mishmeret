# The names check before the hold, its plan (#1042; girsa-operator's #964, #965; Board #89 A): READY ONCE REVISED

notes/PLAN-NAMES-CHECK.md at 30504da844ae on builder-names-check (one commit on main 7f8e6c8, changing only the plan
and the builder's state, `git diff --numstat`; land.py there equals main's, `cmp` rc 0). This role's read below was written before any answer of the
architect's was read. Every run is in `<scratch>/nc/`.

## The case, re-run (R1)

- The reviewer's word: Board #89, answered A ("Right after the check.py -- hole"), 18:12:28; #88 A (the reviewer's
  words alone let a removal through), 18:12:06.
- The record: `rg -l -F "the suite narrowed: restore the tests"` over ~/.claude/projects and ~/.pi: 10 files today
  (the plan's 7, before this review and the plan's own messages). refusals.py reads each tool result that holds the
  words and "refused": one is a real refusal by land.py - the first project's session dab4e43d, 2026-12-16T10:36:55Z,
  "the branch passes 2330 tests and main 2324; ... (3)". The rest are reads of land.py's source or a diff, quotes in
  messages, and two outputs in a Mishmeret session of 12-14 (f408bce1) naming 2 and 2, (1) - a probe's or a test's,
  not a landing on main. So the case occurs once, as the plan says; its cost one held gate run.

## The design read

- WHERE IT RUNS. land() makes the landing's folder (`copy = tempfile.mkdtemp(...)`) just before `try: return
  _held(...)`, and removes it in that try's `finally`. The plan's clone goes "in the landing's temporary folder", and
  the check runs "before the hold": placed between the mkdtemp and the try, its refusal skips the rmtree. LOW 1.
- THE FOLDER'S NAME. `_gate_beside_main` clones into `<copy>/tip` and `_frozen_gate` copies into `<copy>/main`; a
  clone of the same name before them would make git's clone fail later, under the hold. Name it apart, or make the one
  clone before the hold and check it out at the tip for main's gate (NOTE 2).
- THE RECORD. pytest_record writes `deselected` for an item an ini's `-k` drops (`pytest_deselected`), under
  `--collect-only` too. So "collected at the head" must be the ids whose value is `collected`, not the record's keys;
  read as keys, a test deselected at the head reads as kept, against the plan's own "deselected by an ini's `-k` reads
  as removed". NOTE 1.
- THE TWO QUESTIONS the plan would put to the architect, this role's view (the architect's answer folded in after):
  (a) three sets, base, tip and head - two (base and head) would refuse a branch for a test main itself removed since
  the base. But the tip is needed only when base - head is not empty: collect the base and the head, and the tip only
  then; in the common case (nothing removed) the tip's checkout and collection are not run. (b) Reading the branch
  before its rebase is enough: the gate beside main reads it after, unchanged (item 3).
- It never lets through what the gates would refuse (item 3 keeps the gate after), and never refuses on its own
  failure (item 4) - both by construction.

## The measure (R6) - LOW 2

The plan's figure is one collection of Mishmeret's set ("397 tests in 0.57 s"); the check is a clone, two checkouts
and three collections, and the first project's is "unmeasured here". gtime.sh, the plan's steps on the first project
(its main tree read, never written; a `clone -s --no-checkout` in scratch, checked out at its main e6a25401, its six
landing files collected with its own venv's Python, `-q -p no:cacheprovider`), on this machine at about 30% idle:
clone 0.3 s, checkout 3.5 s, collection 14.3 s wall ("2355 tests collected in 9.33s"). So the plan as written costs
the first project about 50 s before the hold at every code landing (two checkouts, three collections), refused or
not - small beside a 15-minute held gate, but not "in seconds". The plan should carry the measure and its choice:
the three run one after another or, as the gate beside main does, in parallel; and (a)'s two-then-three.

## Findings

LOW 1. The landing folder is removed only in the `finally` after `_held` (land.py, `land`); a refusal before the hold
from a clone made in it is not. Run the check inside that try, or give it a folder of its own removed on every exit.
If never fixed: each refusal before the hold leaves a checked-out clone in the temporary folder - in the first
project, 10,146 files.

LOW 2. The measure, above: the whole check, timed on both projects, in the plan; its order (parallel, two then
three) chosen on it. If never fixed: every code landing in the first project waits about 50 s more, uncounted.

LOW 3 (R64). Two texts give land.py's order of steps and are not in the plan's Files: README.md:85-87 ("main is held,
the branch is rebased, the gate runs beside main's ...") and the shipped landing skill,
mishmeret/skills/mishmeret-landing/SKILL.md:24-30 ("The script takes the hold, rebases ..."). A refusal before the
hold is a step a role meets; each names it. land.py's module docstring (:20-24) lists the steps too - "its docstring"
in Files should say which. If never fixed: the README and the skill each teach an order that is no longer the script's.

NOTE 1. The record's `deselected` beside `collected` (above): compare the `collected` ids. The tests the plan lists
miss two of its own design sentences: main's own removal since the base not read as the branch's (base only), and a
test deselected at the head by an ini's `-k` read as removed. Each a test, and a row.

NOTE 2 (R5). `_gate_beside_main` already makes the same clone (`clone -q -s --no-checkout` of the main tree, a detached
checkout): one helper, or the one clone. Its refusal words are built inline there (`why = ...`); the check before the
hold says "the same words" - one function for both, so they cannot drift.

## The architect's answer (#1046, 20:03:11; notes/design/names-check-2026-12-16.md, 4cd6d60)

It reached the Board while this role's read above was being written, and was read after it (R59): every finding
above, and the view on (a) and (b), is this role's own.

- (a) Three collections, fed to the gate's own definition: the early check calls `compared()` (land.py:243) - main's
  side {id: "passed"} for each id collected at both the tip and the base, the branch's side the head's - not a second
  set formula. AGREED, and it answers part of NOTE 1 and NOTE 2's words: the head's record goes in whole, so its
  `deselected` reads as lost by compared()'s own list, as at the gate. What stays of NOTE 1: main's side takes only
  the ids whose value is `collected` at the base and the tip (a test deselected there is not main's). This role's
  two-then-three stands beside it as a choice for the measure (LOW 2): with base - head empty, compared() finds
  nothing lost whatever the tip holds, so the tip's checkout and collection can wait for a candidate.
- (b) Enough, with its condition: a test that the early check's refused ids are a subset of compared()'s lost ids on
  the gates' outcomes for the rebased branch, over the plan's fixtures (main's newer test, main's own removal, a
  rename, the branch's removal). AGREED; it carries NOTE 1's missing fixture (main's own removal since the base).
- Its NOTE: the collections cost the landing role's wait, not main's, measured at the build. AGREED on whose wait;
  the first project's figure is measured here already (LOW 2), so the plan's "in seconds" is corrected now.

## The verdict

READY ONCE REVISED: LOW 1-3, NOTE 1-2, with the architect's (a) and its (b) condition. The case occurs (one landing on the record) and is the reviewer's to build
(#89 A); the design is sound; the revision is the folder's removal, the measure and its order, and the two texts. The
revision is read once; the build is checked once, at its final commit.

## The revision at 0d952ff1c866 (#1051): READY

One commit on 30504da, notes/PLAN-NAMES-CHECK.md alone (`git diff --stat 30504da builder-names-check`), read at its
commit (`git show 0d952ff:notes/PLAN-NAMES-CHECK.md`, R46). Each finding, where it is met:

- LOW 1: item 1 - inside land()'s `try`, after the folder is made and before `_held`; its clone `<copy>/names`, apart
  from `tip` and `main`; test 10. Met.
- LOW 2: THE CHECK'S OWN COST carries this role's figures and girsa-operator's (#1047, read on the Board: 12.57 s real,
  then 4.47 s warm - cited as sent); item 2 collects the head and the base side by side and the tip only when the base
  holds an id the head lacks (test 11). Its 18 s and 36 s are this role's clone 0.3 + checkout 3.5 + collection 14.3 s,
  and that plus a checkout and a collection - the arithmetic holds; two collections at once may each run longer, and
  the plan measures again at the build. Met.
- LOW 3: Files names README.md:85-87, the landing skill's step 3 (`sed -n 14,24p`: line 24 is in step 3), REFERENCE's
  steps and land.py's docstring. `git grep` on main for the texts that give the order ("takes the hold, rebases",
  "main is held, the branch is rebased", "the gate runs beside", "runs main's gate beside", "under the hold",
  "before the hold"; reviews, logs, states, designs and plans left out) finds README.md:86, docs/REFERENCE.md:279, the
  skill's :19 and :24, and a test's docstring (tests/test_guard.py:2829) - the skill's :19 is the main tree's commit,
  not a landing. Met.
- NOTE 1: item 3 (main's side only ids `collected` at the base and the tip; the head's record whole); tests 5 and 6,
  each a row. The builder's probe, re-run (`<scratch>/nc/probe/`, Mishmeret's venv Python, an ini's `addopts = -k "not
  test_b"`, `--collect-only`): rc 0; `pytest_deselected` got test_b, `pytest_collection_finish` saw test_a and test_c
  ("2/3 tests collected (1 deselected)"). Met.
- NOTE 2: items 4 and 5. Met.
- The architect's (a) is item 3; its (b) condition is test 9. Met.

Two notes for the build, neither holding the verdict:

- NOTE 3. The two collections side by side: a stop (Ctrl-C) in one should stop the other, as `_gate_beside_main` does
  (`check.stop_all()` before the join, V167 MEDIUM 1) - one pattern for both (R5). Else the join waits out the base's
  collection, about 14 s in the first project, and the `finally` removes the folder under it.
- NOTE 4. Main's tip is read without the lock (item 1). The one way left for the early check to refuse what the gate
  lets through: main removes the very test the branch removes between that read and the hold - the gate, on the new
  tip, finds it on neither side. A second landing clears it. Worth one line in WHAT IT STILL CANNOT READ; no test.

## The build at ea300254324 (#1057): NOT YET

One commit on 0d952ff (`git log 0d952ff..builder-names-check`), on main 7f8e6c8; checked on `<scratch>/nb/copy`, a
`clone -s` checked out at ea300254324684e307130e13d2ef64a41e862b9f (`git rev-parse HEAD`). The reviewer's words
for the hook: Board #91, answered A ("Allow the hook", 20:55:30), and #80 A, both in the commit's message.

THE GATE. `land.py gate --tree <scratch>/nb/copy`: rc 0, "401 passed, 4 warnings in 468.26s". The four new tests
alone, `-rw` (on `<scratch>/nb/copy2`): "4 passed, 80 deselected", no warning.

THE CASE, RUN (R2). The first project's 0OW landing, refused at 10:36:55Z and landed later on the reviewer's words:
main's tip at that landing aff807a1e, its landed head 427fa9e76. case_setup.sh makes a scratch main clone of the
first project at aff807a1e, a worktree at 427fa9e76 and one at aff807a1e itself, the venv linked; case_probe.py calls
the build's own `_names_before_hold` from the copy, with the first project's config (MISHMERET_CONFIG, beside it
MISHMERET_CONFIG_BY_SHIM; R28):
- at 427fa9e76: refused before the hold, "(3)", in 26.5 s wall - the base and the head side by side ("2349 tests
  collected in 11.78s", "in 13.04s"), the tip after them (1.00 s). same_ids.py: the three ids are the same three the
  refusal in the first project's session named ("equal: True").
- at aff807a1e (nothing removed): "the head collects every test the base does", 19.0 s wall, no tip collection.
So the case the piece is for is caught before the hold; the first project's cost is about 19 s per code landing, 26.5 s
at one that removes a test - the plan's 18 s and 36 s, at or under.

THE BUILDER'S MEASURE, RE-RUN. ms_setup.sh: a scratch main clone of Mishmeret at 7f8e6c8, a worktree at ea30025,
the build's `_names_before_hold` with Mishmeret's config: "397 tests collected in 1.49s" (base), "401 ... in 1.52s"
(head), let through, 2.1 s wall (the builder's 3.32 s). The tip's 0.39 s is not re-run: this head removes nothing.

THE MUTATIONS (R35). drill.py from the copy, `--only notes/names-check/mutations.json --workers 2`, on the copy (no
one edits it): "rows 12: RED 12, GREEN 0, apart 0, EXIT 0, faults 0, timeouts 0". Each row's failing test (the run's
JSON) and first `E` line (said.txt, in scratch) read against its rule: n1, n5, n8, n11 "DID NOT RAISE Refused"; n2 the
landing's folder still there; n3 the labels `['base', 'head', 'tip']`; n4 the refusal's ids not matched (main's own
removal named); n6 and n7 the line "the collection at the base ... decides nothing" missing; n9 61.0 s against 20;
n10 refused under the words; n12 `test_g` `collected` in a run. Each fails for its own rule.

THE PLAN'S PARTS (R64), each in the build: `_names_before_hold` and its call inside land()'s `try` (land.py:672);
`collect_names`; `_clone_at`, used by the gate beside main too (:262); `_listed` and `_narrowed`, both refusals' words
(the gate's text unchanged: the old `why` and the new `_listed` give the same string; tests/test_guard.py:2215-2221
still pass); NOTE 3 built (`check.stop_all()`, its test); NOTE 4's line in the plan; pytest_record's
`pytest_collection_finish` and its docstring; tests 1-11 in four tests (the plan's map, read against the diff);
notes/names-check/mutations.json and its manifest entry (its `-k` matches the four tests: "4 passed, 80 deselected");
README.md item 5, the landing skill's step 3, REFERENCE, the module docstring. None landed elsewhere; none owed.

LOW 1. A collection that raises anything but `Refused` is not "a collection that fails" to the check. `collect`
catches `Refused` alone (land.py:336-342, the `except` at :339). In the base's thread, any other error dies with the thread, `failed` stays
empty, the base's record is empty, and the check prints "the names before the hold: the head collects every test the
base does". In the head's (land()'s own thread), it ends the landing with a traceback before the hold. The probe
(`<scratch>/nb/copy2/tests/test_probe_names.py`, the build's own `_names_landing` fixture, a branch that deleted
test_b, `collect_names` raising ValueError at one side): at the base, "LANDED | held: True | said: ['the names before
the hold: the head collects every test the base does']", pytest's PytestUnhandledThreadExceptionWarning for the
thread; at the head, "ValueError: ... | held: False". run_pytest raises others than `Refused`: `json.load` of the
record, the log's `open`, Popen's OSError (R16). The gate beside main's thread already catches every one and says it
(`run_main`, land.py:269: `main_side["error"] = e`, then "did not finish") - the pattern to take (R5).
If never fixed: on such an error the landing says a false thing (base) or stops where item 7 says the gates decide
(head). Fix: `collect` takes `Exception` as a failed collection, said; a test of each side, and a row.

NIT 1. tests/test_guard.py:1769 `noon =datetime...` (the space after `=` dropped); the landing skill's step 3 now breaks
"A release" / "that" / "fails is said" over three lines.

R54. Net lines (`git diff --numstat 0d952ff ea30025`): land.py +73, pytest_record.py +9, tests +154; README, REFERENCE and the skill +6. The
helpers R5 tried: run_pytest (used, through collect_names), compared() (used), check.stop_all (used), the gate's clone
(made one, `_clone_at`), the gate's refusal words (made one, `_narrowed`), the gate's thread that catches every error
(not used - LOW 1).

THE VERDICT: NOT YET - LOW 1, NIT 1. The case is caught before the hold, on the first project's own landing, and
every rule but LOW 1's is held by a RED row. The round comes back once (LOW 1's fix, a test of each side, its row;
NIT 1); read then with the four tests, the new row and the gate.

## The round at 1cf40a317c54 (#1084): READY TO LAND

One commit on ea30025 (`git log ea30025..builder-names-check`): land.py 2 lines, the test's failure loop, row n13,
NIT 1's two lines, the plan's section "The code round", the builder's state. Checked on `<scratch>/nb/copy3`, a
`clone -s` checked out at 1cf40a317c54158ac07a34e64429d2094f1deadb (`git rev-parse HEAD`).

- LOW 1: `collect` takes any `Exception` as a failed collection, said with its type (land.py:339-340); a
  KeyboardInterrupt still goes through the stop path. This role's probe, re-run on copy2 moved to 1cf40a3: at the
  base, "the collection at the base ...: ValueError: placeholder: a record half written - it decides nothing, the
  gates do"; at the head, the same for the head; no PytestUnhandledThreadExceptionWarning. The test's loop runs the
  base at exit 1, a Refused and a ValueError, and the head at a ValueError, each refused by the gate beside main.
  Closed.
- NIT 1: tests/test_guard.py:1769 `noon = `; the skill's step 3 lines joined. Closed.
- THE GATE: `land.py gate --tree <scratch>/nb/copy3`, rc 0, "401 passed, 4 warnings in 386.86s".
- THE MUTATIONS: drill.py `--only notes/names-check/mutations.json --workers 2` on copy3: "rows 13: RED 13, GREEN 0,
  apart 0, EXIT 0, faults 0, timeouts 0". n13 (only `Refused` caught) and n7 fail in
  test_the_names_before_the_hold_leave_mains_own_changes_to_main, their first `E` line the assertion whose words
  ("the collection at the ... decides nothing") the lost error leaves out - each for its own rule.
- MAIN SINCE: main e75e5fa; `git diff --name-only 7f8e6c8 main` over mishmeret/, tests/, .claude/, README.md and
  docs/ is empty (notes alone since), and `git merge-tree --write-tree main 1cf40a3` is clean (rc 0) - the gate on
  the branch is the gate on its rebase.

THE VERDICT: READY TO LAND at 1cf40a317c54. Net lines (R54) since ea30025: land.py 0 (2 changed), tests +3; the whole
piece's as at ea30025. The landing carries the reviewer's words for the hook (Board #91 A) and the mutation-drill
skill (#80 A), as the commit does.

## Scratch

`<scratch>/nc/`: refusals.py, files.txt, gtime.sh and their outputs; g/ (a clone of the first project's repository,
checked out - deleted at this review's end); probe/ (NOTE 1's re-run - deleted). `<scratch>/nb/`: copy and copy2
(Mishmeret at ea30025), case/ (the first project's scratch clone and worktrees), case_setup.sh, case_probe.py,
same_ids.py and their outputs, drill/ and runs/.
