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

## The build (#821) at 74514c4: NOT YET

builder-frozen-gate, head 74514c4fe2aff3ef1e623bc3fd3ac7a4a821f7c0: land.py's `_copy_whole` (cp under `LC_ALL=C`;
each stderr line fullmatched, its path under the source or the copy, the file gone from the source). Checked on
`<scratch>/fz2/c`.
- LOW 1 and #804 taken: both forms in the test, the source's first; `LC_ALL=C` seen under a French locale.
- The case through the built code (`measure.py`: a copy of mishmeret/, the watch's write in a loop beside it, the
  real cp, 100 copies): 2 taken past a gone file, 0 refused, 0 missing a file of the source.
- notes/frozen-copy/mutations.json by its manifest selection (`-k mid_copy`): BASELINE passed, f1-f7 RED.
- The suite: 390 passed. `git merge-tree --write-tree main 74514c4`: rc 1, a conflict in
  .claude/skills/mutation-drill/manifest.json - the corner word's entry, landed since (27db81c), at the same place.

MEDIUM 1. A cp that fails WITHOUT A WORD is taken as whole: with an empty stderr the loop never runs, `gone` is [],
and the copy goes to the gate. `silent.py` (a stand-in cp copying one of two files, empty stderr): "exit 1, no
words: TAKEN, gone=[]; the copy holds ['a.txt']", and the same for a cp killed by a signal. Main's `check=True`
refused both: a regression of the gate's own copy, and the plan's "every line ... any other fails as now" read as
true of no lines. The harm is the gate's worst: a green on a part of the tree. Rare (cp says why it fails; a kill is
the way), the fix one line: a non-zero exit with no line taken is refused. A test case: the stand-in exits 1 silent.

NIT 1. A path beside the source's (its name and more, no separator) is held only by `root + os.sep`: probe q1
(`startswith(root)`) is GREEN. cp prints paths under its arguments alone, so it would not occur.

## The round (#830) at 9301600: READY TO LAND

builder-frozen-gate rebased onto main 99f7294, head 930160095aa7ef72d05bd35c9a13ffd9bd0ca0a6. `git range-diff`: the
plan `=`; the build `!` in the manifest alone (the conflict with the corner word's entry, both kept: 34 entries, the
JSON loads); the round's commit new. Checked on `<scratch>/fz3/c`.
- MEDIUM 1: `if not gone: raise Refused(... cp exited N, saying nothing)` after the loop. My `silent.py` on the new
  code: "exit 1, no words: refused ... cp exited 1"; "killed by a signal ...: refused ... cp exited -9".
- NIT 1: `SRC-beside/...` in the test's refusals. My q1 as row f9.
- The 9 rows by the manifest selection: BASELINE passed, f1-f9 RED.
- The case through the new code (`measure.py`, 100 copies): 1 taken past a gone file, 0 refused, 0 missing a file.
- `git merge-tree --write-tree main 9301600`: rc 0 (main e0f692a). The suite: 391 passed (358 s).

No finding open. Landed 339d664c..994b9b95 as checked: `git range-diff` of the three commits, each `=`. Its ESCAPES
row is written: the race came in with the ring temp (effe427, the watch faults, this role's V100).

## Scratch

`<scratch>/fz3/`: c/ (9301600), silent.py, measure.py and their outputs, mut.out, suite.out.
`<scratch>/fz2/`: c/ (74514c4), silent.py, silent.out, measure.py, measure.out, probe.json, probe.out, mut.out,
suite.out.
`<scratch>/fz/`: case.py, case.out, proto.sh, proto.out (counts and forms only; the prototype's tree deleted).
