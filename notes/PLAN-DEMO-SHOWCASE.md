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
     language?"; the architect's "The greeting's default: English always, or the system's locale?" (all three the
     architect's: a role with an open item reads "Waiting for the Reviewer", and the operator is to read Idle; not a
     push question, whose owner is the operator - the verifier's NOTE 1, #532).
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

6. THE RUNNING ROLES BY A STAND-IN `claude` (Board #72 A, the reviewer, 2026-12-15 10:07, on the verifier's MEDIUM 1,
   #532 - replacing #69 A's `board_server.py --demo`): the server learns which roles run one way, `claude agents
   --json` on PATH (role_sessions._claude_rows), and the suite fakes exactly that. So demo.py writes a stand-in
   `claude` into the demo's throwaway folder and puts it first on the PATH it starts the server with: it prints one
   row per role, `busy` where the role's corner reports `working`, `idle` otherwise, a placeholder session id and no
   pid. No line of the server changes. Its cost: under the showcase no role reads Not running and the page offers
   no Start (a role running in LIVE is refused /api/start), which is what a screenshot wants. The verifier's run of
   the prototype with the stand-in (#532): builder Working, verifier Working, operator Idle, architect "Waiting for
   the Reviewer - #1, #2, #3 below"; #4 answered via command; no role startable. Without `--showcase`, no stand-in.

## Measure

- A prototype first, in a scratch folder: the demo's project and Board built, the day's commands run, the page's API
  read (the corners, the open and answered items, the messages and their done marks) - each shown as the design
  says.
- The test (tests/test_visitor.py, beside the demo's own): `demo.py --showcase --no-wait --keep`, then the kept
  Board's record read: four corners (their roles and states), three open items and one answered, the numbered
  messages (one done, one open, one READY TO LAND with a 40-hex head). Shown red with each step taken out (a mutation
  list, rows by step). The demo's own test unchanged, and passing: no `--showcase`, the same output.

## Files

- mishmeret/demo.py: `--showcase`, the four roles' config, the day, the stand-in `claude` (item 6).
- tests/test_visitor.py: the showcase's test - the record as above, and the server's /api/board under the stand-in:
  the four corners' shown states, none startable.
- README.md or TUTORIAL.md where the demo's command is named: the showcase's line.
- notes/PLAN-DEMO-SHOWCASE.md (this), notes/LOG.md, notes/STATE-mishmeret-builder.md.

## BUILT (on READY ONCE REVISED, #532; Board #72 A)

- mishmeret/demo.py: `--showcase`; `build(tmp, showcase)` - the verifier and architect named to setup_project.py
  (their trees never made), each role's colour pair, `page_order` builder, verifier, operator, architect,
  `land.verifier` the verifier; `landing(..., verifier)`; `day()` - step 4, each command as its role (the request,
  its answer marked done, three of the architect's questions, the builder's answered, the builder's plan, each
  corner's `status` from DAY_END); `stand_in()` - a `claude` printing one running row per role, busy where DAY_END
  says working, first on the server's PATH alone; the Board's step numbered 5 under the showcase. Without the flag
  the demo's output is as before (its test, unchanged, passes).
- tests/test_visitor.py, test_the_showcase_is_a_working_day_on_four_corners: the demo's own functions, then the
  server under the stand-in - /api/board's four shown states and corners' words, none startable; the record's
  verdict (the verifier's, 40-hex head), the request open, the answer done, three open items and one answered, no
  push question, the builder's plan; the landing LANDED. It SKIPS on a tree without .git: the demo pins Mishmeret by
  its git head, and mutate.py's copy has none.
- THE ROWS ON CLONES: notes/demo-showcase/mutations.json, 10 rows, each run as the drill's clone path runs one (a
  `git clone -s` of the branch, the mutation applied, the test): BASELINE passed, 10 RED - c2 and c8 GREEN at first
  (the test read neither the landing nor the corners' words; both added). The drill: the test added to CLONE
  (drill.py), so a row green on the copy is run on a clone; the manifest's entry.
- TUTORIAL.md and README.md: the showcase's line. docs/board.png stays the reviewer's to retake.

## THE ROUND (the verifier's NOT YET, #861)

- MEDIUM 1, main() and board() under --showcase in no test: the test now runs `demo.py --showcase --keep` as the
  reviewer does, reads /api/board from the demo's own server at its page line, sends Enter, then reads the kept
  record. The verifier's p1-p4 are rows c11-c14. Its landing check reads the landing's own line (`land.py land
  builder code ...: rc 0`): "LANDED" alone is in the push refusal's words too, which kept c2 GREEN under the new run.
- NOTE 1, the plan never drawn while a question is open: the plan step dropped (and row c7); the page shows none.
- NOTE 2, "not reported" on 8 of 12 corner lines: each corner's day's end gives now, done and next; the test asserts
  all twelve; row c15.
- THE ROWS ON CLONES, 14 (c1-c6, c8-c15): BASELINE passed, 14 RED.
