# A corner's "Waiting for X" with the newest message between the two (the audit's Should fix 4; #674, Board #82 A)

## The case

notes/design/audit-2026-12-15.md, Should fix 4: a role sets "waiting for X" by hand and the page shows the claim as
written. On 12-15 at 14:38 mishmeret-operator's corner waited for the architect on #555, answered at 10:47 (#558);
the reviewer acted on the corner ("op is waiting for you", 14:43) and the architect spent a turn showing the wait was
not real (#568). The record holds what settles it: the newest message between the two roles, its way and whether it
was done.

Counted on the records (scratch `waits.py`: each `status` row `waiting-agent` with `waiting_for` X, until the role's
next status row; a `message` row from X - its `role` field - to the role inside that span):
- Mishmeret's: 297 such corners; in 146, X wrote to the role while the corner stood. The corner stood after X's
  message a median 2 minutes (the role's turn ends and it resets); over 30 minutes 15 times, over 2 hours 5.
- Girsa's (a scratch copy): 2,950 corners; 1,332; median 3 minutes; over 30 minutes 109, over 2 hours 15.
So the corner is mostly right within minutes, and wrong for half an hour or more about once a day here; those are
the ones the reviewer reads and acts on. Not counted: a corner wrong the other way (X never wrote; the wait real).

## The build

1. `board.newest_between(a, b, events)`: the newest Board message from a to b or b to a, as {msg, from, to, ts,
   done} (`done` the receiver's mark's time, or None), or None. From `messages(events)`, the rows board_view reads
   already; no second read.
2. `board_view`: a role whose corner names `waiting_for` X - shown "Waiting for X", or working with it in its
   also-words - carries `last_word`, that message.
3. The page: beside "Waiting for X", the message's number, its way (X to the role, or the role to X), its age and
   done or open; a click opens it in the messages list, as the open-messages counter does. Its look is
   girsa-ui-steward's (the brief: a look on the Board's page is asked of it before it is built) - asked with this
   plan, by `board.py send --to Girsa/girsa-ui-steward`.
4. docs/REFERENCE.md: the corner's paragraph, a sentence.

What it does not do: decide the wait is over, or change the corner. The role's claim stays as it wrote it; the
message beside it is for the reader to judge (the newest may be the role's own question, still open: then the wait
is real).

## The tests

tests/test_board.py: newest_between - none; one each way, the newest by number; done and open; another pair's
message not taken. board_view: a waiting-agent corner carries last_word, a working corner with no waiting_for does
not. The page's drawing: the playwright test of the corners, if the look asks for more than text.
Each rule red with it taken out: notes/corner-word/mutations.json; its manifest entry.

## Files

mishmeret/board.py, mishmeret/board_server.py (the view and the page), tests/test_board.py, docs/REFERENCE.md,
notes/corner-word/mutations.json, .claude/skills/mutation-drill/manifest.json (Board #80 A).

## Asked

- mishmeret-verifier: the plan's review.
- girsa-ui-steward (Girsa's): the look of the line beside "Waiting for X".
