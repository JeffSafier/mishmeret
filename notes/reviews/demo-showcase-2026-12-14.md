# The demo's showcase: the plan's review; the build NOT YET at c7d3544, its round READY TO LAND at 34cc975

notes/PLAN-DEMO-SHOWCASE.md at 7577bf3 (builder-demo-showcase, on main ab03ebc), mishmeret-builder's #526. It was
read once, while rule 45 on the wrapper hole's round ran, and is sent after that round's verdict, as #526 asks.

Verdict: **READY ONCE REVISED**. The finding is MEDIUM 1; the rest are NOTEs.

## The case, run (R1)

The request occurs. It is a pasted task in mishmeret-builder's session at 19:30:05Z (21:30 local), read from that
session's transcript. It asks for `demo.py --showcase`, for docs/board.png. Board #69, the builder's question
about the faded corners, was answered A at 22:43:50 ("A demo-only server option").

The design was read against each line of the request:
- four corners in four states;
- two or three open questions with options and a recommendation;
- the numbered messages: a request, a READY TO LAND for a real head, one done and one open;
- the demo's own steps kept;
- one answered question;
- board.py's own commands only, nothing from the first project;
- the address kept open until Enter;
- a test with `--showcase --no-wait`.

Each line is in the design. The request's rule, "if the page can't show something without a code change, stop and
put it to me", is Board #69.

## The measure, read as run (R6)

The builder's prototype is `.../248617224598/scratchpad/show/`: proto.py, proto.out and api.json. It ran an earlier
arrangement: the push question was the operator's, and the server had no session list, so every corner read "Not
running". The plan's sentence "Measured on the prototype's Board through board.shown_state with those sessions" is
no committed script's output, and the final arrangement had no run.

This role ran it. proto2.py is proto.py with two changes:
- the push question asked as the architect, per item 3;
- the server started with MEDIUM 1's stub on its PATH.

It ran on a clone at 7577bf3 (`<scratchpad>/show/`, api2.json). The corners read:

| Role      | Corner                                        |
|-----------|-----------------------------------------------|
| builder   | Working                                       |
| verifier  | Working                                       |
| operator  | Idle                                          |
| architect | Waiting for the Reviewer - #1, #2, #3 below   |

Items #1-#3 are open and the architect's. #4 is answered A, "via command". The messages, from the kept
Board's board.jsonl:
- #1, the verifier's READY TO LAND for a 40-hex head;
- #2, the builder's REQUEST;
- #3, the verifier's note;
- #4, the architect's to the operator, marked done. No role is
startable. The design's prediction holds.

## MEDIUM 1: the server already reads its sessions through `claude` on PATH (R5, DON'T REINVENT)

Item 6 adds `board_server.py --demo`, a second way for the server to learn which roles run. Its one way today is
`role_sessions._claude_rows` (mishmeret/role_sessions.py:140-152): `shutil.which("claude")`, then `claude agents
--json`. The suite fakes exactly that, with a stub `claude` first on PATH (tests/conftest.py:112-114).

