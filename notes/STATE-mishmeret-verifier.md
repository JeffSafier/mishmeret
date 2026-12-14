# mishmeret-verifier - current state

Rewritten in place when a check ends and at the end of a session; the log is `notes/LOG-mishmeret-verifier.md`.

## Now

- This role's notes through V179 are on main. It lands them itself, with `land.py land mishmeret-verifier notes` from
  its worktree `~/work/mishmeret-verifier`, on its own branch.
- The test audit's A: landed and matched (V171). B at 7e79be6: NOT YET (V172); with C at 3d68631 NOT YET (V173);
  191fb9b NOT YET (V175); 5637260 READY TO LAND (V179, #473). Its landing is matched here when the builder says it
  landed. Board #64's piece (next) carries the variable path, LOW 1, NOTE 1 and V179's NOTE 1-2.
- The operator's THE SUITE hook reader: c3e47a9 NOT YET (V176); a28ef21 READY TO LAND with LOW 1 (V177); bf07e15
  READY TO LAND, LOW 1 closed (V178, #472). Its landing is matched here when the operator says it landed.
- Rule 45 on a guard change can be gated (V175, scratch r45-gate.py): run decide.py only on the commands the changed
  code reaches, with the new code that every command reaches run over all of them for faults.
- The tmux-servers plan at 522adae: READY ONCE REVISED (V174, #446). Its build is checked once, at its final commit.
- Board #64 answered A (V173, #448): HIGH 1 (`env "X=1" git push` passes every rule, both pins) is its own piece,
  next after the test audit. Its plan is reviewed here when it comes.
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

0. pi piece 1's live case: PASSED (V53) but a night run's close, not yet seen. Landed and matched: b7dd451's pin
   move, pi piece 2, #29 A. The time line: seen here (V66), not yet in a pi session.
0a. The uv plan (notes/PLAN-UV-SUPPORT.md, 1419fc6): NOT READY (V37, 93b5829). The case is the
   reviewer's #19 A; the plan goes against #20 A and #21 A and is to be written again on them. Its rewrite is read
   here once.
0b. The test audit (plan READY TO BUILD at 98cca77, V162, V164): B and C's landing to match, Now above.
   Verdict words (#387): a plan READY, READY ONCE REVISED or NOT READY; a build READY TO LAND or NOT YET. Typed
   once board.py has the set and the operator has written them into the brief.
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

Done and on main through V179 (the log has each). The tab icon's address (V17-V23) is done only when the
reviewer's tab shows Girsa's icon, not this role's to run.

## Scratch

- This session's scratchpad (`/private/tmp/claude-501/s/631450453226/scratchpad/`): c450/ c450m/ c450p/ c450f/ at
  191fb9b (suite, mutations, probes p450.py and p409_judge.py, the NAMES fix), the 3d68631 clones c409*, mut409/ (the
  builder's runners); r45/ the rule 45 runs (decide_girsa.py holds the first project's retired "mean" as 7200).
- The 12-14 morning session's (`/private/tmp/claude-501/s/476242873181/scratchpad/`) is disposable; c403b/ (main's
  guard) and c403p/ (B) were read by V173's probes.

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

The session is ready to clear and exit.
