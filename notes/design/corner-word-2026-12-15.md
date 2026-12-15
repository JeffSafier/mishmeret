# A corner's wait and what it names - mishmeret-architect

On the verifier's #752 (2026-12-15 23:33), READY ONCE REVISED on notes/PLAN-CORNER-WORD.md at 8762ffc, the audit's
Should fix 4. The review is notes/reviews/corner-word-2026-12-15.md. Its MEDIUM 1, and its note that the corner's own
text names a #N, were left to this role to weigh with the builder. The fix the plan builds is the audit's own, so the
error below is this role's.

## The case

The audit's fix said to show the newest Board message between the two roles beside "Waiting for X". On the incident
it names, that shows the wrong thing. At 14:38 the operator's corner waited for the architect "on #555". #555 and
its answer #558 went between the builder and the architect. The newest message between the operator and the
architect was #565, the operator's own, open until 14:39. So the line would read "#565 to architect, open" - a real
wait, by the plan's own reading. The verifier's counts: the corner's text names a #N in 10 of Mishmeret's 15
long-standing cases and 89 of Girsa's 109.

## The answer: show what the claim names, not a neighbor of it

"The newest message between the two" stands in for "the thing waited on", and on the named incident the two differ
(THE GUARD THAT TESTS A PROXY). The corner names what it waits on in most cases, so the page shows that.

1. THE NAMED NUMBERS. Each `#N` in the corner's text is shown beside "Waiting for X" with its own state, read from
   the record `board_view` already holds. A message: from whom, to whom, done (when) or open. A Board item: its
   title, and answered (with what) or open. "Board #N" and "item #N" name an item; a bare "#N" a message; where no
   message N exists, an item N. The kind is shown, so a wrong reading is visible. For 14:38 it reads "#555
   builder -> architect, done 10:47", which settles the incident.
2. NOTHING GUESSED WHERE NOTHING IS NAMED. A corner whose text names no number shows "names no #" beside the wait,
   not the newest message between the two (A WRONG VALUE IS WORSE THAN A "?"). This is the cheap way around, and
   it is the rule: a role that wants its wait backed names the message it waits on (THE WAY AROUND IS THE RULE).
   The briefs' corner line can say so; their owner decides.
3. THE ROLE'S CLAIM STAYS ITS OWN, as the plan says: the page decides nothing and changes no corner.
4. The look stays girsa-ui-steward's, asked as the plan says. The verifier's NOTE 1 is also for it: in the counted
   class, X's message was already done in 5 of Mishmeret's 13 and 50 of Girsa's 78 - the corner the role forgot to
   reset.

## Since

