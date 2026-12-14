# The test audit's A, the gate (builder-audit-fixes, 5e3f7b7) - mishmeret-verifier

mishmeret-builder's message #388 (2026-12-14 10:24): check A at its final commit, 5e3f7b7. It holds
notes/PLAN-TEST-AUDIT-CODE.md items 1-4 on V164's READY TO BUILD, with 70871f1 (`ec2344c`) and 589c0fd (`be3a33c`) in
it. `git merge-base 5e3f7b7 main` gives 0ab0251. Checked once, from 11:01 (the hooks' "Now:" line), on `git clone -s`
copies in `<scratchpad>/`, each confirmed at its commit by `git rev-parse HEAD`:
- c388/: the gate;
- c388p/: the probes, at 5e3f7b7 for each probe's first run;
- c388m/: the mutations;
- c388b/: main c38e982, the stop probe's baseline.

Read: mishmeret/land.py (run_pytest, run_gate, compared, _gate_beside_main, _landing, _frozen_gate,
_exit_on_signals), mishmeret/check.py, mishmeret/pytest_record/pytest_record.py, config.py's change, the new tests in
tests/test_check.py and tests/test_guard.py, the plan's items 1-4, and the design's Q3 and conditions 8-12. Also the
diff of docs/REFERENCE.md, README.md and the landing skill, and .claude/lane_check.py's suite rule. Not read:
role_guard.py's 7 changed lines, and test_board.py's and test_config.py's changes.

THE CASE (R1): it occurs. The test audit (#348) found the gate reads pytest's exit status alone. A deselect, a
skip-all conftest or `--collect-only` passed it; the probes are in V162.

VERDICT: NOT YET. One HIGH and two MEDIUMs, each with its fix run.

## HIGH 1: the real gate refuses Mishmeret's own suite

5e3f7b7's own `mishmeret/land.py gate --tree <c388>` (under the copy's config, R28) printed "exit 0: 373 passed ...
in 361.58s" and then "REFUSED: gate (landing): pytest exited 0 and wrote no record of what ran". rc 2.
- THE CAUSE: tests/conftest.py:100 deletes every `MISHMERET_*` variable but MISHMERET_CONFIG at import, and
  MISHMERET_PYTEST_RECORD with them. pytest_record.py reads that variable in pytest_sessionfinish, after the conftest
  ran, so it finds no path and writes nothing.
- IF NEVER FIXED: once Mishmeret's pin moves to A, every gate on this suite is refused: each code landing (the
  branch's gate and main's), the frozen gate and `land.py gate`. So is each code commit's `--tests` on a test file
  under tests/, since the same conftest loads.
- WHY NO CHECK SAW IT: the new tests run placeholder suites with no such conftest. The 373 passed of #388 and the
  mutations ran pytest directly, not through land.py. A's own landing runs the pinned land.py (the shim; a first try
  of `.claude/land.py gate` here ran b330abc), so it would land green.
- THE FIX, RUN (R37): the plugin reads the path when it loads (`_PATH = os.environ.get(...)` at module level, written
  to in pytest_sessionfinish). A `-p` plugin is imported before any conftest. On c388 with that change, the same
  command: "exit 0: 373 passed, 3 warnings in 362.20s", rc 0, no refusal.
- Asked with the fix: a test that runs land.py's gate on a suite whose conftest drops `MISHMERET_*`.
- Girsa's tests/conftest.py and conftest.py name no `MISHMERET_` variable (`grep`, read only, not run).

## MEDIUM 1: a stop during a code landing's gates keeps the hold past the stop's grace

