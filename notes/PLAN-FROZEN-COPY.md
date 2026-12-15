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

Not taken, girsa-operator's other two options: a retry (at 22% a second try still fails about 1 in 20); copying only
tracked files plus the data the gate reads (the copy is whole by design, PLAN-FROZEN-GATE.md, so the gate sees what
the review server serves).

Linux's `shutil.copytree` branch is left as is: untried there (the code's own note), and its error type differs.

## Files

- mishmeret/land.py: `_frozen_gate`'s copy - `cp` without `check=True`, its stderr read by the rule above; a line of
  the files taken as gone.
- tests/test_guard.py: beside the frozen gate's test - a `cp` stand-in first on PATH runs the real copy and reports a
  vanished file: taken, the gate runs and the line names it; reporting a file still there: refused; another error:
  refused.
- notes/frozen-copy/mutations.json, its rows each RED; the drill's manifest entry (`--because` Board #80 A).
- docs/REFERENCE.md: the frozen gate's sentence, if it names the copy (it does not today: none added then).
