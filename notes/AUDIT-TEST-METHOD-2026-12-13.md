# The test methodology audit (2026-12-13): validated, and where each finding went

The audit: a read-only audit of this repository at a5059ea and of the first project at its pin 93798aa, handed to the
operator by the reviewer through ~/Downloads ("Mishmeret test methodology audit.md", not committed: it reads a private
repository) with the words "validate findings then act on them". Read again at main 12f5b52 by mishmeret-operator
(O13); each Category 1 claim below was read in the code, and the ones marked "probed" were run on a scratch copy.

## What holds at 12f5b52

| # | Finding | Read at 12f5b52 | Goes to |
| --- | --- | --- | --- |
| 1a | No check that the verifier VERIFIED a code landing | land.py uses VERIFIER only in two messages (lines 391, 466) | architect, then builder |
| 1b | The config's operator line "lands what the verifier passed" | stale: each role lands its own | operator: 135c3e8 |
| 1c | The verifier's brief says "rule 45"; the review skill's R45 is about cuts | holds (brief :35, SKILL.md :142) | verifier |
| 1d | R7's escapes record has no home here | no escapes file tracked | architect |
| 1e | role_guard.py's docstring: other roles land "with git merge --ff-only" | holds (:13) | builder |
| 1f | land.py's docstring names tools/land.py and the first project's roles | holds (:3-20) | builder |
| 1g | The plan check reads only the first heading | holds (lane_check.py) | not acted on: Category 2 value |
| 2 | The gate reads pytest's exit status alone: a skip-all conftest, an addopts, a deleted test pass | probed: a skip-all conftest over a failing test exits 0 | operator (lane check): 135c3e8; architect (a gate that counts) |
| 2 | `--tests=--version` and `--collect-only` pass a code commit with no test run | holds: only exit 5 is refused (land.py :316); probed: `--version` exits 0 | architect, then builder |
| 2 | A subprocess commit and fast-forward of main pass the guard and the ref hook | holds: the guard's own limit (role_guard.py :26-30); may_move lets any role fast-forward main (:833) | architect, then builder |
| 2 | The gate's pytest has no time limit | holds (run_pytest) | the builder's queue: the timeout manager |
| 2 | The ref hook's symbolic-ref cover depends on git's version | not probed here (git here is the one it was measured on) | architect |
| 3 | The first project: same engine; its builder may edit tools/land.py; its gate is 5 files | not read here (another project's tree) | girsa-operator, through the reviewer |
| 4 | The method written in one place; planted-fault drills; escapes as the metric | Category 2 | architect |
| 7 | The verifier's brief and the review skill in the builder's lane | holds (lanes.txt) | operator: 135c3e8 |

## Done in the operator's lane (135c3e8, on branch operator-suite-check, to the verifier)

The lane check fails, at each commit and over a landing's range, on an added line of a test file or a pytest config
file that skips a test or narrows what pytest collects, and on fewer test functions than before - each passed only with
the reviewer's words (`--because`). Over the 155 commits here that touched tests: 10 would have needed them, each a
real skip for an absent tool; none for fewer tests. Not caught by it: a test body cut to `return`, a weakened assert.
The verifier's brief and the review skill left the builder's lane. The config's operator line corrected.
