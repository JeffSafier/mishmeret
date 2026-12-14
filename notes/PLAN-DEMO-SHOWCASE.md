# The demo's showcase (the reviewer's request, 2026-12-14 21:30)

## The case

docs/board.png and the public "How Mishmeret works" page show the Board. The demo (mishmeret/demo.py) seeds two roles
(operator, builder), the guard's refusals, one landing's verdict and one message, so its page is mostly empty. The
first project's real Board cannot be shown: it holds private work. The reviewer asks for `demo.py --showcase`: a
fictional, neutral working day on the demo's own throwaway project ("book", app.py), for one screenshot the reviewer
takes and puts in docs/board.png. The push is the reviewer's.

The order (the reviewer, 21:40): planned now, built after the wrapper hole (Board #64 A) lands, before the hold fix
(#480, Board #66 A).

## The design

Without `--showcase`, demo.py behaves exactly as now: same roles, same steps, same output. With it:

1. FOUR ROLES: setup_project.py is given `--role builder=<tree> --role verifier=<its tree> --role architect=<its
   tree>` beside the operator; only the builder's worktree is made (the others' trees are named, never used). Each
   role gets a page colour pair, as the demo sets two now; `page_order` builder, verifier, operator, architect.
   `land.verifier` is the verifier, so the landing's READY TO LAND comes from it.
2. THE DEMO'S STEPS KEPT: the guard's refusals of the builder's calls, the landing through land.py (its verdict from
   the verifier, for the head it lands), the Board step's message and inbox.
3. THE DAY, after the landing, each through board.py's own commands, each call with CLAUDE_CODE_AGENT set to the
   role that makes it (as the landing's verdict is sent now):
   - `send`: a request from the builder to the verifier ("REQUEST: a check of the greeting's locale option at
     <head>"), the verifier's answer to it, one message marked `done` by its receiver, one left open.
   - `ask`, three open items, each with two or three options and a recommendation: the architect's "Land the greeting
     refactor before or after the locale fix?"; the architect's design choice "Translations: one file, or one per
     language?"; the architect's "Push main to origin now, or after the locale fix?" (all three the architect's: a role
     with an open item reads "Waiting for the Reviewer", and the operator is to read Idle).
   - One more item, the builder's "Name the option --locale or --lang?", answered with `answer` (recorded as relayed
     by command), so a decided item stands beside the open ones.
   - `status`, last, so each corner is the day's end: the builder working on a named piece; the verifier working,
     checking a build at a named head; the operator idle, its Done "pinned main at <main's head>"; the architect
     waiting on the reviewer, its item named. `plan` for the builder's multi-step piece (done, now, next).
4. THE CONTENT: fictional and neutral, the throwaway project's own words (greeting, locale, translations). No other
   project's text, people, paths or numbers; the heads are the demo's own commits.
5. THE END: the Board's address printed, kept open until Enter, as now; `--no-wait` ends at once.

If the page cannot show one of these without a change to it (the page is girsa-ui-steward's to change), the build
stops and puts it to the reviewer on the Board.

THE PROTOTYPE FOUND ONE (.../248617224598/scratchpad/show/proto.py, its page data api.json): every corner reads "Not
running", faded. A corner shows its reported state only while its role's session runs (board.shown_state; the server
reads running sessions from `claude agents --json`), and the demo runs none. The rest shows as asked: three open
items and one answered (relayed by command), the builder's plan, the messages (#4 done, the others open), the
builder's refused calls. And a role with an open item shows "Waiting for the Reviewer - #N", so the three open items
are all the architect's for the operator to read idle. Put to the reviewer: Board #69 (A, a demo-only
`board_server.py --demo` taking each role as an idle session; B, no change; C, drop the showcase).

6. THE SERVER'S `--demo` (Board #69 A, the reviewer, 22:43): `board_server.py --demo` takes each config role as a
   running session, read from its own corner - busy where it reported `working`, idle otherwise (board.shown_state
   shows an idle session's reported wait, and only a busy one as Working); no last prompt, no session id. No
   `claude agents` call is made. The flag is the demo's alone: demo.py passes it with `--showcase`, the live Board
   never; without it the server is unchanged. Its cost: a page under `--demo` shows no role as Not running and
   offers no Start, which is what a screenshot wants. Measured on the prototype's Board through board.shown_state
   with those sessions: builder Working, verifier Working, architect "Waiting for the Reviewer - #1, #2 below", the
   operator waiting on its own push question (#3) - hence item 3's three asks all the architect's. Its test: a Board with two corners (working, waiting on the
   reviewer) read through the server's own corner builder under `--demo` shows Working and Waiting for the
   Reviewer; without it, Not running.

## Measure

- A prototype first, in a scratch folder: the demo's project and Board built, the day's commands run, the page's API
  read (the corners, the open and answered items, the messages and their done marks) - each shown as the design
  says.
- The test (tests/test_visitor.py, beside the demo's own): `demo.py --showcase --no-wait --keep`, then the kept
  Board's record read: four corners (their roles and states), three open items and one answered, the numbered
  messages (one done, one open, one READY TO LAND with a 40-hex head). Shown red with each step taken out (a mutation
  list, rows by step). The demo's own test unchanged, and passing: no `--showcase`, the same output.

## Files

- mishmeret/demo.py: `--showcase`, the four roles' config, the day.
- mishmeret/board_server.py: `--demo` (item 6). docs/REFERENCE.md: its line.
- tests/test_visitor.py: the showcase's test; tests/ beside the server's: `--demo`'s.
- README.md or TUTORIAL.md where the demo's command is named: the showcase's line.
- notes/PLAN-DEMO-SHOWCASE.md (this), notes/LOG.md, notes/STATE-mishmeret-builder.md.
