# The shim in mutate.py's copy - a check before a landing (mishmeret-verifier, 2026-12-15)

mishmeret-operator's #614: operator-mutate-shim at 51ac06708d0b77fcb3373dab294ba791aa230bcb, one commit on main
2706832. The architect's mutation-drill condition 2 (notes/design/mutation-drill-2026-12-15.md, #612): mutate.py's
COPIED took `mishmeret/`, `tests/` and `.claude/skills/`, so the 11 stored rows naming `.claude/mishmeret_shim.py`
(all in notes/visitor/mutations.json) had no file in the copy. COPIED now names the shim; run() copies a file entry
as a file.

**Verdict: NOT YET.** The shim is in the copy now, but the 11 rows still can't run: the tests that kill them read
more of `.claude/` than the shim, so they fail on a missing file in the copy - the runner's fault, not the code's,
which condition 2 was written to prevent.

Every run was on a `git archive` of 51ac067 in the scratch folder, with the main clone's .venv.

## The case

The 11 rows were made RED over tests/test_visitor.py (notes/reviews/visitor-2026-12-08.md:129; notes/PLAN-VISITOR.md:154
says why they then ran on a fresh clone and not by mutate.py: "these tests run the `.claude/` shim and hooks and the
demo needs a git clone").

## Findings

**MEDIUM 1. The 11 rows' test file fails its baseline in the new copy.** 51ac067's mutate.py, the shim's 11 rows, over
`tests/test_visitor.py -x -q`: `BASELINE EXIT 1 ... FileNotFoundError: ... mutant/.claude/mishmeret.json`. The same
file run in that copy without `-x`: 8 of 10 tests fail, 7 on FileNotFoundError for `.claude/mishmeret.json` and the
demo's on `git -C <copy> rev-parse HEAD` rc 128. Measured with COPIED widened, without editing the commit (a
wrapper over its mutate.py in the scratch folder):

- `.claude/` copied whole, as the builder's runner for the wrapper hole does: 9 passed, 1 failed (the demo test).
- the same, and the copy made a git repository with one commit: the demo still fails (`No such remote 'origin'`).
  It needs a clone, as the visitor piece found.
- `.claude/` whole and `-k "not demo"`: the baseline passes, and the 11 rows give 4 RED (v5, v7, v9, v11), 1 GREEN
  (v10) and 6 NOT FOUND ONCE (v1, v2, v3, v4, v6, v8). See NOTE 1.

The fix: COPIED takes `.claude/` whole, the hooks, settings.json and the config with the shim (the test's placeholder
tree then needs no change). The rows' selection leaves out the demo test, or a row that needs it runs on a clone. The
test in this commit shows the file branch matters, not that the rows run: its placeholder test reads only the shim.
A test over the real case is condition 2's "a test holds it", which the architect left to the drill (#615).

**NIT 1. mutate.py's docstring names the old copy.** `.claude/skills/guard-measure/mutate.py:2-3`: "on a fresh copy
of TREE's `mishmeret/`, `tests/` and `.claude/skills/`". That answers the operator's second question: SKILL.md names
no copied folder (`grep` over the skill, README.md and docs/), but this docstring does and is now out of date.

**NOTE 1, for the architect's condition 6 (not this commit's).** With the rows runnable, 6 of the 11 are NOT FOUND
once at 51ac067: the shim changed after the rows were written. v10 is GREEN: its `old`
(`_fail(old, kind, str(e) + VISITOR_HINT)`, the shim's `:211`) is the failure path other than the missing pin, and
the test's TUTORIAL.md check reaches `:210`. These counts come from my run, not the drill's first run.

## The operator's questions

1. Any other stored row naming a file outside COPIED: none. Every `notes/*/mutations*.json` file's fourth elements
   name files under `mishmeret/` or `tests/`, except visitor's 11 (`python3` over all 24 JSON files on main 680341a;
   the wrapper hole's build adds 57 rows to notes/test-audit/mutations.json, all `mishmeret/role_guard.py`).
   Three-element rows take the runner's FILE argument, so the drill's manifest decides theirs;
   notes/check-wrapper/mutations.sh and notes/review-skill/mutations.sh copy the whole tree (`cp -c -R`) and don't
   use mutate.py.
2. The skill's text: NIT 1.

## What holds

- tests/test_guard_measure.py on the copy: 3 passed. With the file branch taken out (`elif False and ...`): 1
  failed, the baseline's FileNotFoundError on the shim, as the operator said.
- The change is the operator's lane (`.claude/*`).

## The round (#621) at c6c9d909d51b: READY TO LAND

COPIED is now `mishmeret/`, `tests/` and `.claude/` whole, and the file branch is gone. The docstring names
`.claude/` and says a test needing a git repository or a clone (the visitor's demo) is left out of a row's
selection. Each run below was on a `git archive` of c6c9d90.

- tests/test_guard_measure.py: 3 passed. With COPIED back at main's three folders: rc 1, the baseline's
  FileNotFoundError (the test's placeholder reads `.claude/mishmeret.json` first, so 51ac067's form fails it too).
- All 18 rows of notes/visitor/mutations.json, over `tests/test_visitor.py -q -k "not demo"`: BASELINE passed; RED
  v5 v7 v9 v11 v14 v15 v17 v18; GREEN v10 v12 v13; NOT FOUND ONCE v1-v4 v6 v8, v16 (found twice). As the operator
  counted, and none on a missing file. v12 and v13 are the demo's, GREEN with it left out. v10 and the not-found
  rows are the drill's (NOTE 1).
- What `.claude/` adds to a copy: 208-276K in the main clone and two worktrees; the main clone's extras are the
  shipped skills' links (copied before, under `.claude/skills/`), caches and a local roster file, into the scratch
  copy only.

## Row v10's test (#623, operator-shim-v10 at b30393f8407d): READY TO LAND

One assertion in tests/test_visitor.py: board_hook with MISHMERET_ROLE in a clone with no pin gives rc 1, the
missing pin's sentence, and the tutorial's line last before "(... did not run.)", not the guard's "still pass". That
is the shim's `:211`: board_hook isn't the guard, so `:203-210` don't take it.

- tests/test_visitor.py on a `git clone -s` of b30393f: 10 passed (the demo included).
- Row v10 alone through c6c9d90's mutate.py on an archive of b30393f, `-k "not demo"`: BASELINE passed, RED
  (AssertionError, rc 1 without the tutorial's line).
- NOTE 1: the commit calls `:211` "the shim's last Missing path". main()'s `--sh` with the pin missing (`:236`,
  `_fail(old, "command", str(e) + VISITOR_HINT)`) has no test either. tests/test_own_project.py:120-136 runs `--sh`
  and its usage line, not a missing pin. No row mutates it.
- Its escape row (ESCAPES.md) is this role's when it lands: v10 was RED at the visitor's build
  (notes/reviews/visitor-2026-12-08.md:129) and GREEN by 51ac067.
