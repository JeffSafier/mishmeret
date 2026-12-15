# Escapes - mishmeret-verifier

A fault that escaped every check, found by the reviewer, a user or an audit, gets one row here when its fix lands (the
review skill's R7; R61 for an audit's finding). It is the control the last row of docs/REFERENCE.md's "How a change is
checked" names. The columns are R7's four fields, named as in the first project's record so one reader reads both:
`what` (the fault), `stage` (the stage that should have caught it), `test` (the test that now catches the class, or
none), `fix_commit` (on main). `date` is the day the fix landed; `found_by` names who found it.

`stage` is this role's reading: the kind of check that would have caught the fault. role_guard.py and land.py came
from the first project on 2026-11-01 and the ref hook on 11-25, before this project had a verifier (11-30). Each test
named here was collected on main f9510ea (`pytest --collect-only`).

| date | found_by | what | stage | test | fix_commit |
| --- | --- | --- | --- | --- | --- |
| 2026-12-14 | the test methodology audit, 2026-12-13 (1a) | A code landing read no verifier's word: VERIFIER appeared in land.py only in two messages | plan review | tests/test_guard.py::test_a_code_landing_needs_the_verifiers_typed_ready_to_land_on_its_head; tests/test_board.py::test_a_verdict_is_typed_on_its_message_from_a_closed_set_with_its_head | cd56911, 6b76266; round c19909b |
| 2026-12-14 | the test methodology audit, 2026-12-13 (2) | The gate read pytest's exit status alone: a skip-all conftest, a `-k` in an ini file or a deleted test passed it | build check | tests/test_guard.py::test_land_compares_the_gate_with_mains_test_by_test; tests/test_check.py::test_the_record_of_what_ran_holds_each_tests_outcome_and_a_run_that_wrote_none_is_refused; tests/test_own_project.py::test_a_skip_a_narrowed_collection_or_a_test_fewer_needs_the_reviewers_words | 42021d8; round 87eb579; the lane check b96e896, 2a82c88 |
| 2026-12-14 | the test methodology audit, 2026-12-13 (2) | `--tests=--version` or `--collect-only` passed a code commit with no test run (only exit 5 was refused) | build check | tests/test_guard.py::test_land_commit_names_its_tests_and_hands_the_lane_check_its_message; tests/test_check.py::test_the_record_of_what_ran_holds_each_tests_outcome_and_a_run_that_wrote_none_is_refused | f756eda; 42021d8 |
| 2026-12-14 | the test methodology audit, 2026-12-13 (2) | Any role could fast-forward main by a script (`python3 -c` and subprocess) past the guard and the ref hook | plan review | tests/test_ref_hook.py::test_the_ref_hook_lets_each_roles_work_through_and_refuses_each_protected_move (its OTHERS rows) | 6273ca0 |
| 2026-12-14 | the test methodology audit, 2026-12-13 (2) | The gate's pytest had no time limit (the audit's own run stalled in it) | plan review | tests/test_check.py::test_a_check_past_its_time_limit_is_killed_with_its_process_group | 42021d8; round 87eb579 |
| 2026-12-14 | the test methodology audit, 2026-12-13 (2) | The ref hook's cover of `git symbolic-ref` on main depended on git's version, and nothing checked it | build check | tests/test_ref_hook.py::test_the_install_says_when_git_runs_no_hook_for_symbolic_ref | 6273ca0 |
| 2026-12-14 | the test methodology audit, 2026-12-13 (7) | The verifier's brief and the review skill were in the builder's lane: the checked could change its check | plan review | tests/test_own_project.py::test_the_lane_check_keeps_claude_from_the_builder_and_takes_the_reviewers_words | b96e896 |
| 2026-12-14 | the test methodology audit, 2026-12-13 (1b) | The config's operator line said it "lands what the verifier passed"; each role lands its own | document | none | b96e896 |
| 2026-12-14 | the test methodology audit, 2026-12-13 (1e, 1f) | role_guard.py's docstring said a role lands with `git merge --ff-only`, which the guard refuses; land.py's named `tools/land.py`, the first project's roles and its venv | document | none | f756eda |
| 2026-12-14 | the test methodology audit, 2026-12-13 (1d) | R7's escapes record had no home here: the review skill named only "the file the project's own skill names" | document | none | 6d67023 |
| 2026-12-15 | mishmeret-architect, notes/design/test-audit-leftovers-2026-12-15.md, condition 1 | The rows above were due when the test audit landed (12-14) and were not written, so this record, the control for an escape, held nothing | build check (this role's check of the landing) | none | the commit that adds this file |
| 2026-12-15 | mishmeret-architect's whole-repository audit, notes/design/audit-2026-12-15.md (2) | Mishmeret's own config named no `python`, so its gate ran on whichever Python started land.py: by the briefs, the first project's venv | plan review (notes/PLAN-GATE-PYTHON.md:27 called it "today's behavior" and left it; this role's read of its pin move, V114, sent nothing) | none | 5c293f5; round ad13220 (operator-own-python, notes/reviews/own-python-2026-12-15.md) |
| 2026-12-15 | mishmeret-architect, notes/design/mutation-drill-2026-12-15.md, condition 2 | guard-measure's mutate.py copied `mishmeret/`, `tests/` and `.claude/skills/` alone, so the 11 stored rows on `.claude/mishmeret_shim.py` couldn't run by it: no shim in the copy, and their tests read the config beside it | build check (the visitor piece's, 12-08: the rows ran by a scratch runner, notes/PLAN-VISITOR.md:154, and the tool stayed as it was) | tests/test_guard_measure.py::test_mutate_says_red_green_and_not_found_and_probe_judges_on_placeholder_paths | d3353e8; round 37e5567 (operator-mutate-shim, notes/reviews/mutate-shim-2026-12-15.md) |
| 2026-12-15 | this role, the visitor rows run by mutate.py for #614 (notes/reviews/mutate-shim-2026-12-15.md, NOTE 1) | The shim's missing-pin failure for every hook but the guard (`:211`, the tutorial's line) had no test: the fresh-clone lockout (39cf04a, 12-13) gave the guard its own branch, and the test's TUTORIAL.md check followed it, so row v10, RED at the visitor's build, went GREEN unseen | build check (this role's check of the lockout ran its own 13 rows, notes/reviews/fresh-clone-lockout-2026-12-13.md:163, not the visitor's stored rows on the code it moved) | tests/test_visitor.py::test_a_visitors_hooks_step_aside_and_a_roles_fail_closed | b7f87cd (operator-shim-v10) |

Not rows:
- The audit's 1c (the brief's "rule 45" against the review skill's R45): no fix has landed. The brief says "rule 45
  by the guard-measure skill", which names that skill's rule.
- The audit's 1g (the plan check reads the first heading alone) and its section 3 (the first project's tree): not
  acted on here, by the operator's validation (notes/AUDIT-TEST-METHOD-2026-12-13.md).
- The audit's section 4 (the method in one document, planted faults as tests): proposals, not faults. They are in
  REFERENCE.md's "How a change is checked" (fefe250).

Due when the wrapper hole lands (Board #64): a quoted word after `env` that hid git from every rule (V173 HIGH 1,
older than the test audit), and #562, the pinned guard's `bash -lc 'git push ...'`.
