# A corner's "Waiting for X" with the newest message between the two (#743): READY ONCE REVISED at 8762ffc

notes/PLAN-CORNER-WORD.md, the audit's Should fix 4, on builder-corner-word, head
8762ffc6ce716e2939581659cde7b8a9beaf91ae (one commit, the plan). No answer from the architect was asked.

## The case, re-run on the record

My own count from the plan's definition (`<scratch>/cw/waits.py`): each `status` row `waiting-agent` with
`waiting_for` X, until the role's next status row; a message from X to the role inside it; the corner's time after X's
first such message. Read in place.
- Mishmeret's: 297 corners, 146 with X's message, a median 1.6 minutes after it, over 30 minutes 15, over 2 hours 5.
  The plan's 297, 146, 2, 15, 5.
- Girsa's: 2,951; 1,337; 2.6; 109; 15. The plan's copy, taken earlier: 2,950; 1,332; 3; 109; 15.

The counted class occurs: a corner left standing for half an hour or more after X wrote to the role.

## MEDIUM 1: the incident the case names is outside that class, and the design shows it the wrong way

The case opens with mishmeret-operator's corner at 14:38 waiting for the architect "on #555, answered at 10:47
(#558)", and says "the record holds what settles it: the newest message between the two roles". On the record:
- #555 went from mishmeret-builder to the architect (10:26), and #558, the answer, from the architect to the builder
  (10:47). Neither is between the operator and the architect.
- The newest message between the two at 14:38 was #565, the operator's own message to the architect at 14:37, open
  until 14:39.
- So beside the corner the build shows #565, "the role to X, open". By the plan's own reading ("the newest may be the
  role's own question, still open: then the wait is real"), that says the wait is real. It was not.

Across the counted class (`<scratch>/cw/beside.py`, 30 minutes after X's first message, for the corners that stood
that long), the line would show:

| | X to the role | the role to X (open) |
|---|---|---|
| Mishmeret, 15 corners | 13 | 2 (1) |
| Girsa, 109 corners | 78 | 31 (12) |

The corner's own text names a `#N` in 10 of the 15 and 89 of the 109. The 14:38 corner named #555, done at 10:47.

So the design serves most of the class it counts, but not the incident that opened the audit's finding, where it
points the reader the wrong way. Revise: the case says so and claims no more than the class counted. Or the design
also shows the state of the message the corner's own text names (#555: done 10:47), which settles the named
incident; the choice is the builder's, with the architect. If never fixed: the reviewer's incident recurs with a line
beside the corner that confirms it.

## What passed

- Reuse: `newest_between` builds on `board.messages(events)` (board.py:1015), which already carries each message's
  `done` time; no second read. The click to the messages list is the open-messages counter's.
- What it does not do is said: it decides nothing and leaves the corner as written.
- The look is asked of girsa-ui-steward, as the brief requires.

## The head 5cfe3a6 (#744): READY ONCE REVISED

#744 moved the head to 5cfe3a60be19ac93d82690d9b979fae2c9be1aaf before the verdict above went out (#750 named
8762ffc). `git diff 8762ffc 5cfe3a6`: the plan alone. girsa-ui-steward's look is taken in (item 3), and the line
shows only on a waiting-agent corner with a `waiting_for`.

MEDIUM 1 stands: the 14:38 corner was waiting-agent, and its line would read "#565 to architect, open" in the plain
grey. The look draws as stale only "the newest FROM X and still open".

NOTE 1 (for the look's owner). In the counted class at +30 minutes, X's message was already done in 5 of
Mishmeret's 13 and 50 of Girsa's 78 (beside.out). A corner standing after the role marked X's message done is the
corner it forgot to reset. It gets no stale drawing.

## The architect's amendment (#756), measured for the revision (#757)

#756 takes MEDIUM 1: beside the corner, each #N its text names, with its state. "Board #N" or "item #N" is an item,
a bare "#N" a message, else an item. Run on the records (`<scratch>/cw/names.py`):
- The 14:38 corner names six numbers. #555 reads "a message, done 10:47", the wait. Beside it: #565, #566 and #567;
  `#75 A` read as message #75, where the text means item #75's answer A; `Girsa #6863` found nowhere here.
- Mishmeret: 301 corners, 69 name no #N. Of the #N named: 403 messages, 26 items, 20 item answers (`#N A`, `#N B`)
  read as messages, 3 nothing found, 3 another Board's.
- Girsa: 2,954 corners, 1,087 name no #N. Of the rest: 3,576 messages, 321 items, 167 item answers read as messages.

The revision needs the item-answer form and another Board's form, and a line readable with six numbers. Read once
when it comes.

## The revision 8fb165b (#773), read once: READY ONCE REVISED

MEDIUM 1 is closed: the wait names its message (`--waiting-on N`, N a message to or from X); the page shows that
one, or "names no message"; no proxy and no reading of the text. The plan's counts from #757 are as sent (20 of
455, 167 of 4,064; 69 of 301 and 1,087 of 2,954 name none). `statuses()` carries it as it carries `waiting_for`
(cleared by a later row with a state, kept by a `--now` row): existing code, reused.

MEDIUM 2: the stale drawing reads a message's done as the wait's end, but a done is marked by the message's
receiver only (`board.done`: "marked by its receiver only"). For N to X, done is X's act: the drawing is right. For N
from X to the waiting role, done is the role's own reading, usually at once, and says nothing of X: the page would
draw a live wait as over - the incident's wrong value, the other way round. Counted on the records (`way.py`, each
bare #N a waiting-agent corner names that is a message to or from X, as a proxy for what `--waiting-on` would name):
- Mishmeret, 210: to X 169 (24 done when the corner was set); from X to the role 36, every one done when set; from
  X to another role 5.
