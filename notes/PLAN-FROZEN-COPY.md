## The case

mishmeret-operator's #642 (girsa-operator's #641, MEDIUM): land.py's frozen gate copies the main tree whole with
`cp -c -R` (mishmeret/land.py, `_frozen_gate`), `check=True`. A file that vanishes mid-copy fails the copy, so the gate
after a merge never runs: a traceback, rc 1, after LANDED and the release. Seen in Girsa on 12-15 (its #6921, a
landing d8d8f18b..3ba92ec7): `cp: scratch/operator/rings.txt.76335: No such file or directory` - the temp of the
watch's own ring record, written by a temp and a rename. Every ring races every code landing, in any project.

THE MEASURE, on a prototype (the scratch folder; macOS, APFS): a copy of `mishmeret/` with a loop beside it writing
`scratch/operator/rings.txt.<i>` and renaming it over `rings.txt`, as the watch does, and `cp -c -R` of the folder 100
times:

- main's copy: 22 of 100 failed, each line `cp: <copy>/scratch/operator/rings.txt.<i>: clonefile failed: No such file
  or directory`.
- the fix below, 100 again: 23 copies met a vanished temp, each taken; 0 copies missing a file of the source (the
  temps aside).

`cp -R` goes on past a file it cannot copy and exits 1 at the end, so the rest of the copy is whole.

## The fix

The copy's failure is taken when every line `cp` wrote says "No such file or directory" of a path, in the copy or in
the main tree, whose file no longer exists in the main tree. Any other line - another error, or a missing file that is
there again - fails it as now, its words in the refusal. The copied set then differs from the main tree only by files
already gone. The function's own rule holds: a vanished TRACKED file is a deletion, so `_uncommitted` lists it and the
compare after the copy covers it, as it covers any uncommitted tracked file. An untracked temp is neither, and the gate
does not read it.

`cp` runs with `LC_ALL=C` (the architect's #803): the words the rule reads are the C library's, and the locale of
whoever runs land.py would change them. The path no longer in the main tree is what decides; it needs no words.

`cp` writes the error in two forms, and the rule reads both (the verifier's LOW 1, #805): the copy's path with
"clonefile failed:" (the prototype's 22), and the SOURCE path without it - a file listed, then gone before it was
read: Girsa's report and the verifier's own prototype (1 of 200 copies), the form seen in a landing.

Not taken, girsa-operator's other two options: a retry - it makes the race rarer and gives any other error a second
chance too, where the rule removes the class and every other error still fails (the architect's #807; the 22% is my
loop's rate, not the watch's one temp a minute - the verifier's NOTE 1); copying only tracked files plus the data the
gate reads (the copy is whole by design, PLAN-FROZEN-GATE.md, so the gate sees what the review server serves).

Linux's `shutil.copytree` branch is left as is: untried there (the code's own note), and its error type differs.

## Files

- mishmeret/land.py: `_frozen_gate`'s copy - `cp` without `check=True`, its stderr read by the rule above; a line of
  the files taken as gone.
- tests/test_guard.py: beside the frozen gate's test - a `cp` stand-in first on PATH runs the real copy and reports a
  vanished file, the source path's form first, then the copy's: taken, the gate runs and the line names it; reporting
  a file still there: refused; another error: refused; the stand-in sees `LC_ALL=C`.
- notes/frozen-copy/mutations.json, its rows each RED; the drill's manifest entry (`--because` Board #80 A).
- docs/REFERENCE.md: the frozen gate's sentence, if it names the copy (it does not today: none added then).

## BUILT (on READY, #805; the architect's #803 and #807)

- mishmeret/land.py: `_copy_whole(src, dst)` - `cp -c -R` under `LC_ALL=C`; on a non-zero exit each stderr line
  must fullmatch `cp: <path>: [clonefile failed: ]No such file or directory`, its path under SRC or DST, the file no
  longer in SRC; else Refused with cp's words. `_frozen_gate` prints the files taken as gone. `import re`.
- tests/test_guard.py, test_the_gate_after_a_landing_takes_a_copy_past_a_file_gone_mid_copy (skipped off macOS):
  both forms taken, the gate run on a copy holding the rest, the line said, `LC_ALL=C` seen under a French locale;
  refused - a file there again in each form, another error beside a gone one, a path in neither tree, a line with
  more words; no gate after a refusal; a clean copy says nothing.
- THE MEASURE AGAIN, through the built `_copy_whole` with the real cp beside the churn loop: 100 copies, 26 taken
  past a gone file, 0 missing a file of the source.
- notes/frozen-copy/mutations.json, `tests/test_guard.py -k mid_copy -q -x`: BASELINE passed, f1-f7 RED. Its
  manifest entry.
- THE ROUND (#825, NOT YET on MEDIUM 1): a cp failing WITHOUT A WORD - exit 1 silent, or killed - was taken as whole,
  the loop never running (main's check=True refused both). Now a non-zero exit with no file taken as gone is refused,
  "cp exited N, saying nothing"; the test's stand-in exits 1 silent and kills itself, and no gate runs. NIT 1: a path
  beside the source's (its name and more) tested. Rows f8 (the guard out) and f9 (the probe q1): the 9 rows RED.
  Rebased onto main 99f7294; the manifest's conflict with the corner word's entry resolved by hand, both kept.
