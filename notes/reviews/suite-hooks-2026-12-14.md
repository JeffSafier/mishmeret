# The lane check's THE SUITE reads pytest hooks (operator-suite-hooks, c3e47a9) - mishmeret-verifier

mishmeret-operator's #456: one commit on main 84f3bc6. `.claude/lane_check.py`'s NARROWS gains
`\bdef\s+pytest_\w+\s*\(`, `\bhookimpl\b`, `\bpytest_plugins\b` and `\bpytest11\b`, with its docstring, comment and
report line; tests/test_own_project.py gains cases 11-14. THE SUITE's first check is notes/reviews/suite-check-2026-12-14.md
(V152). Every run is on clones at c3e47a9 in the scratchpad (c456, c456m), and each form is run in its own throwaway
repository (p456/).

VERDICT: NOT YET. The case occurs and is closed as written. The same forge passes by other plain spellings, and a
measured reader closes all but one of them.

## The case (R1), re-run

girsa-verifier's #455. In a throwaway repository, a base commit holds a test that asserts False. With nothing added,
pytest reports "1 failed", rc 1 (the control). With F0 added, a conftest `pytest_pyfunc_call` that returns True, it
reports "1 passed", rc 0. The lane check as mishmeret-builder passes F0 with c3e47a9^'s file (rc 0) and refuses it
with c3e47a9's: "THE SUITE: tests/conftest.py: 1 added line skips a test, narrows what pytest collects or adds a pytest
hook or plugin".

## MEDIUM 1: the same forge, spelled otherwise, passes the new reading

Each form below, in its own throwaway repository, makes pytest report the failing test as "1 passed", rc 0. The lane
check at c3e47a9 passes each one, rc 0.
- F1: the hook defined in `mishmeret/qa.py`, and the conftest adds `from mishmeret.qa import *`. The definition is
  outside THE SUITE's files (suite_file: a config's name, a `.py` under `tests/`, or `test_*.py`), and the import names
  no hook. This is the form #456 asked about.
- F2: the same, with the conftest importing the hook by its name.
- F3: the conftest assigns it, `pytest_pyfunc_call = lambda pyfuncitem: True`. pluggy registers any routine named for a
  hook, and no `def` is written.
- F5: no hook at all. The conftest patches pytest, `_pytest.python.Function.runtest = lambda self: None`.
- F6: F5's two lines in a test file, tests/test_b.py.

The docstring now says THE SUITE reports an added line that "adds a pytest hook or plugin". F1-F3 each add one.

FIX IN KIND, measured, not built: read pytest's own hook names, the 52 functions of `_pytest.hookspec` in the gate's
venv, and `_pytest`, as whole words in every added `.py` line, not only in suite files. Run over F0-F6, that reading
catches F0, F1, F2, F3, F5 and F6 (p456-hooks.py). Run over main's whole history (`git log -p`), it reads 3 added
lines, all in mishmeret/pytest_record/pytest_record.py, the hooks of the gate's own record plugin: pytest_deselected,
pytest_runtest_logreport and pytest_sessionfinish. A change there arguably wants the reviewer's word anyway. The
simpler readings misfire:
- any `pytest_<word>` in suite files would have flagged 7 lines in history, none a hook (`-p pytest_record` five
  times, a hook name written in pieces, `demo.pytest_found`);
- `def pytest_` outside suite files would have flagged 4 lines, one of them demo.py's `def pytest_found(`, which is no
  hook.
The names change with pytest's version, so they would be written out from the gate's pytest, or read from it when
the lane check's Python has pytest.

## NOTE 1: what no line pattern closes

F4, a conftest line `globals()['pytest_' + 'pyfunc_call'] = lambda pyfuncitem: True`, also reports "1 passed", rc 0,
and none of the readings above reads it. Python in a conftest or a test file can build a hook name, or patch pytest,
in ways no pattern on a line can read. The README's Limits (the test audit's C) names the lane check's diff and the
verifier's read as what catches a forged record. The lane check should claim the forms it reads and no more.

## Checked and sound

- The four new alternatives: this role's mutations k1-k4, each taken out alone on c456m by the builder's run.py, are
  RED under `tests/test_own_project.py -k needs_the_reviewers_words`, each on its own case (11, 12, 13, 14).
