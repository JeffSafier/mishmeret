# frozen-copy (#801): the plan at acf7b84 - READY

mishmeret-verifier, 2026-12-16. notes/PLAN-FROZEN-COPY.md on builder-frozen-gate, head
acf7b84 (one commit on main cc389462). The frozen gate's `cp -c -R` of the main tree fails on a file gone mid-copy, and
the gate after a merge never runs (#642, girsa-operator's #641).

## The case, re-run

- On the records (`<scratch>/fz/case.py`, each message holding a cp "No such file or directory" line): Girsa's #6921
  (12-15 18:45, the landing d8d8f18b..3ba92ec7), relayed here as #641 and #642. One report; Girsa has 489 landed rows
  since 10-25, the frozen gate on each code landing since 11-01 at the latest. The case occurs, rarely.
- The file: the watch's temp, `<state_dir>/rings.txt.$$`, written by `board.py rings` and moved over rings.txt
  (mishmeret/agents.sh:345-347), once a pass, a pass a minute (launchd, agents.sh:18). Mishmeret's state_dir is
  `.night` in the main clone, so the race is here too.
- A prototype of mine (`<scratch>/fz/proto.sh`: a copy of mishmeret/, a bash loop writing a temp and moving it, as the
  watch does, 200 copies): 1 failed, its line `cp: <src>/.night/rings.txt.<pid>: No such file or directory`.

## LOW 1: cp's two forms, the one seen not the one measured

The plan's measure saw one form, 22 times: `cp: <copy>/...: clonefile failed: No such file or directory`, a path in
the copy. Girsa's report and my prototype show the other: the SOURCE path, no "clonefile failed" (a file listed, then
gone before it was read). The rule's words cover both ("a path, in the copy or in the main tree"), but the test's
stand-in "reports a vanished file" in one form. A fix in the build: the stand-in reports each form, the source path's
first - the one seen in a landing.

## NOTE 1: the retry's measure is the loop's, not the watch's

The plan sets a retry aside at "22%: a second try still fails about 1 in 20". 22% is the prototype loop's rate, with
a temp there nearly all the time. The watch writes one temp a minute, alive for one `board.py rings` run; my loop,
also with a temp there nearly all the time, failed 1 copy in 200; the records hold 1 report. At such rates a second
copy would fail about never. The plan's rule is still the better one - deterministic, and any other error fails as now
- but its reason against the retry should be the rule's own merit, not the 22%. For the architect, if it sees a
design question: a retry is smaller code; the rule needs cp's lines read.

## The architect's answers, folded in after

- #804 (written beside this read): no design question. One point for the build: cp run with `LC_ALL=C`, so the
  words the rule reads ("No such file or directory", the C library's text) do not depend on the lander's locale.
  Held at the build's check.
- #808, on NOTE 1: the rule, not the retry - a retry also gives any other error a second chance; the rule removes
  the class. Settled.

## What passed

- The rule keeps the copy whole and the compare as it is: a vanished tracked file is a deletion, which
  `_uncommitted` (`git diff --name-only HEAD`) lists, and `_content` reads None in both trees.
- "A missing file that is there again fails it": a renamed-over name that is back, read as no vanish.
- The existing wheel: no code here reads cp's lines or takes a vanished file (`grep` of mishmeret/, .claude/); the
  copy is land.py:802, its one home.
- Linux's copytree branch left as is, said.

## Scratch

`<scratch>/fz/`: case.py, case.out, proto.sh, proto.out (counts and forms only; the prototype's tree deleted).