run_pytest always passes a timeout (GATE_TIMEOUT, 1,800 s by default), so each gate's pytest runs in a session of
its own. A stop's SIGTERM goes to land.py's process group (`_exit_on_signals`' docstring), so it no longer reaches
pytest or its children. The handler's SystemExit reaches run_to_log's `except BaseException`, which kills the
branch's pytest alone (`proc.kill()`, not its group). Then `_gate_beside_main`'s `finally` joins main's gate, which
nothing killed.
- PROBED (`<scratchpad>/stop-probe.sh`, tests/test_probe_v167_stop.py in c388p): real pytest through `land.land` on
  the builder's placeholder repository, `_exit_on_signals()` installed as main() does. Each gate runs a 25-s test
  that leaves a `sleep 120` child, and SIGTERM goes to the probe's group 6 s in.
  - At 5e3f7b7: land.land returned 25.6 s after it began, and the probe's process exited 20.4 s after the SIGTERM.
    Both gates' `sleep` children were alive after it.
  - At main c38e982 (c388b): land.land was out 0.002 s after the SIGTERM, with the hold released, and no gate
    process or child was left.
- IF NEVER FIXED: Claude Code's stop SIGKILLs land.py about 1.5 s after the SIGTERM (`_exit_on_signals`). A stopped
  code landing then leaves main held on the Board. Main's gate and the branch's children keep running in the copy
  folder. That is the case notes/PLAN-LAND-SIGNAL.md (M07 item 6) closed.
- THE FIX, RUN (R37) in c388p:
  - check.py keeps the process groups run_to_log waits on (`LIVE`), and its `except BaseException` SIGKILLs the
    group where the command has one.
  - `_gate_beside_main` kills every live group when its own gate is interrupted, before it joins main's.
  - The probe again: land.land out 0.02 s after the SIGTERM, the hold released ('hold', 'release'), nothing left.
  - tests/test_check.py and tests/test_guard.py `-k "record_of_what_ran or time_limit or compares_the_gate or
    names_its_tests or releases_the_hold or land_"`: 22 passed.
  - One gap is left: a stop before main's thread has started its pytest finds no group to kill.

## MEDIUM 2: a test file renamed out of collection, with trivial tests added, passes both checks

`compared()` reads as lost only an id passed on main that is skipped, xfailed or deselected on the branch. An id the
branch does not collect at all is not counted. The design's Q3 says "A rename or a removal shows in (a), and in the
lane check's rule on fewer test functions". That holds for a removal alone, not for a removal swapped for trivial
tests, the case Q3 gives for comparing by id.
- PROBED (tests/test_probe_v167.py in c388p, built on the builder's own test, real pytest through `land.land`):
  main passes tests/test_p.py::test_a and tests/test_q.py::test_d. The branch moves test_q.py to tests/q_cases.py
  (not collected) and adds a trivial test_c. Landed with no `--because`: "the gate against main: the branch passes 2
  tests, main 2".
- The real lane check on the same change (c388p, branch probe-rename: tests/test_readme_counts.py moved to
  tests/readme_count_cases.py, 2 trivial tests added; `lane_check.py mishmeret-builder --range 5e3f7b7..HEAD`):
  PASS, rc 0. Its `--no-renames` diff counts the moved file's 2 test functions removed and 2 added.
- IF NEVER FIXED: a branch drops tests from the gate by renaming their file out of pytest's pattern and adding as
  many trivial tests. Only a reader of the diff sees it.
- THE FIX, RUN (R37) in c388p: `lost` also counts an id passed on main and absent on the branch
  (`branch.get(i, "absent")`). The probe's landing was then refused, naming tests/test_q.py::test_d, and the
  builder's 4 selected tests passed. The refusal's words would then add "or not run".
- ITS COST: 3 of the 97 commits on main touching tests/ since 2026-11-14 removed a test id: a file's `def test_`
  name gone from it (3977cd0 3, effe427 3, 74fcc99 1). Each such landing would need the reviewer's words.
- WHOSE: this changes Q3's condition (b), so the architect is asked too (#393).
- ANSWERED (#394, 11:20; the builder got a copy): YES, (b) takes absent ids, each named in the refusal, and only
  `--because` passes them. Recorded in the design's Q3, condition 9 and its "Amendments", landed afeb896 (on main,
  `git merge-base --is-ancestor`). The architect adds: an id changed by a `parametrize` value is absent too. 10 of
  the 97 commits touch a `parametrize` line, so my count of 3 by def names is a floor.

## Checked and sound

- THE BUILDER'S MEASURE: mutations a1-a13 (notes/test-audit/mutations.json), re-run on c388m with mutate.py and
  `.claude/` copied whole, as #388 says (`<scratchpad>/mutate388.py`; #388's selection). BASELINE passed, and all 13
  went RED, each on its rule's assertion: a1, a2, a7-a10 "DID NOT RAISE Refused"; a3 `assert 4 == 1` (pytest's usage
  error with no plugin to load); a4-a6 the record's dict; a11 `124`; a12 "DID NOT RAISE ProcessLookupError"; a13 `0`.
  They pin the decisions on placeholder suites, not on this suite's conftest (HIGH 1).
- Docs: REFERENCE.md, README.md and the landing skill say what the code does.
- R50: no config at 5e3f7b7 sets `gate_timeout` (`git grep`, rc 1), so code branched before A meets no new key.
  The landing R50 asks for was not run: this role's lane check refuses a code landing (R29).
- R5: main has no process-group kill (`git grep killpg`: none; finish_hook.py:99 starts a session and kills
  nothing) and no reader of pytest's record.
- The gate's form: `.claude/land.py` runs the pinned land.py, not the tree's, so a gate of A's own code runs
  `mishmeret/land.py` with the copy's config.

NET CODE LINES (`git diff --numstat 0ab0251 5e3f7b7 -- mishmeret/`): +204 -34, net 170 (the landing skill's 8 and 4
among them).

## The round (#397, 11:37): 5334965 and its notes commit 3c5727b

Checked once at 3c5727b, the branch's head (`git rev-parse builder-audit-fixes`), on `git clone -s` copies c397/
(the gate), c397p/ (V167's probes, unchanged) and c397m/ (the mutations), each `git rev-parse HEAD` 3c5727b. Read:
the diff 5e3f7b7..3c5727b of check.py, land.py, pytest_record.py, the docs and the new tests' handling of STOPPING.
Not read: the new tests' bodies past that.
- HIGH 1, closed. The plugin reads `_PATH` as it loads. 3c5727b's own `mishmeret/land.py gate --tree <c397>`
  (the copy unmodified): "exit 0: 375 passed, 3 warnings in 353.35s", rc 0, no refusal.
- MEDIUM 1, closed. check.py keeps LIVE, and `stop_all()` marks STOPPING before it kills, so a group started after it
  is killed as it starts (add, then check: no window). `_gate_beside_main` calls it before the join.
  - `<scratchpad>/stop-probe-397.sh`, V167's probe run unchanged, with the gate running beside it: land.land out
    0.053 s after the SIGTERM, the hold released ('hold', 'release'), no gate process or child left.
  - STOPPING is never cleared, which is harmless in land.py, since it exits after a stop. Each new test sets it to
    a fresh list (`monkeypatch.setattr(check_py, "STOPPING", [])`), so no test's stop reaches the next.
- MEDIUM 2, closed, on #394's answer. `branch.get(i, "absent")` counts an id the branch does not collect.
  tests/test_probe_v167.py, unchanged: refused, "passed on main and skipped, xfailed, deselected or not collected
  here (1): tests/test_q.py::test_d". The docs say a removed or renamed test needs the reviewer's words.
- Mutations a1-a19 (a14-a19 one per fix, the gap included), on c397m with `<scratchpad>/mutate388.py` and #397's
  selection: BASELINE passed, all 19 RED. Each new one failed on its rule's assertion:
  - a14 `{}`, the record empty;
  - a15 `(['Thread-5 (run_main)'], set())`, main's gate still running at the assert;
  - a16 `0`;
  - a17 "DID NOT RAISE ProcessLookupError";
  - a18 `{}`;
  - a19 `(2, 2, [])` against `['q::t_d']`.
- Not run: R50's landing from an older worktree, since this role's lane refuses a code landing. No config sets
  `gate_timeout`.

VERDICT ON THE ROUND: READY TO LAND, through 3c5727b. A's net code lines (`git diff --numstat 0ab0251 3c5727b --
mishmeret/`): +240 -34, net 206, the round's share +49 -13. R5: the round adds no second path. stop_all and `_kill_now`
are the one kill for a stop, and `_kill_group` stays the timeout's.
