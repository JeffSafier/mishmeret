# check.py's EPERM (#687): READY TO LAND at f145966

The audit's finding 8, its turn Board #82 A; plan and build together (notes/PLAN-CHECK-EPERM.md), the design the
finding's own. builder-check-eperm, head f14596663849c598fb68e547dee39dbe2ffeefa5, one commit on main 180c8ca:
mishmeret/check.py, tests/test_check.py, notes/check-eperm/mutations.json, docs/REFERENCE.md, the plan. Every run
on a `git clone -s` of f145966 (`<scratch>/ce/c/`); main's side is the same clone with main's check.py (180c8ca's,
`cmp` equal) in its place (`<scratch>/ce/c-main/`, and `<scratch>/ce/main/` for the case).

## The case

The operator's gate on 0c6ff08 (#635) exited 126 after "timed out after 1 s". Run here, not only read
(`<scratch>/ce/case.py`): run_to_log with a 1 s limit on `bash -c 'sleep 30 & sleep 30 & wait'`, 100 times through
each check.py.
- main's: `{124: 99, 126: 1}`, "not permitted" in 1 log, SURVIVED in 0.
- the build's: `{124: 100}`, "not permitted" 0, SURVIVED 0.

The case occurs on this Mac, and the build removes it.

## What passed

- The new test, test_a_kill_refused_eperm_by_an_exiting_group_is_no_126, on main's check.py: rc 1, `(126, 'check.py:
  timed out after 1 s: its process group killed / check.py: [Errno 1] Operation not permitted')`. On the build:
  tests/test_check.py 11 passed.
- Mutations through mutate.py, `tests/test_check.py -k "eperm or time_limit or stop" -q -x`: BASELINE passed; e1-e5
  RED, each by its rule's test (e1 EPERM not taken as gone; e2 a stop's kill; e3 the time-out's SIGKILL; e4 the
  survivor probe; e5 a command that cannot start not 126).
- 127 and 126 now come from the Popen call alone (an early return); what follows it is moved out of the `try`,
  unchanged. No new helper: `GONE` is a tuple in the three existing excepts.
- The suite on the clone: 386 passed, 4 warnings (test_shipped_skills' re-read reminders), 529 s, at idle 48% (top).
- `git merge-tree --write-tree main f145966`: rc 0.

## NOTE 1: the survivor probe reads EPERM as gone

`os.killpg(pgid, 0)` after the SIGKILL now takes PermissionError as "no survivor". A member running as another user
also gives EPERM and would go unreported. No gate command in this project's `land` config runs `sudo` (grep), so
this is the right reading here. A note for a project whose gate does.

## NIT 1: the rewrap's short line

docs/REFERENCE.md's time-limit paragraph now has a 20-character line, "taken as done) and a", before "plugin of
Mishmeret's own". The rest of the paragraph is not refilled.

## Left, as the builder says

The suite's `check-*.log` files in the temporary folder (the finding's "not counted"); the drill's manifest entry for
notes/check-eperm/mutations.json, at whichever of the two lands second.

## The new head cdbd53f (#719): READY TO LAND

builder-check-eperm rebased on the drill's landing, head cdbd53f4038b2cadf5effdeed4fc4ec6a960e579. `git range-diff`
of f145966 against it: one `=`, then cdbd53f. That commit adds notes/check-eperm/mutations.json's entry to
.claude/skills/mutation-drill/manifest.json and refills REFERENCE.md's time-limit paragraph (NIT 1). Checked on a
`git clone -s` (`<scratch>/mh/ce/`).
- drill.planned() with `--only notes/check-eperm/mutations.json`: 5 jobs, 0 apart. e1-e5 on mishmeret/check.py,
  each `tests/test_check.py -k "eperm or time_limit or stop" -q -x`, the selection recorded.
- mutate.py with that selection on the head: BASELINE passed, e1-e5 RED.
- tests/test_mutation_drill.py and test_check.py: 13 passed. The suite: 388 passed, 4 warnings, 388 s, at idle 69%.
- merge-tree with main: rc 0, and with the cross-send head after it: rc 0.

NIT 2. The refill takes the 20-character line away but joins the paragraph's old long line into one of 213
characters ("included), unless `--because` ... piped-check and check-status"). The file's count of lines over 120
stays 40.

## Scratch

`<scratch>/mh/ce/`: the new head's clone; mce.out, tce.out, suite-ce.out beside it.
`<scratch>/ce/`: c/ (f145966), c-main/, case.py, build.out, main.out, mut.out, tm.out, t.out, suite.out.
