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

## Scratch

`<scratch>/cw/`: waits.py, beside.py, waits.out, beside.out (counts only).
