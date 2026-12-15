# A corner's "Waiting for X" with the message it waits on (the audit's Should fix 4; #674, Board #82 A)

## The case

notes/design/audit-2026-12-15.md, Should fix 4: a role sets "waiting for X" by hand and the page shows the claim as
written. On 12-15 at 14:38 mishmeret-operator's corner waited for the architect on #555, answered at 10:47 (#558);
the reviewer acted on the corner ("op is waiting for you", 14:43) and the architect spent a turn showing the wait was
not real (#568).

Counted on the records (scratch `waits.py`: each `status` row `waiting-agent` with `waiting_for` X, until the role's
next status row; a `message` row from X - its `role` field - to the role inside that span):
- Mishmeret's: 297 such corners; in 146, X wrote to the role while the corner stood. The corner stood after X's
  message a median 2 minutes; over 30 minutes 15 times, over 2 hours 5.
- Girsa's (a scratch copy): 2,950 corners; 1,332; median 3 minutes; over 30 minutes 109, over 2 hours 15.

WHAT SETTLES A WAIT IS THE MESSAGE IT IS ON, and the record cannot say which that is (the verifier's MEDIUM 1, #750,
#753; the architect's #755, #759, #763; notes/design/corner-word-2026-12-15.md, "## Since"):
- The first plan showed the newest message between the two. At 14:38 that was the operator's own #565, open: "the
  role to X, open" - a real wait by the line's own reading. The wait was on #555, a builder-architect message, done.
- Reading the #N out of the corner's text fails too: the 14:38 corner names six numbers (#555; the operator's own
  #565-#567; `#75 A`, an item's answer; `Girsa #6863`, another Board's). Of the numbers corners name, 20 of 455
  (Mishmeret) and 167 of 4,064 (Girsa) read as the wrong kind; 23% and 37% of waits name none (the verifier's #757).
So the wait names its message in a field of its own, and the page shows that one, or says it names none.

## The build

1. `board.py status --role R --state waiting-agent --waiting-for X --waiting-on N` (the architect's #763; the name
   this role's): N a message on this Board to or from X, kept on the status row as `waiting_on`. Refused: without
   `--waiting-for`; N not a message here; N neither to nor from X (each said, the status not written). Optional:
   without it the row is written as today.
2. `statuses()` carries `waiting_on` with the state (a later state row without it clears it, as `waiting_for` is).
   `board_view`: a corner shown waiting-agent carries `waiting_on` - that message's {msg, from, to, ts, done} at
   the view's time - or None.
3. The page: under the corner's head, girsa-ui-steward's line (its look, Girsa #7033, re-asked for the new content):
   the named message's number (a link to it, as the open-messages counter's), its way, its age, done (when) or open;
   "names no message" where the wait names none. The stale drawing (`.age.old`'s) where the named message is done -
   the wait is on something finished (the architect's #763; the verifier's NOTE 1). Nothing on a corner not
   waiting-agent.
4. docs/REFERENCE.md: the corner's paragraph and `status`'s options. The briefs' corner line - each wait names its
   message - is their owner's (mishmeret-operator); said to it with the landing.

What it does not do: decide the wait is over, or change the corner. The claim stays the role's; the page shows the
state of what it names.

## The tests

tests/test_board.py: `--waiting-on` kept and carried; refused without `--waiting-for`, for a number not a message,
for a message neither to nor from X; a later status row clears it. board_view: the named message's state, open then
done; None where none is named; none on a working corner. The page (the corners' playwright test): the line's words,
"names no message", the stale class on a done message, the link.
Each rule red with it taken out: notes/corner-word/mutations.json; its manifest entry.

## Files

mishmeret/board.py, mishmeret/board_server.py (the view and the page), tests/test_board.py, docs/REFERENCE.md,
notes/corner-word/mutations.json, .claude/skills/mutation-drill/manifest.json (Board #80 A).

## Asked

- mishmeret-verifier: the revision, read once (#750, #753).
- girsa-ui-steward (Girsa's): the look for the new content (it answered the first, Girsa #7033).
