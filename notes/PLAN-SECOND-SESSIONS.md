## The case

Girsa runs second sessions of its roles: girsa-builder-2, -3, -4 and girsa-verifier-2, -3, -4, each a Claude Code
session started `--agent <role> --name <role>-<n>`, not a config role. Board #71 A put them before the showcase. Three
findings, one cause - Mishmeret knows a session by its role alone:

1. NOT RUNG (#515, girsa-operator via Mishmeret's operator). `board.rings()` (mishmeret/board.py:848) takes a live
   session only when its name is a config role, so nothing reaches a second session; and role_guard's
   `message_refusal` (:3440) refuses "URGENT: message #N" to one ("went to girsa-builder, not girsa-builder-2").
2. NO SEND BETWEEN TWO SESSIONS OF A ROLE (#567). `board.send` refuses `to == role` (board.py:1011), so
   girsa-builder-2 cannot tell girsa-builder-4 anything; such notes go through the reviewer.
3. A SECOND SESSION TAKEN AS THE ROLE'S OWN (#590). `role_sessions.latest_sessions` finds a role's sessions by the
   transcript's `agent-setting` record (the agent it was started with), so the newest transcript of ANY session run
   `--agent girsa-verifier` is girsa-verifier's: agents.sh then says "its last session is still running elsewhere -
   not started again here" while girsa-verifier-4 runs, and would resume -4 as the role.

THE MEASURE, on Girsa's records (Board ~/work/girsa-board/board.jsonl; transcripts in Claude Code's project folder):

- Messages: 7,107; 602 name a second session (the first on 11-13); 273 are headed "for/to girsa-<role>-<n>" in their
  first 200 characters. Since the ring came in (12-14 21:45): 80 so headed - 73 sent to the session's own role, 7 to
  another role - and 59 from a second session. Each of those 80 reached its session by the reviewer's hand.
- Transcripts: each of the 40 newest run `--agent girsa-verifier` has an `agent-name` record by its third line, with
  the session's `--name`: 33 `girsa-verifier`, 7 `girsa-verifier-2/-3/-4`. The name is there to read.
- #590 today, on a prototype of the rule in 3 below over Girsa's transcripts: main's `latest_sessions` takes
  girsa-verifier-4's transcript (43cad038) as girsa-verifier's; the rule takes the role's own (6880c112). The four
  others I ran (operator, builder, architect, ui-steward; not every role of Girsa's): the same session either way at
  02:09 - by the verifier's re-run (#845, NIT 1) girsa-builder now differs too.

## The shape (the architect's answer #840, notes/design/second-sessions-2026-12-16.md; the frame
## notes/design/session-addresses-2026-12-14.md, conditions 1-8 - this piece its first build)

ONE ADDRESS READER (A, C; condition 1): a session's address is its transcript's `agent-name`, counted only when its
role part equals the session's role - `girsa-builder-3` for a session run `--agent girsa-builder`; any other name, or
none (older transcripts), addresses as the role itself. No config list. A Claude Code session's transcript is
`role_usage.transcript(CLAUDE_CODE_SESSION_ID)`, its role `config.session_role()`; under pi, the start line's
`--name` (no second pi session runs today: read, not measured). The one function serves every use below.

1. A message may name a session: `send --role ME --to ROLE --for ROLE-N`, the row's `for`; refused unless the reader
   would accept ROLE-N as an address of ROLE (condition 3). Without `--for`, the role's own session's, as now.
2. THE RING (B): a live session is rung for the messages for its own address alone - a `ROLE-N` session for those
   `for` it, the role's own for those with none. A message for a session not running is HELD for it, never rung into
   another; `send` says so ("girsa-builder-2 is not running: it reads this at its next start").
   THE WATCH'S LOOP WITH IT (the verifier's MEDIUM 1, #845; mishmeret/agents.sh:348-357 uses one name for
   `role_info`, the pane's tag and `board.py ring --role`): `rings()` gives each due session's ADDRESS first - the
   name `role_info` finds it by and its pane carries (Girsa's second sessions' panes do). `board.py ring --role
   ADDRESS --session SID` takes an address the reader accepts for that session (its role part the session's role),
   and writes the row under the BASE role with `session` SID and `address` ADDRESS; `rings()` reads a session's rung
   wakes by its session id. The words name the base role, `board.py inbox --role ROLE` (the inbox defaults to the
   caller's address, 6). A second session's start row is under its base role (all 54 of Girsa's six second sessions'
   are): `rings()` finds it by the session's id, not by the name. agents.sh unchanged.
   At the build's check (the verifier's): the case through the watch's loop - a second session rung once for its
   message, its ring row written, not rung again; its words accepted by inbox.
3. A ROLE'S OWN SESSION (#590): `latest_sessions` takes a transcript as the role's only when the reader gives the
   role itself.
4. BETWEEN TWO SESSIONS OF A ROLE (#567; C): board.py reads its sender's address and refuses a `for` that is the
   sender's own; `--to ROLE --for ROLE-N` from another session of ROLE is allowed. `to == role` without `--for` stays
   refused. The guard keeps what it judges today, a `--role` naming another role.
5. The URGENT pointer: `message_refusal` allows SendMessage to `ROLE-N` for a message to ROLE `for` ROLE-N.
6. THE INBOX AND DONE ARE THE CALLER'S ADDRESS'S (condition 2): `inbox` shows the messages for the caller's address -
   the role's own session those with no `for`, `ROLE-N` those for it; `--all` the rest, said as such. `done N` marks
   only a message for the caller's address and refuses another's, naming it. With no second session running,
   nothing changes.
7. NOT IN THIS PIECE (condition 4): a second session's own corner. It follows by the same reader in a later piece;
   until then the role's corner is its own session's.
8. THE DOCS (condition 5): README's "Role ... held by one agent session at a time" and REFERENCE's messages section
   say what a second session is and what it does not own: start, finish, the idle limit.

THE BUILD MEASURES (the note's "Not checked"): the `agent-name` record at a fresh session's first command.

## Files

- mishmeret/role_sessions.py: the address reader (`address(path, role)`, and the caller's); latest_sessions by it.
- mishmeret/board.py: send's `--for`, the sender's own refused, a held message said; rings() by address; inbox's
  default and `--all`; done by address; the usage line.
- mishmeret/role_guard.py: message_refusal's URGENT pointer.
- README.md: the Role line.
- tests/test_board.py, tests/test_guard.py, tests/test_role_sessions.py (or where role_sessions is tested): each rule
  RED with it taken out; notes/second-sessions/mutations.json and its manifest entry.
- docs/REFERENCE.md: messages between roles - a session of a role, `--for`.
- The briefs' line (a second session's messages carry `--for`) is the operator's, at the landing; Girsa's by
  girsa-operator at its pin.

## BUILT (on READY ONCE REVISED, #845)

- role_sessions.py: `_head(path)` reads a transcript's agent-setting and agent-name in one pass (role_of uses it);
  `address(role, name)`, `address_of(path)`, `own_address(env)` - THE ONE READER; latest_sessions skips a transcript
  whose address is not its role (#590).
- board.py: `send(..., for_=, sender=)` - `for` checked by the reader, a send to the sender's own address refused, to
  another session of its role taken; `unacted(role, events, address)`; `_new_work(..., address=)` - a session's own
  messages, the role's answers to its own session alone; rings() by each live session's name (a second session's role
  from its transcript, `_second_session_role`), its start row by its id, the words naming the base role;
  `ring_event` takes a second session's name, its row under the role with `address`; due's finish reads the role's
  own messages; the CLI: `send --for` and its held line, `inbox` the caller's with `--all`, `done` the caller's.
- role_guard.py: message_refusal's pointer goes to the message's `for`, else its `to`.
- tests/test_board.py, test_a_second_session_has_its_own_address_messages_and_ring: the reader (a stray name, no
  record, another role's transcript), #590, the sends and refusals, the held line, the ring and its row, the start row
  by id, inbox and done by address, the CLI's sender, an answer to the role's own, a held message keeping no session
  up. tests/test_guard.py's URGENT test: a message for ex-verifier-2, its pointer there alone.
- notes/second-sessions/mutations.json, 22 rows (s1-s21 by `tests/test_board.py -k second_session`, s22 by
  `tests/test_guard.py -k urgent_messages_pointer`): BASELINE passed each, 22 RED. Its manifest entry.
- The note's "Not checked": every one of the 16 Girsa transcripts with a second-session name has its agent-name
  record before its first user record - from the record, not a session started fresh. A second pi session: none.
- README's Role line; REFERENCE's paragraph after the corner's.
- THE GUARD'S MEASURE (guard-measure's rules.py: message_refusal is measured on the record's SendMessage calls, not
  rule 45's commands): the change reads a message's `for`, new in this piece - none of Girsa's 7,116 messages nor
  Mishmeret's 846 has one, and without it `(for or to)` is `to`, so no recorded SendMessage's decision changes.
- The suite: 392 passed.
- THE ROUND (#849, READY TO LAND with LOW 1): the running list reversed in the test, the second session first - both
  rung; the verifier's probe q5 (`seen.add(role)`) as row s23: RED. The 23 rows RED.
- NOT MEASURED HERE: the case through the watch's own loop (agents.sh with a live second session) - the verifier's
  check at the build (#845).
