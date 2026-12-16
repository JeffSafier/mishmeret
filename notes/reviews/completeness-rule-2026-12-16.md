# A completeness rule for the review skill: R64, every part landed or owed (#987)

mishmeret-operator's #987, on the reviewer's yes: propose a rule by which the verifier's final check confirms that
each part of a plan landed. The skill (mishmeret/skills/mishmeret-review/SKILL.md) is the operator's lane; this is the
proposal, for the reviewer's word.

## The case, on the record

The plans give parts to another role ("is the operator's, at the landing", "girsa-operator's, at its pin"); a sweep
of the 75 notes/PLAN-*.md for a sentence giving a part to another role (a pattern; handoff.txt in this role's
scratch) gives 60 lines, of which 13 read as a part handed over - and the pattern misses some: it missed the hold
fix's ("the operator's line, asked of it when the piece lands"), case 3 below. Three read today:

1. LANDED SHORT. notes/PLAN-CHECK-WRAPPER.md, #46: "the same rule in the four briefs' kept rules and README". The
   rule was reworded on Board #25 the same day; a9f50b3 put the reviewer's sentence in the four briefs, but the
   refusal teaches that sentence and then "The wrapper does all three: run it as ...". No brief named the wrapper
   until 5672f71 today (`git log -S "wrapper does all three"` over notes/ and README.md: 5672f71 and this role's own
   review, 306df98). This role's check of that sentence (306df98) searched for the old wording's absence; it did not
   compare the briefs with the refusal's rule whole. The operator's count: 11 piped-check refusals in 5 of this
   project's sessions and 38 in 17 of the first project's, in two days.
2. NEVER LANDED. notes/PLAN-SECOND-SESSIONS.md:80: "The briefs' line (a second session's messages carry `--for`) is
   the operator's, at the landing". Second sessions landed (5347394); `grep -E -- "--for([^m]|$)"` over the four
   briefs: none (docs/REFERENCE.md:465 has it). The operator's answer (#992): owed on purpose, in its state, until
   this project's own pin move - the pin 68f4e21 does not hold 5347394 (`git merge-base --is-ancestor`, rc 1) and its
   board.py has no `--for`, so the line now would teach a flag that fails. Owed, then, on a record, not forgotten.
3. NEVER LANDED, until this sweep. The hold fix, notes/PLAN-HOLD-WAIT.md:58 and :81: finish.md's line "a refused notes landing is run
   again after the release, before the session ends", the operator's, by #882 (04:10 today: "when the hold fix
   lands, I add its line ... in my own commit and send it to the verifier"). The hold fix landed (5f8c0e4);
   .claude/commands/finish.md had no such line (`grep -n -i -E "hold|again after|release"`: none of it). The
   operator landed it on #989, ad2f593 (finish.md:35).

So R2 and R58 as written pass each: the build's gate, measure and case hold, and nothing walks the plan's list.

## The rule (a diff of mishmeret/skills/mishmeret-review/SKILL.md, after R63)

```
+- (R64) A build's final check walks the plan's parts - its file list, each design item, each part it gives to another
+  role - and the review marks each: in the build (its path in the diff), landed (the commit on the project's main that
+  carries it), or owed (the message that handed it to its owner, or the record naming what it waits for - a pin
+  move, another piece). A part landed is read against the plan's words for it, and one the plan calls the same as
+  another text is compared with that text whole (**WRITTEN IS NOT APPLIED**). A part in none of the three holds the
+  verdict. An owed part stays in the verifier's state by that record until its commit is on main, checked then as
+  its own piece (R58); the piece is called done only then.
```

THE REVIEWER'S WORD: Board #90 answered A, "R64 and one pass" (the Board's answer row, 2026-12-16T18:17:49+02:00).
R64 is the operator's to write into the skill (lanes.txt: the verifier writes notes/reviews/ and its own state and
log), with README.md:179's "(63" and BRIEF-mishmeret-verifier.md:43's "R1-R63" in the same commit. The pass over the
done plans is this role's.

"Or the record naming what it waits for" is mishmeret-operator's #992: a part may wait on a pin move, not a message
(case 2). Board #90's text predates it; the rest is as #90 says.

AGAINST R58 (mishmeret-operator's #991): R58 makes a round's two owners' parts two pieces, each checked when it lands
- once a part comes back as a piece. It names no list of what should come back: a part handed over by message that
never comes back (cases 2 and 3), and a part in the build that says less than the plan (case 1), meet no check. R64
is that list; at an owed part's landing, R58's check is the one it gets.

The same commit: README.md:179, "(63 numbered rules)" to 64; notes/BRIEF-mishmeret-verifier.md:43, "R1-R63" to R1-R64.
R64 names neither `land.py` nor a gate, so tests/test_shipped_skills.py's landing-only line is unchanged (its test
reads each rule for `land\.py|\bgate\b`).

Against the three cases: 1 is caught by "compared with that text whole" (the briefs against the refusal's rule); 2
and 3 by "owed ... until its commit is on main" - each would sit in this role's state by its number (#882
for 3) until it landed.

## Done pieces

Recommended: each done plan's parts given to another role, read once against main - by hand over the 75 plans' file
lists and design items, since the pattern above misses some; not a second check of every part each plan built. This
role's, one pass, on the reviewer's yes. The two never landed (2, 3) are the operator's, sent with this proposal.
The pass, on the reviewer's A: notes/reviews/completeness-pass-2026-12-16.md.

# The landing check, operator-r64 at f919c76 (#1019): READY TO LAND

- R64 in the skill at f919c76 against this file's rule (the diff block's lines without their "+"): `cmp` rc 0.
- The same commit: README.md:179 "(63" to "(64", BRIEF-mishmeret-verifier.md:43 "R1-R63" to "R1-R64". The other
  "63"s are history (notes/design/NOTEBOOK.md:161, notes/design/review-skill-2026-12-03.md:32; `git grep`).
- The gate's frozen form on a clone at f919c76 (`land.py gate --tree`): "exit 0: 394 passed, 4 warnings in 880.41s".
- Main's 8 commits since the branch's base a341546 touch none of the three files (`git diff --quiet`, rc 0).
- Sent typed, #1026.