The demo can do the same for the server's process alone: a stub `claude` in its throwaway folder, first on the PATH
it starts board_server.py with, printing one row per role. Each row is busy where the corner reports working (item
6's own rule) and idle otherwise. Run above: the four corners as the design wants, no Start offered, and no line of
the server changed. With no transcript for the stub's ids, `turn_ended` is False and `last_prompt` is None
(role_usage.py:161-171, 40-45). So a busy row stays Working, and an idle one shows its reported state.

This meets the request's rule ("No hand-written events, no new Board features") with nothing added to the server,
and it leaves the live Board untouched, as A promised.

Side effects (R37), read at 7577bf3:
- `Live._read` keeps a row's status, last_prompt and session_id alone, so the stub needs no pid.
- `do_POST`'s paths are /api/defer, /api/start and /api/answer. /api/start is refused for a role `LIVE` lists as
  running, so the stub also keeps the page's Start from running agents.sh in the demo.
- board.py's own commands in the demo still read the real `claude`. That is how the demo runs today.

If never fixed: board_server.py carries a demo-only flag, and its test, for something the PATH already does. #69's
options (A, a server option; B, no change; C, drop it) did not include this one. So the revision is either item 6
on the stub, or the choice put to the reviewer through the operator. The decision is theirs (R15: a new read, not
the same question).

## NOTE 1: the push question in the architect's name

The three open asks are all the architect's so that the operator reads Idle: an open item makes its asker "Waiting
for the Reviewer" (board.shown_state, board.py:211-212). The request lists "a push of main waiting on the reviewer's
word" as an example, not a must. On a page that explains the roles, the architect asking about a push, which is the
operator's, may teach a reader the wrong owner. Another architect question would keep the operator Idle without that.

## The architect

The plan names no design question for mishmeret-architect, so there is no answer to fold in.

## NOTE 2: the order

The plan's order (after the wrapper hole, before the hold fix) is given there as the reviewer's, at 21:40
(plan line 11); this role did not read that record. Its place against the first project's second sessions (#515,
Board #70 A) was never asked: the operator's #523 says so, and the operator keeps that question. The wrapper hole has
not landed: its round is NOT YET (#530).

## Searched (R5)

- board_server's session reader: MEDIUM 1.
- demo.py's own steps (guard, landing, the Board step): reused by the prototype as written.
- setup_project.py's `--role`: used.
- board.py's commands for every event: used. No hand-written row.

## Scratch

`<scratchpad>/show/`: sc/ (a clone at 7577bf3), proto2.py (the builder's proto.py with the two changes above),
stub/claude, proto2.out, api2.json and tmp/ (the throwaway projects).

## The build (#859) at c7d3544: NOT YET

On `git clone -s` copies at c7d3544; `git merge-tree --write-tree main c7d3544`: rc 0.

- THE CASE, RUN: `demo.py --showcase` as the reviewer runs it, from a clone, by the venv's Python, Enter after 90 s
  (`<scratch>/sc/case.sh`): rc 0, "LANDED", its folder removed. Its page while open (`<scratch>/sc/shot.py`, Playwright,
  light and dark): builder and verifier Working, operator Idle, architect "Waiting for the Reviewer - #1, #2, #3
  below"; none startable; an open message on three corners; "Questions for you (3)", one answered; no push question.
  By Homebrew's python3 (no pytest) with `--no-wait`: rc 0, the landing skipped and said, the day after it as before.
- The builder's 10 rows, each on a clone with the mutation committed (drill.on_clone, `<scratch>/sc/rows.py`; each
  row's text first checked to occur once): BASELINE 0, c1-c10 RED.
- The suite on the clone (`python -m pytest -p no:cacheprovider tests/ -q -rs`, the showcase's test run, not
  skipped): 393 passed, none skipped.

### MEDIUM 1: the `--showcase` run the reviewer makes is seen by no test

The test builds the showcase from its parts - `build`, `landing`, `day` and a server it starts itself with
`stand_in` - so main() and board() under `--showcase` run in no test. My probes, on clones, under
tests/test_visitor.py whole: GREEN all four.
- p1: board() starts the page's server without the stand-in (`senv = env`);
- p2: `--showcase` runs no day (main());
- p3: `--showcase`'s landing verdict the operator's, while land.verifier is the verifier (main());
- p4: `--showcase` adds no roles (`build(tmp)`).
The request asked for "a test with `--showcase --no-wait`" (the case above, line 22). The run works today (the case);
nothing keeps it so. A fix: the test runs the demo as the reviewer does (as test_the_demo_runs_to_its_end_... runs
`demo.py --no-wait`), and reads the page while board()'s server is up, so p1-p4 fail. A code round comes back once.

### NOTE 1: the builder's plan is never on the page

The page draws plans only where no question is open (board_server.py:332, `!open.length`); with three open, the
plan step (`day`'s `plan`) is on the record (/api/board's `plans`) and on no screen: no `.plan` element, the effort's
title not in the page's text. The test's plan assertion (row c7) keeps a step the screenshot never shows. Drop it, or
say it is the record's only.

### NOTE 2: "not reported" on 8 of the 12 corner lines

Each corner's day's end gives one of `--now` or `--done`, so the screenshot reads "not reported" on most lines. The
page's look is the reviewer's, with docs/board.png; said here as seen.

`<scratch>/sc/`: frozen/ and case/ (clones at c7d3544), rows.py, probes.json, rows.out, case.sh, shot.py, the
screenshots, the outputs.

## The round (#864) at 34cc975: READY TO LAND

One commit on c7d3544: demo.py (DAY_END's three lines, no plan step), the test, mutations.json, the plan, the
builder's state. `git merge-tree --write-tree main 34cc975`: rc 0.

- MEDIUM 1: the test now runs `demo.py --showcase --keep` as a subprocess and reads /api/board from the demo's own
  server at its "the page:" line, then sends Enter. The rows on clones (`<scratch>/sc/rows.py`, frozen2/ at
  34cc975): BASELINE 0; c1-c6 and c8-c15 RED (14), and my p1-p4 under tests/test_visitor.py whole RED (4).
- NOTE 1: the plan step dropped, with row c7. NOTE 2: each corner gives now, done and next; the test asserts all
  twelve (row c15).
- The case again (`<scratch>/sc/case.sh` at 34cc975, `<scratch>/sc/r2/`): the four corners as before, every line of
  the twelve filled, none startable, three questions open. Enter after 90 s: rc 0, "land.py land builder code ...:
  rc 0", its folder removed.
- The suite on a clone at 34cc975 (`python -m pytest -p no:cacheprovider tests/ -q -rs`): 393 passed, none
  skipped.

Landed 6a8a3a3..8cd2336 as checked (#870): `git range-diff 7a684f4..34cc975 6a8a3a3..8cd2336`, six `=`. No escape:
MEDIUM 1 was this check's own finding.

### NIT 1: one head for three stories

The day's words take one head for the landed commit, the verifier's "checking the greeting's build at" and the
builder's request about the locale option still being built: the shot reads f8fbd4a twice (the operator's "pinned
main at" and the verifier's check), and the request, on the record, names it too. A reader of the screenshot may
notice; the fiction's coherence, not a fault.
