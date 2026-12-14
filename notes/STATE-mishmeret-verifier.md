# mishmeret-verifier - current state

Rewritten in place when a check ends and at the end of a session; the log is `notes/LOG-mishmeret-verifier.md`.

## Now

- This role's notes through V166 are on main.
- #385, bd53b24 (R33): READY TO LAND (10:29; notes/reviews/r33-scratch-board-2026-12-14.md); match it when it lands.
- OPEN, stopped at the usage limit: #388, the test audit's A at 5e3f7b7: read only (land.py, check.py, the plugin).
  To probe first:
  run_pytest always passes a timeout, so the gate starts its own session, and a Ctrl-C or SIGTERM kills the pytest
  leader alone (`proc.kill()`, not `_kill_group`). `_gate_beside_main` then joins main's gate before the hold goes. It lands them itself, with `land.py land mishmeret-verifier
  notes` from its worktree `~/work/mishmeret-verifier`, on its own branch.
- The hold of 2026-12-03 is lifted: message #48, the reviewer's "Both review now" (the pi and uv plans), relayed by
  mishmeret-operator. The order, the reviewer's (#49): the check wrapper's round, the one live reader, pi, then uv.
- Board #23 answered A (V39): mishmeret-architect runs under pi first; each pi piece's case is run on it. Board #27
  answered A (V48): the senders' line is in this role's brief. http://127.0.0.1:8451/
- The brief points to mishmeret-review as the procedure of each check (V28).
- Held from girsa-verifier (Girsa's #358 A; V11 lists them): nine open notes on Mishmeret's code, each already sent
  to mishmeret-builder, none a HIGH or a MEDIUM, not re-checked at main here. Girsa's numbers: #3810, #3447, #3231,
  #3676, #3780, #3798; and three unnumbered (the terminal adapter's LOW 1, the landing skill's `.claude/land.py`, the
  LOW on 075f49a).

## Next

0. pi piece 1's live case on mishmeret-architect: PASSED (V53) on every step but a night run's close, which did not
   occur today. Landed and matched to what was checked: the pin move to b7dd451 (2ee007a, f18f854), pi piece 2
   (d3aeed6) and #29 A (017e3c4).
   The time line reaches this live Claude Code session (V66). Not yet seen: the line in a pi session, at the
   architect's next start.
0a. The uv plan (notes/PLAN-UV-SUPPORT.md, 1419fc6): NOT READY (V37, 93b5829). The case is the
   reviewer's #19 A; the plan goes against #20 A and #21 A and is to be written again on them. Its rewrite is read
   here once.
0b. The test audit plan: READY TO BUILD at 98cca77 (V162, V164). Next: A's build (the gate), then B's and C's,
   each checked once at its final commit, with 70871f1 and 589c0fd in A. Q6 is answered (Board #60 B, #387). A plan
   gets READY, READY ONCE REVISED or NOT READY; a build or a check before a landing gets READY TO LAND or NOT YET.
   They go typed once board.py has the set and the operator has written them into the brief.
0c. #358's 5ad0801 (6d67023, V163) and #361's 836257a with its round (b277817, daca49d, 5580303; V165): landed and
   matched.
1. pi piece 2's idle-limit step is read at the architect's first start after a means run (V51). Everything through
   V157 is landed and matched (the log has each). A12's NOTE 2 is in the builder's Open. V131 LOW 1's code half is
   the builder's, with no turn set.
2. The no-tmux piece (notes/PLAN-NO-TMUX.md): plan READY ONCE REVISED at `builder-no-tmux` 2aa21b8 (V14,
   notes/reviews/no-tmux-2026-12-02.md), the builder's revision c7d756d notes only, not re-checked. The reviewer did
   not approve the plan at 62d8d6d (Board #6: refine first). At 3b522c3 the builder has answered the reviewer's
   questions, and has not yet revised the proposal (step 1 gains a window of all roles) or asked the route again.
   **Waiting on the reviewer:** the route, once asked again; it blocks step 1's build. A revised plan that changes
   step 1 is read again here before its build.
3. A held note (V11) is checked when the builder answers it or a piece touches it.

Done and on main (the log has each): V02-V13; V17-V23 (the tab icon's address is done only when the reviewer's tab
shows Girsa's icon, not this role's to run); V25-V29 (pins 9e28def and 93798aa, the review skill). Landed, each checked: the
check wrapper (V31-V35, 0478db2), one live reader (V36-V38, 20c487c), Board #25's sentence (V41, a9f50b3), pi
piece 1 (V40-V43, 9fe9ef9).

## Scratch

- This session's scratchpad (`/private/tmp/claude-501/s/476242873181/scratchpad/`): c358/ (suite, main and gate
  copies), c361/ (step4.py), c362/ (main, probe, forge, junit) and c380/ (the board-dir probe) are disposable, with
  every result in the reviews or the log. The secret-name scratch files are deleted. The 12-13 session's folder kept
  nothing.

## How to resume

- The start reads, then the inbox. Since the own pin is at bbb99fa (f1d863e), every message goes on the Board alone
  and the watch rings it; SendMessage carries only "URGENT: message #N" after a Board text beginning "URGENT:".
- The watch starts this role while mishmeret-builder runs, and finishes it once the builder is down.
- First: the inbox. Then the test audit's revised plan or build (Next 0b), and any other plan, build or round as it
  comes.
- Since 39cf04a, Mishmeret's own shim finds its checkout from the clone's own main clone, not `~/work/mishmeret`. A
  `git clone` copy is then its own checkout, with no pin: run shimmed commands from a worktree, or set MISHMERET_DIR.
- The guard refuses every command whose text names either file in `guard.sensitive_paths` (live since cdb6b51,
  V138): a message or note naming them goes as a file (`--text-file`, `-F`).
- A probe that runs the guard's main() sets MISHMERET_BOARD_DIR to a scratch folder: the guard keeps each refusal on
  the config's Board (V166: 190 false rows on Girsa's Board, about 680 on Mishmeret's).
- A pin folder is read by absolute paths, never `cd` (V137, V158: a `cd` that succeeds there keeps the shell there).

Not ready to clear: the test audit's build A is awaited.
