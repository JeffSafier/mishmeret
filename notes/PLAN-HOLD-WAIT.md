# A move of main waits for another role's hold (#480, Board #66 A)

## The case

A code landing holds main on the Board for its gate, then merges only if main has not moved meanwhile; else it is
refused ("HEAD or main moved while the gate ran") and its gate is thrown away. Two of land.py's paths move main
without reading that hold: a notes commit in the main tree (`commit ROLE notes`, where `where.in_main`), and a notes
landing from a worktree (`land ROLE notes`, which skips `_held`). A code commit in the main tree and a code landing
already take the hold, and `board.hold` refuses while another role holds it.

THE RECORD (main's reflog against the Board's hold and release rows; scratch hw/cost.py, from the main clone):
- 123 holds since 2026-12-01 16:26: 82 ended in the holder's own merge, 41 in none.
- 28 holds saw another role move main before the holder's merge, and all 28 ended in no merge (the landing refused
  and run again): 16 of the builder's, 12 of the operator's, 117 minutes of hold between them.
- The 37 moves inside them: 33 merges of a branch (notes landings - the verifier's and the architect's, one of the
  builder's) and 4 commits in the main tree (all the operator's). #66 named the main-tree commit; the notes landing
  is nine moves in ten.
- A move after the holder's merge costs nothing (its gate is done): not counted. Committer dates mislead here (a
  landing's rebase stamps its own commits inside its own hold), so the count reads the reflog, not `git log`.
- No prototype measure beyond this count: the fix is one check on two paths; the record says how often it would
  have refused (37 moves) and what that saves (28 gates). Its test and mutation rows come with the build.

## The design

1. `_another_holds(role)` in land.py: board.held(); when another role holds main, the refusal in `hold`'s own words
   - "main is held by R since T (why) - wait for its release, then run this again"; else None. A Board that cannot
   be read: None, said in a line (as today, the move goes on).
2. A notes commit in the main tree: refused by (1), checked inside the main tree's lock at "committing", right
   before `git commit` - nothing staged is left (the refusal goes through the unstaging path, as every refusal).
3. A notes landing: refused by (1) inside the main tree's lock, before the merge, beside the "HEAD or main moved"
   check.
4. THE RACE LEFT, CLOSED: a code landing reads main's tip under the main tree's lock, after taking the hold. A
   notes move checks the hold and merges under that lock, so either it sees the hold and refuses, or it merges
   before the landing reads its tip - which then includes it.
5. The holder's own moves pass: the operator holding main by hand still commits its notes in the main tree.

A QUESTION FOR THE ARCHITECT: refuse (#66's words, and `land`'s and `hold`'s today) or wait for the release (with a
limit)? Mine: refuse. A notes move costs seconds to run again; a wait leaves a session's command blocked for a gate's
minutes, wants a limit and a stop's handling, and hides from the role that main was held.

## Files

- mishmeret/land.py: (1)-(4).
- tests/test_guard.py: a notes commit in the main tree and a notes landing, each refused under another role's hold
  (main unmoved, nothing staged, the holder named), each let through under the role's own hold and under none; a
  code landing reads the tip under the lock.
- notes/hold-wait/mutations.json: each check taken out, RED.
- docs/REFERENCE.md: land.py's paragraph on the hold.
- .claude/skills/mutation-drill/manifest.json (Board #80 A): the rows' entry.
- notes/PLAN-HOLD-WAIT.md (this), notes/LOG.md, notes/STATE-mishmeret-builder.md.

## Not in it

- The verdict matched on changed lines alone (#812): NOT TO BUILD (the architect's #824).
- A role's own hand commit outside land.py: the guard already sends every commit through land.py.
