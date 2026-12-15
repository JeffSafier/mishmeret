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
   this role's): N a message on this Board TO X, from any role, kept on the status row as `waiting_on`. Refused:
   without `--waiting-for`; N not a message here; N not to X (each said, the status not written). Optional: without
   it the row is written as today. TO X ALONE (the verifier's MEDIUM 2, #775; the architect's #777): a message's
   done is its receiver's mark, so for one from X to the waiting role it is the role's own reading, said at once -
   counted, 36 of 210 (Mishmeret) and 263 of 1,760 (Girsa) such names already done when the corner was set. Work is
   handed over by a message to X.
2. `statuses()` carries `waiting_on` with the state (a later state row without it clears it, as `waiting_for` is).
   `board_view`: a corner shown waiting-agent carries `waiting_on` - that message's {msg, from, to, ts, done} at
   the view's time - or None.
3. The page: under the corner's head, a line of its own in .tele's look (girsa-ui-steward's, Girsa #7033 and #7067):
   "On #555: builder to architect, done at <when()>" or "..., open" (no time) - the number a link to the message, as
   the open-messages counter's; the time in the page's own `when()` form, as the cards' heads; the roles' short
   names; plain grey always. NO STALE DRAWING (the architect's #777): done is X's mark that it took the message up,
   not that the work is finished - the architect's own wait on #558, done 11:06 and worked on until 18:59, would have
   read as over for eight hours. The line states the message's state and draws no verdict.
   Where the wait names none: "No message named", plain grey - the look owner's words for the architect's "names no
   message" (it would rather show nothing, and gave this form to push the briefs along). IT STAYS (the architect's
   #782): whether the page says a wait names nothing is content - that wait is the one the reviewer cannot check.
   WHERE IT COMES DOWN, if the look's owner asks: on a count of waits that name no message (say, none in a week),
   not on the briefs' change. Nothing on a corner not waiting-agent.
4. docs/REFERENCE.md: the corner's paragraph and `status`'s options. The briefs' corner line - each wait names its
   message - is their owner's (mishmeret-operator); said to it with the landing.

What it does not do: decide the wait is over, or change the corner. The claim stays the role's; the page shows the
state of what it names.

## BUILT (on READY ONCE REVISED, #775; MEDIUM 2 as the architect's #777 takes it)

- board.py: `set_status(..., waiting_on=)` - refused without `--waiting-for`, for no such message, for one not to X
  (checked in `_append`'s make, under the lock); `waiting_on` on the row; `statuses()` carries it and a later state
  row clears it; `status --waiting-on N` (an int); the usage line.
- board_server.py: `waits_on()`; board_view's `waits_on` on a corner shown waiting-agent alone - the message's msg,
  from, to, ts, done and text. The page: `waitsOn(r)` under the head, `.tele waits-on`, plain grey; `SHORT` for the
  short names (the template's `/^girsa-/` count 4 -> 5); `button.msglink`, no border, underlined on hover.
- THE NUMBER'S CLICK, as built: an open message's number is a button that opens X's open messages, the counter's
  own list (the page has no list of one message, nor of done ones); a done one's number is plain text. The
  message's text is on the line's hover either way.
- tests/test_board.py, test_a_waiting_corner_shows_the_message_its_wait_names: the four refusals and nothing written;
  the command line; a message to X from a third role taken; a state row clears it; the view open then done; none
  named; a busy corner with one named shows none. The page (Playwright): the three lines' words, the open one's
  link opening X's messages, the line under `.chead`, `.tele`'s colour and weight 400 on all three, none on the
  working corner.
- notes/corner-word/mutations.json, 10 rows, `tests/test_board.py -k waiting_corner -q -x`: BASELINE passed, 10 RED
  (w5 and w7 GREEN at first - the test named no message on the corner it cleared, nor on a busy one; both added).
  Its manifest entry.
- docs/REFERENCE.md: a paragraph after "Messages between roles". The briefs' line is the operator's, at the landing.
- THE ROUND (#790, READY TO LAND with two LOWs): the test asserts a done message's number is no link (LOW 1) and
  reads each line's title, the message's text (LOW 2); the verifier's probes as rows w11 (q3) and w12 (q2). The 12
  rows: BASELINE passed, 12 RED.

## The tests

tests/test_board.py: `--waiting-on` kept and carried; refused without `--waiting-for`, for a number not a message,
for a message from X, for one to a third role; a message to X from a third role taken; a later status row clears it.
board_view: the named message's state, open then done; None where none is named; none on a working corner. The page
(the corners' playwright test): the line's words open and done, "No message named", no stale class on either, the
link.
Each rule red with it taken out: notes/corner-word/mutations.json; its manifest entry.

## Files

mishmeret/board.py, mishmeret/board_server.py (the view and the page), tests/test_board.py, docs/REFERENCE.md,
notes/corner-word/mutations.json, .claude/skills/mutation-drill/manifest.json (Board #80 A).

## Asked

- mishmeret-verifier: the revision, read once (#750, #753): READY ONCE REVISED (#775), MEDIUM 2 taken in above (a
  notes fix, held at the build's check).
- girsa-ui-steward (Girsa's): the look for the new content - ANSWERED (#7067, in this role's pane): when(), "done
  at", "No message named"; its agreed stale drawing then dropped by the architect's #777, told to it.
