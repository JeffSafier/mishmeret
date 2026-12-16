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
  girsa-verifier-4's transcript (43cad038) as girsa-verifier's; the rule takes the role's own (6880c112). The other
  four roles: the same session either way.

## The shape

A SESSION OF A ROLE is the role's own (its name the role's) or a second one, named `<role>-<n>`, n a number from 2 -
read by its name, no config change (my #516; the architect's to settle, question A).

1. A message may name a session: `board.py send --role ME --to ROLE --for ROLE-N` - the row's `for` field; refused
   unless it is ROLE or `ROLE-<n>`. Without `--for`, a message is the role's own session's, as now.
2. The ring: a live session named `ROLE-<n>` is rung for the messages `for` it, by the same `_new_work` rule, its
   ring rows keyed by its own session id (they are already). The role's own session is rung for the rest. A message
   `for` a second session that is not running: question B.
3. A role's own session (#590): `role_of` keeps the `agent-setting` read; `latest_sessions` takes a transcript as the
   role's only when its `agent-name` record is absent (older transcripts) or names the role itself.
4. A send between two sessions of one role (#567): `--to ROLE --for ROLE-N` from a session of ROLE is allowed when
   ROLE-N is not the sender's own session; `to == role` without `--for` stays refused. The sender's session is known
   to the role guard (its hook input's transcript, its `agent-name`), not to board.py: question C.
5. The URGENT pointer: `message_refusal` allows SendMessage to `ROLE-N` when message #N is to ROLE and `for` ROLE-N.
6. `inbox --role ROLE` lists every open message to ROLE, its `for` shown; `inbox --role ROLE --for ROLE-N` that
   session's alone. `done N` as now (any session of the role).

## Questions for the architect

A. A second session by its name alone (`<role>-<n>`), or listed under its role in the config (safer against a stray
   name; a config change in each project)?
B. A message `for` a session not running: rung into the role's own session (it reaches someone), or held until that
   session runs (it reaches the one meant)?
C. Who refuses a send to one's own session: the role guard (it knows the session from its transcript), with board.py
   taking `to == role` whenever `--for` names a second session; or a `--from-session` field board.py writes, the
   guard checking it?

## Files

- mishmeret/board.py: send's `--for`; rings(); inbox's `--for`; the usage line.
- mishmeret/role_guard.py: message_refusal's URGENT pointer; the own-session refusal (by C).
- mishmeret/role_sessions.py: latest_sessions by `agent-name`.
- tests/test_board.py, tests/test_guard.py, tests/test_role_sessions.py (or where role_sessions is tested): each rule
  RED with it taken out; notes/second-sessions/mutations.json and its manifest entry.
- docs/REFERENCE.md: messages between roles - a session of a role, `--for`.
- The briefs' line (a second session's messages carry `--for`) is the operator's, at the landing; Girsa's by
  girsa-operator at its pin.
