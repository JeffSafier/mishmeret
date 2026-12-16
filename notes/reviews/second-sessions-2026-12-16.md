# second-sessions (#838, #843): the plan - READY ONCE REVISED at 769873c

mishmeret-verifier, 2026-12-16, written by 02:12 (`date`). notes/PLAN-SECOND-SESSIONS.md on builder-second-sessions,
head a8a99a9. Girsa runs second sessions of its roles (`--agent <role> --name <role>-<n>`); Mishmeret knows a session
by its role alone: not rung (#515), no send between two sessions of a role (#567), a second session taken as the
role's own (#590). Written before the architect's answers to questions A-C (R3); the verdict when the builder asks.

## The case, re-run on Girsa's records (read in place; counts only)

- Messages (`<scratch>/ss/msgs.py`): 7,109; naming a second session 604; headed "for/to girsa-<role>-<n>" in their
  first 200 characters 288 (the plan's 273: my pattern reads both cases). Since the ring came in (12-14 21:45): 82 so
  headed - 75 to the session's own role, 7 to another; 63 from a second session. The plan's 80, 73, 7, 59, measured
  earlier.
- Transcripts (`names.py`): the 40 newest run `--agent girsa-verifier` each hold an `agent-name` record, on line 2
  (17) or 3 (23): 33 `girsa-verifier`, 7 `-2/-3/-4`. As the plan says.
- #590 now: main's `latest_sessions` takes 43cad038 as girsa-verifier's, the plan's rule 6880c112 - as the plan says.
  And girsa-builder now differs too (main 5b359cc2, the rule 60842d53), where the plan found "the other four roles"
  the same (Girsa has five others). The case is live for two roles.

## MEDIUM 1: the ring's own row and words refuse a session's name

Item 2 rings a live `ROLE-<n>` session; the watch's loop (mishmeret/agents.sh:348-357) then runs `board.py ring
--role "$role" --session "$sid"`, and `ring_event` calls `_check_role(role)` (board.py:842-845), which refuses any
name outside the config's roles. The watch says "its ring's Board row could not be written", and with no ring row
`rings()` finds the same message unrung at the next pass: a ring typed every minute. The ring's words name
`board.py inbox --role {role}` (board.py:876), which the plan's `inbox` refuses for a session's name (item 6 takes
`--role ROLE --for ROLE-N`). Neither is in the plan's Files. The rest of the path holds: `role_info` finds a running
session by its name (role_sessions.py:163-166), and Girsa's second sessions' panes carry their own `@role`
(`tmux list-panes`: girsa-builder-2 ... girsa-verifier-4), so the watch's tag check passes. A fix in the plan: the
ring row for a second session (its role and session id, or `_check_role` taking a session name), the ring's words
`inbox --role ROLE --for ROLE-N`, and `rings()`'s start row read by the session id under the role: `session_rows`
keys rows by role, and on Girsa's record each of the six second sessions' 54 start rows is under its role
(girsa-builder or girsa-verifier), so `session_rows("girsa-builder-2")` finds none.

## Question B, measured

`live.py`: each second session's span (its transcripts' first to last record), and the 83 messages headed for a
second session since the ring: 81 sent while that session ran, 2 not. Held or rung into the role's own, the choice
touches about 1 message in 40.

## Questions A and C

No measure changes them. A: the names are already the panes' tags and `role_info`'s key, with no config list. C: the
sender's session is known to the guard alone (its transcript's agent-name); board.py does not see it.

## NIT 1

"The other four roles": Girsa's config has six roles, five beside girsa-verifier.

## The architect's answers (#841, 1f268ee), folded in after; the revision 769873c (#843): READY ONCE REVISED

- A, by its name with the role part checked, no config list: as my read.
- B, held for the session it names, said at send: my measure (2 of 83 not running) puts it at about 1 in 40.
- C, board.py reads its sender's address: my read was wrong ("the guard alone"). `CLAUDE_CODE_SESSION_ID` is set in a
  Bash command (`echo`, this session), board.py already reads it (board.py:379, `_session`), and
  `role_usage.transcript` finds its file: existing code, reused.
- Conditions 1-5 are in the revision (the one reader; inbox and done by address, `--all`; `--for` alone; no corner;
  README and REFERENCE). `git merge-tree --write-tree main 769873c`: rc 0.

MEDIUM 1 stands in the revision: item 2 says "rings() by address", and the Files name no change to `ring_event`'s
`_check_role`, the ring's words (`inbox --role {role}`), or the start row `rings()` reads by role. The watch's loop
uses one name for `role_info`, the pane's tag and `ring --role`: a second session's name passes the first two and is
refused at the third. A notes fix, not read again: held at the build's check, by the case run through the watch's
loop - a second session rung for its message, its ring row written, not rung again at the next pass; the words it is
given accepted by `inbox`. NIT 1 stands (line 26). The build changes the role guard (`message_refusal`): rule 45 by
the guard-measure skill at its check.

## Scratch

`<scratch>/ss/`: plan.md, msgs.py, names.py, live.py and their outputs (counts, ids' first 8 characters, names).