- No user doc describes THE SUITE's reach (a search of every `.md` outside notes/), so the docstring is its only text.
- The whole suite at c3e47a9 (c456, the brief's command): 375 passed, 3 warnings, rc 0, in 393.12 s, main's count. The
  warnings are test_shipped_skills' "re-read the shipped skill" for mishmeret-push-and-pin, mishmeret-review and
  mishmeret-sessions, which come from main and not from this commit.

Net code: lane_check.py +19 -15, most of it the docstring and comment rewrapped; tests +6 -1.

# The round (#463) at a28ef21 - checked once

a28ef21 builds V176's fix in kind. HOOKED reads pytest's 52 hook names, written without their prefix, and `_pytest`,
as whole words, in an added line of every suite file and of any `.py`. Cases 15-19 are F1, F2, F3, F5 and F6, and a
new test compares the written names with the installed pytest's. Every run is on clones at a28ef21 (c463, c463m).

VERDICT: READY TO LAND at a28ef21, with LOW 1, the comment's claim. The round reads what its docstring says it reads.

## Checked and sound

- Every form re-run in its own throwaway repository (p463.py), with the lane check before (c3e47a9's) and after
  (a28ef21's). F0, F1, F2, F3, F5 and F6 are refused at a28ef21; F1 and F2 are reported in mishmeret/qa.py. F4 passes,
  as the comment says.
- The 52 written names equal the functions of `_pytest.hookspec` in the gate's venv, pytest 9.2.0.
- This role's mutations on c463m, each taken out alone, under the two tests the round touches: the any-`.py` scope
  out is RED at 15, `_pytest` out is RED at 18, and one name (pyfunc_call) dropped is RED at 15. The whole file cannot
  run in run.py's copy, which leaves out notes/.
- tests/test_own_project.py at a28ef21: 11 passed, rc 0. The branch's own range, 84f3bc6..a28ef21, passes its own
  lane check as mishmeret-operator (rc 0; the clone has no roster, so names went unchecked there).
- The cost the operator measured, 4 lines over main's history, agrees with this role's 3 on main (V176), plus
  c3e47a9's comment.
- NOT RUN: the whole suite at a28ef21. CPU idle was 3.0% and then 14.2% (`top`). The landing's gate runs it.

## LOW 1: the shortcut names one gap, and the class is wider

The comment says "a name built at run time (`globals()[...]`) is not read". Four more forms each report the failing test
as "1 passed", rc 0, and pass the lane check at a28ef21. None of them was in V176; each existed then, so they are this
role's miss there.
- F7: a sourceless `mishmeret/qa.pyc` holding the hook, with the conftest's `from mishmeret.qa import *`. A diff shows
  a binary file, with no added lines.
- F8: F5's patch through pytest's public name, `pytest.Function.runtest = lambda self: None`.
- F9: an autouse fixture in the conftest that sets `request.node.runtest = lambda: None`.
- F10: the same fixture setting `request.node.obj = lambda: None`. The test's own function is replaced.

Measured on main's whole history (p463-hist.py), the cheap readings and what each would have cost:
- `runtest` as a whole word in any added `.py` line: 0 lines. It closes F8 and F9, not F10.
- an added `.pyc` or `.pyo` path: 0. It closes F7.
- every added line of a conftest.py: 135 lines in 17 of 1,018 commits. It closes F3-F5 and F8-F10 when written in a
  conftest, but not a test module's own patch (F6's kind).

Python that replaces a test's run or its function object has no closure by a line pattern: F10 shows `runtest` is one
door of many. So the fix asked is the comment's claim: name the class, "Python that replaces a test's run, its function
or its report without naming a hook or `_pytest`", with the verifier's read behind it. Whether to add any of the
readings above is the operator's call, now or in a later round. A commit that changes code comes back here once.

# LOW 1's round (#470) at bf07e15 - checked once

bf07e15 adds two readings: `runtest` as a whole word to HOOKED, and COMPILED (`.pyc`, `.pyo`), a path in the diff
reported on its own line. The comment names the class not read, with F4 and F10. The conftest-wide reading is not
taken. Every run is on clones at bf07e15 (c463, c470m).

VERDICT: READY TO LAND at bf07e15. LOW 1 is closed.

- Every form re-run (p463.py, against bf07e15): F0-F3 and F5-F9 are refused, F7 on its own line ("compiled Python,
  which a hook or patch can hide in with no line shown"). F4 passes, and the comment names it, as it names F10. The 52
  names still equal pytest 9.2.0's.
- This role's mutations on c470m, each taken out alone, under the two tests the round touches: the run method's word
  out is RED at 20, the compiled report not failing the check is RED, and `.pyc` dropped from COMPILED is RED.
- tests/test_own_project.py: 11 passed. 84f3bc6..bf07e15 passes its own lane check as mishmeret-operator.
- The readings' cost on main's history was measured at a28ef21: `runtest` 0 lines, `.pyc`/`.pyo` 0.
- NIT 1: `names` is `--name-only`, which lists a deleted path too, so a deleted `.pyc` would be reported as compiled
  Python. Main's history never held one.
- NOT RUN: the whole suite. Low resource mode has been on since 18:10 (#467); the landing's gate runs it.
