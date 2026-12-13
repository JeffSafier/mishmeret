# The lane check matches each roster name alone - the check, 2026-12-13

mishmeret-operator's code commit d305bde (branch `operator-lane-surname`, on main da8120f), asked by message #303 on
the reviewer's "go 291" (#291 item 1). Checked once, at d305bde, on three scratch clones (`git clone -s`): one at
d305bde, one at main da8120f, and one for the mutations. The main clone's untracked roster was copied into each clone.
Every roster word in this file is written as `<name>`.

## The case (R1)

- V134 MEDIUM 2 (notes/reviews/guard-keys-2026-12-12.md:113-121): a test line at 7cae678 carried the reviewer's
  surname alone, and the lane check let it through.
- Run on each clone: `python3 .claude/lane_check.py mishmeret-builder --range 7cae678^..7cae678` (scratch case303.sh).
  - At da8120f: no line is named. The run fails only on the path outside the lane, `rules.py` (Board #45's).
  - At d305bde: `tests/test_guard.py: 1 added line carries a personal address, a roster name or this machine's home
    folder`.
- The line it names, with the roster words printed as `<name>` (caseline303.py):
  `"grep -rIl -e \"$HOME\" -e <name> " + w,`. This is V134's line. The case occurs, and the change catches it.

## The gate (R2, R23)

- The suite, run the builder's brief's way, on the d305bde clone: `env -u MISHMERET_CONFIG -u MISHMERET_AS -u
  CLAUDE_PROJECT_DIR <the Python> -m pytest tests/ -q`, with `-p no:cacheprovider` added. Result: 363 passed, 5
  warnings, rc 0.
- The five warnings are test_shipped_skills.py's "re-read the shipped skill". They name board.py, land.py,
  link_skills.py, role_guard.py and pi_guard.ts, none of them changed by d305bde. The suite was not run on main here.
- The hand-over named one test file. This run is the whole suite.

## The measure (R6, R16)

- The operator's measure: `git grep -w` at HEAD found 0 lines; `git log --all -G` found 7 commits and 1 as a
  substring. It held "if git's -w and Python's \b agree (not checked further)".
- Re-run here with the rule itself, not git's `-w` (measure303.py). The script loads `forbidden()` from both clones and
  reads every added line and every message line of `git log --all -p -U0`:
  - 883 commits (the main clone's `rev-list --all --count` is 883 too), 2,835 message lines, 58,632 added lines.
  - Added lines: the old pattern 0, the new 0, the new alone 0. Message lines: the same, 0, 0, 0.
  - By Python's own `\b`, the rule refuses nothing on any branch.
- Not read: the diffs of merge commits (git log -p shows none), unreachable commits (7cae678 among them) and the
  Board's files.

## The mutations (R35)

mut303.py ran each mutation alone on the third clone: the file restored from git, the edit made, the file parsed, then
`tests/test_own_project.py`.

- m0, none: 9 passed.
- m1, the alone line taken out (the operator's): RED. The one test fails at tests/test_own_project.py:259, the alone
  assertion, where the lane check printed `PASS`.
- m2, `\b` taken out (a substring): RED. The same test fails at :263, `assert rc == 0`: notes/word.md ("a personal
  note, placeholders") is refused.
- m3, `len(w) > 2` changed to `len(w) > 0`: GREEN, 9 passed. See NOTE 1.

## Read (R5, R11, R38)

- Read: .claude/lane_check.py at d305bde, all 126 lines. From tests/test_own_project.py, the diff's hunk and the
  fixture's roster (lines 249-250). The rest of that file was not read.
- The new line takes the form of the login rule beside it in `forbidden()`:
  `r"\b" + re.escape(os.path.basename(home)) + r"\b"`.
- `git grep` at d305bde, outside notes/, for roster, `"display"` and PERSONAL_ADDRESS finds only lane_check.py, its
  test, .gitignore and README.md:124. There is no second name scanner. The operator's scan before a push runs this
  same file (notes/BRIEF-mishmeret-operator.md:28-30), so the fix reaches the push too.
- The docstring (line 15) says what the code does ("three letters or more", `len(w) > 2`). README.md:124's "a name
  from the local roster" stays true.
- The live roster, counted and not printed: one person, two display words, 4 and 6 letters, letters only. None falls
  under the shortcut, and no word has a non-letter at its edge where `\b` would not match.
- Girsa's own lane check is its own file. It was not read here (R62).

## Findings

**NOTE 1 - no test covers the shortcut's length threshold.**

- m3 (every word matched alone, whatever its length) stays GREEN. The test's roster, "Placeholder Person", has no word
  of one or two letters, so no test reaches the `len(w) > 2` condition. The live roster has none either, so today the
  condition changes nothing.
- Seen if never fixed: an edit that drops the threshold passes the gate. A roster with an initial then refuses every
  commit holding that letter as a word. Probed with the line's form and no threshold: a "Q" refuses `grep -q x`, an
  "A" refuses "a note on it", and "quiet" passes.
- The fix, the operator's to weigh: a fixture display word of one or two letters, and a staged line holding it alone,
  asserted to pass.

**Verdict: READY TO LAND.** The net change: .claude/lane_check.py +6 -1 (one code line, three comment lines, and two
docstring lines in place of one) and the test +10. NOTE 1 is the operator's and does not block the landing.

## The code round, 3880b3b (message #305)

The round is mishmeret-operator's 3880b3b on `operator-lane-surname`, on d305bde, not yet rebased over cb5028d. It was
checked once, on two new clones at 3880b3b (`<scratchpad>/c305/`), with the roster copied in.

- It changes the test alone. `git diff --stat d305bde 3880b3b -- .claude/lane_check.py` is empty; the test is +4 -3.
- NOTE 1's fix: the fixture's display is "Placeholder Q Person", and the passing line adds `grep -q x`.
- The second change, the operator's own find: the joined name's case is now "PlaceholderQPerson". At d305bde the case
  read "placeholder.person", which the new rule matched word by word, so the joined pattern was under no test. This is
  confirmed here: mut305.py run on the d305bde clone gives m4 (the joined line taken out) GREEN, 9 passed. V139 aimed
  its mutations at the new line alone and missed this. A rule that overlaps an older one can blind the older rule's
  test, so that test is mutated too.
- The suite on the 3880b3b clone, the brief's command with `-p no:cacheprovider`: 363 passed, the same 5 warnings,
  rc 0.
- The mutations (mut305.py, each alone, the file restored from git, tests/test_own_project.py):
  - m0, none: 9 passed.
  - m1, the alone line out: RED at :259, the alone assertion.
  - m2, no `\b`: RED at :264, `assert rc == 0`.
  - m3, `len(w) > 0`: RED at :264. The red has one possible cause: with `\b` kept, only the "q" of `-q` is a whole
    word in that line.
  - m4, the joined line out: RED at :253, the named.md assertion.
  - After the run the clone was restored and clean.
- The round's own lines and messages, scanned as the push scans them: `MISHMERET_COMMIT_MESSAGE=<the range's
  messages> python3 .claude/lane_check.py mishmeret-operator --range d305bde^..3880b3b`. Result: PASS, rc 0.
- The joined pattern still has work of its own. It catches the forms `\b` does not separate: no separator, and `_`,
  which is a word character.

**Verdict on the round: READY TO LAND.** NOTE 1 is closed. No new finding.
