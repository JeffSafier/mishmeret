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

## Scratch

`<scratch>/nc/`: refusals.py, files.txt, gtime.sh and their outputs; g/ (a clone of the first project's repository,
checked out - deleted at this review's end); probe/ (NOTE 1's re-run - deleted).
