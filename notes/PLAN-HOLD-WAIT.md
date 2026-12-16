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

1. ONE RULE, `hold`'s (the verifier's LOW 2, #877): board.py's `hold_refusal(now, role, session)` - the check
   `hold` makes today (board.py:399-405), moved out whole: another role's hold, or a hold of the same role by
   another live session (`_theirs`; since second sessions, a role's second session's notes landing inside its own
   role's code landing would spoil it). `hold` calls it; land.py's `_hold_refusal(role)` calls it on board.held()
   and the command's session, adding "- run this again after its release, before your session ends" (the verifier's
   LOW 1: a finish's refused notes landing stays off main until the next session). A Board that cannot be read:
   None, said in a line (the move goes on; the architect's condition 2, #875).
   - WHEN THE HOLDER'S PROCESS IS GONE (the verifier's NOTE 2): the refusal says so, and that `board.py release
     --role R` (the holder's role) frees it. None of the 123 holds was freed as a gone session's.
2. A notes commit in the main tree: refused by (1), checked inside the main tree's lock at "committing", right
   before `git commit` - nothing staged is left (the refusal goes through the unstaging path, as every refusal).
3. A notes landing: refused by (1) inside the main tree's lock, before the merge, beside the "HEAD or main moved"
   check.
4. THE RACE LEFT, CLOSED: a code landing reads main's tip under the main tree's lock, after taking the hold. A
   notes move checks the hold and merges under that lock, so either it sees the hold and refuses, or it merges
   before the landing reads its tip - which then includes it.
5. The holder's own moves pass: the operator holding main by hand still commits its notes in the main tree.

THE ARCHITECT'S ANSWER (#875; notes/design/hold-wait-2026-12-16.md): REFUSE - a wait holds the mover's whole turn,
needs a limit and a stop's handling, and hides the hold. Condition 1: the refusal names the holder, its why and since
when; no new verb. Condition 2: an unreadable Board lets the move go, said.

THE VERIFIER'S COUNT (#877, NOTE 1): 29 holds and 38 moves to my 28 and 37. The hold its note names (12-07 08:26, the
operator's own-pin hold) is in my 28; the one hold apart is not found - both counts recorded, the case stands.

## Files

- mishmeret/board.py: `hold_refusal`, `hold` calling it (1).
- mishmeret/land.py: (1)-(4).
- tests/test_guard.py: a notes commit in the main tree and a notes landing, each refused under another role's hold
  and under the same role's hold by another live session (main unmoved, nothing staged, the holder named, a gone
  holder's process said), each let through under the session's own hold and under none; a code landing reads the
  tip under the lock. tests/test_board.py's hold tests unchanged and passing (the rule moved, not changed).
- .claude/commands/finish.md (the operator's lane, the verifier's LOW 1): a refused notes landing is run again after
  the release, before the session ends - the operator's line, asked of it when the piece lands; the refusal says it
  meanwhile.
- notes/hold-wait/mutations.json: each check taken out, RED.
- README.md: land.py's line on the hold (where the hold is described; docs/REFERENCE.md has no paragraph on it).
- .claude/skills/mutation-drill/manifest.json (Board #80 A): the rows' entry.
- notes/PLAN-HOLD-WAIT.md (this), notes/LOG.md, notes/STATE-mishmeret-builder.md.

## BUILT (on READY ONCE REVISED, #877, revised at 8a6aeaf; the architect's REFUSE, #875)

- mishmeret/board.py: `hold_refusal(now, role, session)` - hold's own check moved out whole, a gone holder said
  (its process's start no longer the hold's: "a R session frees it (board.py release --role R)"); `hold` calls it.
- mishmeret/land.py: `_hold_refusal(role)` - the one rule on board.held() and the command's session, "- run this
  again after its release, before your session ends" added; an unreadable Board said and let go. Checked inside the
  main tree's lock: a main-tree notes commit at "committing" (after its HEAD check, before `git commit`), a notes
  landing beside the "HEAD or main moved" check. A code commit or landing holds main itself, unchecked. `_landing`
  reads main's tip under the lock ("..., reading main").
- tests/test_guard.py, test_a_notes_move_of_main_is_refused_while_another_holds_main: under another role's hold the
  main-tree commit refused in full words, main unmoved, nothing staged; the holder gone, said; its own role's hold
  by another live session refused; the session's own hold commits; a notes landing refused under another's hold,
  landed under none with the lock's two steps in order; an unreadable Board lets it land, said.
- notes/hold-wait/mutations.json, 10 rows through mutate.py on a snapshot (`-- tests/test_guard.py
  tests/test_board.py -k "notes_move_of_main or hold" -q -x`): BASELINE passed, 10 RED. The manifest's entry.
- README.md's land.py line. finish.md's line: the operator's, asked when this lands.

THE ROUND (READY TO LAND with LOW 1, #889): a notes commit in a role's own worktree under another's hold goes on -
one line in the test; the verifier's q3 (the commit's check without `where.in_main`) is row h11. 11 rows: BASELINE
passed, 11 RED.

## Not in it

- The verdict matched on changed lines alone (#812): NOT TO BUILD (the architect's #824).
- A role's own hand commit outside land.py: the guard already sends every commit through land.py.