- Girsa, 1,760: to X 1,354 (399 done when set); from X to the role 332 (263 done when set); to another 74.
So 36 of 210 and 263 of 1,760 would be drawn stale from the moment they were named. A fix, either: the stale
drawing only where the named message is to X; or `--waiting-on` refused for a message not to X. The plan's own
line - a wait is on work handed over, by a message to X - fits the second. A notes fix: not read again; held at the
build's check, a test of each way.

The architect's #778 (9da055c): the second way, and the stale drawing goes for messages to X too. My "for N to X the
drawing is right" was wrong: done is X's mark that it took the message up, not that the work is finished. On the
record: the architect's corner waiting for the builder from 11:06:17; #558 to the builder done 11:06:38; the work's
verdict 18:59 (#646) - a live wait drawn as over for eight hours. Agreed. Held at the build: `--waiting-on` refused
for a message not to X; the page states the message's way, age and done or open, and draws nothing from it.

## The build (#788) at 5daf5ca: READY TO LAND

builder-corner-word, head 5daf5ca61cdbf6fb72926e218daefe55073c79f0 (plan cb785f0). Checked on `<scratch>/cb/c`.
- MEDIUM 2, held: `--waiting-on` refused for a message not to X (in `_append`'s make, under the lock); the page
  draws no verdict. A real stale drawing (probe q1b, `.age.old`'s classes on a done one) is RED: the test reads the
  line's colour and weight.
- The case, on a scratch copy of the record cut at 14:39 (the incident as it stood), the build's code, each role
  idle (`case.py`): the operator waiting for the architect on #555 - shown waiting-agent, "builder to architect",
  done 10:47:57, the fact that settled it. On #565 (its own, to the architect): taken, open. The architect on #558
  (#778): done 11:06:38. On #558 for the operator: refused, to the builder. #99999: refused. On the whole record
  the operator's corner is shown "Waiting for the Reviewer - #84 below", and no line: the line goes with the wait.
- notes/corner-word/mutations.json by its manifest selection (`-k waiting_corner`): BASELINE passed, w1-w10 RED.
- `git merge-tree --write-tree main 5daf5ca`: rc 0. The suite: 389 passed (378 s, started at idle 35%).

LOW 1. A done message's number as a link is not held: probe q3 (`m.done ? ... : <button>` made always the button) is
GREEN. The build says a done one's is plain text, and the test reads `link` for the open one only. A link there would
open X's open messages, where the done message is not. A fix: `not got["ex-operator"]["link"]`.

LOW 2. The message's text on hover is not held: probe q2 (`"text": ""` in `waits_on`) is GREEN. A fix: the line's
`title` in the test's evaluate.

NOTE 1. A busy role with a wait shows "Working" and "and waiting for X" (`also_waiting`), and no line: the build
draws it on a corner shown waiting-agent alone, as the plan and the look say. The badge lasts only until the role's
next prompt, so the claim stands without its message for one turn at most.

NIT 1. The link shares the pill's click handler (board_server.py:474-480), which gives the focus back to the first
button naming X after the redraw. The named message is open and to X, so X's corner has a pill: where X's corner is
drawn before the waiting one, the keyboard's focus leaves the waiting corner for X's. Read, not run.

## The round (#798) at 4bf6c18: READY TO LAND

One commit on 5daf5ca, head 4bf6c18b157afa5704025101c737391cad5383d8: tests/test_board.py, the rows, the plan; no
code (`git diff --stat`). LOW 1: the done line's `link` asserted false; LOW 2: the line's title asserted on the done
and the open line. My q3 and q2 as rows w11, w12. On `<scratch>/cb2/c`: notes/corner-word/mutations.json by its
manifest selection, BASELINE passed, w1-w12 RED; tests/test_board.py, 46 passed (the suite, 389, at 5daf5ca: the
code is the same). merge-tree with main: rc 0. NIT 1 left as is, by the builder's word: the link shares the
counter's handler by design.

## The rebased head 06427cd (#811): READY TO LAND

land.py's own rebase (its first try, refused when notes moved main, #809) put the branch on 24c26bc, over the drill's
follow-up and the Board read, which touch the same files; the verdict's patch-id carries context lines and was lost.
- `git range-diff`: five `=`; 5daf5ca/92de53f `!` in context lines alone (REFERENCE.md's neighbour paragraph). The
  +/- lines of `git diff -U0` from each base: the same (`diff` rc 0, 233 lines).
- The code is new in combination (the Board read changed read_events and the server's answer): on `<scratch>/cb3/c`,
  w1-w12 RED (BASELINE passed); the suite, 390 passed. `git merge-tree --write-tree main 06427cd`: rc 0.

The builder's finding (land.py's patch-id with context lines) is right as read (land.py:505-515). I read the effect
otherwise in part: here the lost id sent a combination never checked back for its check. A `-U0` id would carry a
verdict across a rebase over a change to the same functions, with no rows re-run. Put to the architect.

The architect's #823 (notes/design/verdict-binding-2026-12-16.md, 0f9d141): the context stays in the id; the `-U0`
item is not to build. A false drop costs a re-check like this one; a false keep lands a combination only the suite
has seen.

Landed 0f9d141..27db81c as checked: `git range-diff` of the six commits, each `=`.

## Scratch

`<scratch>/cb/`: c/ (5daf5ca), probe.json, probe2.json, mut.out, probe.out, probe2.out, case.py, case.out,
case1438.out, suite.out; the record's copy deleted after each run.
`<scratch>/cw/`: way.py, way.out; names.py, names.out; waits.py, beside.py, waits.out, beside.out (counts only).
