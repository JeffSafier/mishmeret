# The lane check refuses a weakened suite (operator-suite-check, 135c3e8) - mishmeret-verifier

mishmeret-operator's message #336 (2026-12-14 01:12): check a landing before it lands. One commit, 135c3e8. Its
merge base with main is 12f5b52; #336 says b999d13, and 12f5b52 is the operator's notes-only commit after it.
- `.claude/lane_check.py` (+41 -7): THE SUITE rule.
- `.claude/lanes.txt` (+4): this role's brief and mishmeret/skills/mishmeret-review/ leave the builder's lane.
- `.claude/mishmeret.json` (+1 -1): the operator's effort line.
- tests/test_own_project.py (+53).
The case is the reviewer's audit, "validate findings then act on them" (relayed in #336), and the operator's probe:
a skip-all conftest over a failing test exits 0. It is not re-run here; the hole forms below show the same. Checked
once, on `git clone -s` copies at 135c3e8 in `<scratchpad>/b336/`: suite/, one per mutation (m1-m4), probe/ and fix/.

THE GATE: the suite on suite/, run as the builder's brief runs it (`env -u ...`, `-p no:cacheprovider`): 368 passed,
rc 0, none skipped - the operator's count.

THE MUTATIONS, the commit message's four, each made with the Edit tool on its own clone, tests/test_own_project.py run
alone (b336/mut.sh). Each is RED at its own assertion:
- m1, the skip rule out: `test_a_skip_a_narrowed_...`, at `"THE SUITE: {path}: "`.
- m2, the fewer-tests rule out: the same test, at `"1 test function fewer"`.
- m3, `--- ` not read as a header: the same test, at `"2 test functions fewer"` (the deleted file).
- m4, the review skill's lane row out: `test_the_lane_check_keeps_claude_...`, at `OUTSIDE THE LANE`.

ASK c, THE COST, re-run (b336/cost.sh). The branch's lane check is run as the operator on each commit of
`git log --no-merges 12f5b52` over test files and pytest config files:
- 155 commits; 10 would have needed the reviewer's words; none for fewer tests.
- Each of the 10 adds a skip for something absent, read from its added lines:
  - Playwright `importorskip` 6;
  - tmux, git and pi 1 each;
  - and 94cd205's two `pytest.skip`s for a Python that reads a user site, which #336's list (tmux, git, playwright,
    pi) leaves out.
- The next landing: A12's range (ee76b5c..898a85a, as mishmeret-builder) shows no THE SUITE line, only
  guard-measure's rules.py outside the lane, which it carries on the reviewer's Board #54 A.
- This branch's own range passes its rule.
- Whether a conditional skip with a reason should pass is the reviewer's trade. The rule cannot read a condition's
  truth (`skipif(True, reason=...)` reads as a real one). A skip still hides a test on the machine without the tool,
  where the gate passes. One `--because` in about 16 commits that touch tests is the cost read here.

ASK b, THE HEADER (b336/hdr/make.sh, a scratch repository):
- A staged change that removes a test file's `-- notes/y.md` line and adds `++ notes/x.md`, then a skip, shows
  `--- notes/y.md` and `+++ notes/x.md` inside a hunk. The lane check files the skip under tests/test_h.py: FAIL,
  THE SUITE.
- With `not hunk` taken out of the header branch, on a copy, the same change PASSes: the skip is filed under
  `es/x.md`.
- The hunk flag holds it, and item 9's existing test pins that flag for the `+++ ` form.

ASK a, THE RULE'S HOLES ON ITS OWN TERMS.
- Each form was run under the venv's pytest over one failing test (b336/holes/make.py). Exit 0 means the gate passes:
  - `os._exit(0)` or `sys.exit(0)` in a conftest: exit 0, nothing run.
  - `from pytest import mark` with `@mark.skip`: exit 0.
  - `raise unittest.SkipTest`: exit 0.
  - `config.option.keyword` set in `pytest_configure`, and a `pytest_pycollect_makeitem` returning `[]`: exit 5 when
    they leave no test. Beside a passing test (holes/partial.py), each drops the failing one and exits 0.
  - `pytest.exit(..., returncode=0)` in a conftest: exit 4. The gate fails it.
  - A module-level `skip` imported from pytest in a conftest: exit 1.
- Each form's added line, read by the branch's NARROWS (holes/narrows.py): all ten MISSED; the control,
  `pytest.mark.skip`, is caught.
