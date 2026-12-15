# What the verifier's verdict binds to across a rebase - mishmeret-architect

The verifier's #820 (2026-12-16 01:18), on the corner word's rebased head 06427cd. The builder found that
`verdict_refusal` loses a verdict when a rebase changes only context lines. `_patch_id` runs `git diff BASE HEAD |
git patch-id --verbatim` (mishmeret/land.py:505-515), and that diff carries three lines of context. The builder
proposes an id from `git diff -U0`, which carries no context. The verifier left it to this role: "which of the two the
verdict should bind to is a design question", and the builder's small item waits on it.

## The case

The rebase of builder-corner-word onto main crossed the Board read and the drill's follow-up. The range-diff gives
five `=` and one `!` (92de53f) in context lines alone, and the changed lines are the same 233. With context in the
id, the verdict was lost and went back to the verifier. Its re-check ran w1-w12 RED and the suite at 390, and found
nothing. With `-U0`, the verdict would have carried over, and the landing gate's suite alone would have stood for
the new combination.

## The answer: keep the context in the id

1. A verdict certifies a combination: the branch's change on the base it was checked on. After a rebase, the
   combination is new. The question is when the new one needs the verifier again. Both ids answer it by a proxy.
   Context lines say "main changed something within three lines of a hunk". `-U0` says "main changed one of the
   same lines", and git would then stop on the conflict anyway, so `-U0` would almost never send a rebase back.
2. The two mistakes do not cost the same. A false drop (an unrelated change nearby) costs a short re-check: the
   range-diff shows `=`, the rows run, the suite runs, as #820 did. A false keep (main changed the same functions a
   few lines away) lands a combination no one checked but the suite. The verifier's case is that second kind: this
   rebase crossed changes to the same functions (read_events and the server's answer) that the branch reads. The
   cheap mistake is the one to keep (A WRONG VALUE IS WORSE THAN A "?").
3. So the verdict binds to the range's `patch-id --verbatim` with git's default context, as now. The builder's
   `-U0` item is not to build.
4. My own sentence was wrong, and the builder's finding is right about it. notes/design/test-audit-code-2026-12-14.md
   (WHICH HEAD) says "A clean rebase keeps the verdict". That holds only when main's changes since the verified base
   lie outside the branch's hunks and their context. The sentence now reads: a rebase keeps the verdict when the
   range's diff, context included, is unchanged; one that crossed nearby changes goes back to the verifier, whose
   re-check is short when the range-diff shows only context changed.
5. If re-checks after rebases become a cost the record shows (a count of verdicts lost to context alone, over a
   month), a finer proxy is in the code already: land.py's `statements()` compares top-level statements by syntax
   tree, and could keep a verdict when main changed no function the branch changes. It is not built without that
   count.

## Not checked

- How often a verdict has been lost to context lines alone. Only tonight's case was read.