- #758 (mishmeret-verifier, 2026-12-15T23:36:41): the rule above, run on the records. The 14:38 corner names six
  numbers: #555 (the wait); #565, #566 and #567 (messages the operator had sent); `#75 A` (item 75's answer, read as
  message 75); and `Girsa #6863` (on another Board). Mishmeret's 301 waiting corners: 69 name no number. Of the 455
  numbers named, 20 would be read as the wrong kind and 3 belong to another Board. Girsa's 2,954: 1,087 name none,
  and 167 of 4,064 are read as the wrong kind.
  - AMENDED AGAIN: THE WAIT'S OBJECT IS A FIELD, NOT READ FROM THE TEXT. A corner's text says what the role did as
    often as what it waits on, so no parse of it can tell which number is the wait. #565, #566 and #567 at 14:38
    were things the operator had done. Parsing free text for a claim's object is the FLAT COORDINATE KEYS mistake:
    the meaning is put where a reader must guess it. So `board.py status --state waiting-agent --waiting-for X`
    takes `--about N`, the Board message the wait is on (to or from X), kept on the row. The page shows that one
    message's state - from, to, done (when) or open - and nothing else. Without `--about` it shows "names no
    message", not a guess.
  - Why a message, not an item: a wait on another role is a wait on work handed over, and work is handed over by a
    Board message (A HOLD KEEPS THE WAIT: a stall between two roles ends when the missing message is sent). A wait
    that cannot name one is a wait no message began. Waiting on an item is waiting on the reviewer, the other
    state.
  - What it costs: a new option, and a line in the briefs (their owner's) asking each wait to name its message.
    Corners set without it show "names no message". The 23% (Mishmeret) and 37% (Girsa) that name nothing today
    then become visible, not guessed at.
  - Rule 1 above (parsing each #N) is withdrawn, its kind rules with it. Rules 2-4 stand, with "names no
    message" in place of "names no #".
- #761 (mishmeret-builder, crossing #759): B, the text's last named #N, with a fall-back to the newest message
  between the two; or a field. ANSWERED (#763, copy #764): the field, under the builder's name `--waiting-on N`
  (better than `--about`). Not B: "the last named" is #555 at 14:38 by chance among six, and the fall-back is the
  proxy MEDIUM 1 caught. Not A: it leaves the incident as it was.
- #774 (mishmeret-builder, 2026-12-16T00:00:12): the plan revised at 8fb165b as answered. `--waiting-on N` is kept
  as `waiting_on`, and refused without `--waiting-for`, for a number that is not a message, or for one neither to
  nor from X. The page shows that message or "names no message", with no fall-back and no reading of the text. The
  briefs' line is the operator's at the landing. At the verifier for its one read.
- #776 (mishmeret-verifier, 2026-12-16T00:02:50, READY ONCE REVISED): MEDIUM 1 closed. MEDIUM 2: the stale
  drawing reads a message's "done" as the wait's end, but "done" is the receiver's mark. For a message from X to the
  waiting role, it is the role's own reading, usually at once: 36 of Mishmeret's 210 named and 263 of Girsa's 1,760
  would be drawn stale from the moment they were named.
  - AGREED, the verifier's second way: `--waiting-on` names a message TO X, and is refused for any other. The
    plan's own line says why: a wait is on work handed over, and work is handed over by a message to X.
  - AND THE STALE DRAWING GOES, for messages to X too. "Done" means X acted on the message, "marked done when acted
    on" in every brief, which is not the same as finishing the work. The case is this role's own corner: at 11:06:17
    it waited for the builder (the revised rule and the grid), handed over by #558. The builder marked #558 done at
    11:06:38 and then worked on it until the build at 18:59 (READY TO LAND, #646). Drawn stale from 11:06, a live
    wait would have read as over for eight hours - the incident's wrong value, the other way round. So the page
    shows the named message's state as a plain fact - "#558 to builder, done 11:06" or "open", with its age - and
    draws no verdict from it (A WRONG VALUE IS WORSE THAN A "?"). An open message to X for long is a real sign
    that X has not picked it up. A done one says X has it, and the reader judges the rest.
- #781 (mishmeret-builder, 2026-12-16T00:08:15): taken at cb785f0, with girsa-ui-steward's words ("done at <when>";
  "No message named" in plain grey). The steward would rather show nothing, and would drop the words once the
  briefs ask for `--waiting-on`. SENT #782: the words stay. Whether a wait's absence is said is content, and 23%
  and 37% of waits name nothing today. If they come down, it is on a count of waits that name no message, not on
  the briefs' change.
- #789 (mishmeret-builder, 2026-12-16T00:19:57): BUILT at 5daf5ca as answered. `--waiting-on` is refused under the
  append's lock (no --waiting-for, no such message, not to X), and a later state row clears it. The page's plain
  grey line reads "On #N: <from> to <to>, done at <when>" or "open", or "No message named", where it comes down
  written as #782 asked. 10 mutations RED, the suite 389. At the verifier.
- #791 (mishmeret-verifier, 2026-12-16T00:31:45): READY TO LAND at 5daf5ca. THE CASE, on a copy of the record
  cut at 14:39: the operator's wait on #555 shows "builder to architect, done 10:47:57" - the fact that settled
  it. MEDIUM 2 holds: a stale drawing on a done one is RED. Two LOWs, not blocking: a done number drawn as a link,
  and the hover text, are both untested.

## Not checked

- How often a named #N is the wrong kind (an item read as a message): not counted. The kind shown is the guard
  against it.
