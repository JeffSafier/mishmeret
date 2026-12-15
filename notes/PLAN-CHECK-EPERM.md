# check.py: a kill refused EPERM is no 126 (Board #82 A)

The audit's finding 8 (notes/design/audit-2026-12-15.md, "Found since: 8"; the architect's #638; #633, #637), its
turn Board #82 A (after the Norm fix; the operator's #674: next, before the audit's findings 1, 3, 4). The fix is the
finding's own, as the reviewer's answer gave it: the kills take PermissionError too; 126 kept for a command that
cannot start; a test. No plan review before the build: the design is the finding's.

## The case

On macOS `killpg` on a group whose members are exiting fails EPERM, not ESRCH (the architect measured 63 in 200 right
after SIGTERM, 1 in 200 after the wait). run_to_log's three kills caught only ProcessLookupError, so the
PermissionError, raised inside the time-out's handler, reached the outer `except OSError` meant for a command that
cannot start: 126. The operator's landing gate on 0c6ff08 (#635) failed so: its log "check.py: timed out after 1 s:
its process group killed" / "check.py: [Errno 1] Operation not permitted". The new test on main's check.py gives
that log and 126 (rc 1).

## The build

- mishmeret/check.py: `GONE = (ProcessLookupError, PermissionError)`, caught by `_kill_now`, `_kill_group`'s
  SIGTERM/SIGKILL and its survivor probe (an exiting process writes nothing). The `except FileNotFoundError` (127)
  and `except OSError` (126) hold the `Popen` call alone: an error after the start is not "cannot start".
- tests/test_check.py, `test_a_kill_refused_eperm_by_an_exiting_group_is_no_126`: a stub `os.killpg` refusing the
  SIGKILL and the probe with PermissionError - a time-out still 124, said, no "not permitted"; a stop's kill refused
  so (STOPPING set) no 126, the command's own 0; a script with no execute bit still 126.
- docs/REFERENCE.md: the time limit's 124 and the EPERM taken as done; the wrapper hole's 157-wide line rewrapped
  (the verifier's aside, #653).
- notes/check-eperm/mutations.json, 5 rows through main's mutate.py, `tests/test_check.py -k "eperm or time_limit or
  stop"`: BASELINE passed, 5 RED. The drill's manifest (.claude/skills/mutation-drill/, on builder-mutation-drill)
  gains this file's entry at whichever of the two lands second.

## Left, said

- The suite's check logs left in the temporary folder (the finding's "not counted": 1,846 `check-*.log`), from tests
  that give run_to_log no log path: not this fix.
