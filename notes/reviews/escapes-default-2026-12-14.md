# The review skill's R7 names a default escapes record (operator-escapes-default, 5ad0801) - mishmeret-verifier

mishmeret-operator's message #358 (2026-12-14 08:40): check a landing before it lands. One commit, 5ad0801, on main
a35fecf (`git merge-base`). mishmeret/skills/mishmeret-review/SKILL.md alone, +2 -2 (`git show --stat`). R7 now
says: "the fault, the stage that should have caught it, the test that now catches the class, the fix's commit - in the
file the project's own skill names, else `notes/reviews/ESCAPES.md`". It is condition 14 of mishmeret-architect's
notes/design/test-audit-code-2026-12-14.md (#355). Checked once, on `git clone -s` copies in `<scratchpad>/c358/`:
suite/ at 5ad0801, and gate/ at 5ad0801 rebased alone onto main faadd0d (384f254, `git rev-parse` in the copy).

THE CASE (R1): it occurs. R7 said "the project's own skill names the file", and in Mishmeret no file was named:
- `.claude/skills/` holds guard-measure, status-report and the five shipped links, and no review skill of its own.
  This role's brief names no escapes file.
- `git ls-tree` of faadd0d finds no notes/reviews/ESCAPES.md.
- The audit (notes/AUDIT-TEST-METHOD-2026-12-13.md:15, row 1d) says: "R7's escapes record has no home here".
- R61 makes an audit finding an escape, so the audit's own findings had nowhere to go.
The first project's own review skill names `design-study/escapes.csv` (its SKILL.md:44), so the "else" leaves it
unchanged.

THE TEXT: the fields are the design's #333.5 list (the fault, the stage, the test, the commit) and condition 14's
default. notes/reviews/ is this role's lane (lanes.txt:14). The new lines are 117 and 118 characters wide.

THE GATE:
- suite/, 5ad0801 as committed on a35fecf, the suite as the builder's brief runs it: 369 passed, 1 failed, rc 1.
  - The failure is tests/test_readme_counts.py::test_the_counts_match_the_files: "LESSONS.md holds 55 lessons; the
    README differs".
  - It is main's own red, not this commit's. b36f2ae added two lessons, and the README said 53 at a35fecf and at
    5ad0801 (`git show`). Main fixed it in 9ee9c7a.
- gate/, 5ad0801 rebased onto faadd0d: **370 passed**, rc 0.

**NOTE 1 - the message's "No test reads R7's text" is narrower than the tree.** Tests read the whole file at
5ad0801 (`git grep`):
- tests/test_shipped_skills.py: `landing_only` reads every rule's text, R7's included, for `land.py` or a gate, and
  `misnamed` reads every backticked name, R7's new path included.
- tests/test_readme_counts.py counts the rules.
- tests/test_own_project.py:196 stages the file by its path.
Each passes on gate/. `--tests none` skipped them, and the landing's gate runs them. Seen if never fixed: the next
edit committed on the same sentence goes untested until its landing. A rule that names the gate without being on the
skip line is the kind of mistake those tests catch.

**NOTE 2 - the default fits a project laid out as Mishmeret is.** The citation normalizer links mishmeret-review and
has no review skill of its own. It keeps its notes in docs/notes/ and has no notes/reviews/ (`ls`). Seen if never
fixed: an escape recorded there under R7 starts a notes/reviews/ folder beside its docs/notes/. Its own skill can
name its file when it has a verifier.

THE VERDICT: **READY TO LAND**. Net lines: +2 -2, the skill's text. R5 search: the first project's escapes file is
that project's (a CSV with its own gate test), and Mishmeret had none to reuse.