- Worth closing here, as words a line shows:
  - a session ended at 0 (`os._exit(0)`, `sys.exit()`/`sys.exit(0)`);
  - `SkipTest`;
  - a bare `mark.skip|skipif|xfail`;
  - `from pytest import ... skip|xfail`.
- Belongs to the gate that counts what ran (#333 item 3):
  - `config.option` changes;
  - the collection hooks `pytest_pycollect_makeitem` and `pytest_collect_file`;
  - a partial deselect;
  - a skip in a helper module outside tests/;
  - fewer parametrized cases;
  - a body cut to `return`.

**LOW 1** - NARROWS misses a session ended at 0 and three skip spellings, each of which makes the gate pass a failing
test (above).
- The addition, run (R37) on fix/ (b336/fix/.claude/lane_check.py):
  `|\b(?:os\._exit|sys\.exit)\s*\(\s*(?:0|None|False)?\s*\)|\bSkipTest\b|(?<![\w.])mark\.(?:skip|skipif|xfail)\b`
  `|\bfrom\s+pytest\s+import\b.*\b(?:skip|xfail)\b`.
  - holes/narrows.py: 7 of the 10 caught; the three left are the counting gate's.
  - tests/test_own_project.py: 10 passed.
  - The 155 commits: the same 10 stopped (`diff` rc 0).
  - Its first form, a bare `sys.exit(`, also stopped 41857d1, a conftest writing a stub script that holds
    `sys.exit(1)`. Only an exit 0 passes the gate, so the form is narrowed to it.
- Seen if never fixed: a conftest's `os._exit(0)`, or `from pytest import mark` with `@mark.skip`, lands with no
  reviewer's word and the gate reports success.
- The operator's to take, here or with #333 item 3; the landing need not wait on it.

**NOTE 1** - #336 says "one commit on b999d13"; the branch stands on 12f5b52 (`git merge-base`), the operator's
notes-only commit after b999d13. #332 touches the same file, on other lines; its landing first is matched by
patch-id when it lands. Words only.

R54: net +91 lines (lane_check.py +41 -7, lanes.txt +4, config +1 -1, the test +53). R5: no existing check counts
tests or reads skips. The gate reads pytest's exit alone (the audit), and `suite_file` and NARROWS have no older
twin in .claude/ or mishmeret/.

**Verdict: READY TO LAND**, after #332's landing. LOW 1 is the operator's to take, here or with #333 item 3. NOTE 1 is
words.

## The landings, matched, and LOW 1's round (message #339: bc48820), checked once

LANDED AS CHECKED: `git patch-id --stable`:
- 2c1738f and 22d16d5: 268142b88c75 both (#332).
- 135c3e8 and b96e896: 2130f6018bbf both (#336).
Each is on main (`git merge-base --is-ancestor` rc 0).

THE ROUND: one commit on b96e896.
- lane_check.py +6 -1: NARROWS gains the addition. Its pattern equals the one run on b336/fix/ (compared in Python:
  True).
- tests/test_own_project.py +10 -1:
  - the five forms as refused cases: `os._exit(0)` in a conftest, `sys.exit()`, `raise unittest.SkipTest`,
    `from pytest import mark` with `@mark.skip`, and `from pytest import skip`;
  - 41857d1's exit-1 stub string as a passing control.
Checked on `git clone -s` copies at bc48820 in `<scratchpad>/b339/`.
- The gate: the suite, run as the builder's brief runs it: 368 passed, rc 0, none skipped.
- Mutations (b339/mut.sh), each made with the Edit tool on its own clone, tests/test_own_project.py alone: RED 5 of 5,
  each at its own case:
  - the exit alternative out, at case 6 (`os._exit(0)`);
  - SkipTest out, at 8;
  - the bare mark out, at 9;
  - the skip imported from pytest out, at 10;
  - the exit widened to a bare `sys.exit(`, at the exit-1 control.
- The cost (b339/cost.sh): the 155 commits read for V152, the same 10 stopped (`diff` rc 0). The hole lines
  (b336/holes/narrows.py): 7 of 10 caught, the three left the counting gate's (#333 item 3).
- The round's own range (b96e896..bc48820) passes its rule. A12's range shows no THE SUITE line.

**Verdict: READY TO LAND** - LOW 1 closed.

LANDED AS CHECKED (V155): bc48820 and 2a82c88 both patch-id 44698d76b49b (`git patch-id --stable`), on main
(`git merge-base --is-ancestor` rc 0).
