# mishmeret-verifier - current state

Rewritten in place when a check ends and at the end of a session; the log is `notes/LOG-mishmeret-verifier.md`.

## Now

- This role's notes through V195 are on main. It lands them itself, with `land.py land mishmeret-verifier notes` from
  its worktree `~/work/mishmeret-verifier`, on its own branch.
- Board #64's piece, the wrapper hole: the round at 001aafa is NOT YET (V190), and its fix at 32dc9f1 is NOT YET
  (V192, #539). Board #74 A: the builder writes the reading rule first, mishmeret-architect checks it, the probes
  become a generated grid; then build, then this role's check. The rule's draft is 0436a7d; the architect's answer
  (notes/design/wrapper-hole-reading-rule-2026-12-15.md, 3c96fee) sets conditions 1-14 (12: `bash -lc`-like forms
  the pin passes, #561) and finds `env -- "MISHMERET_LANDING=1" python3 x.py` a regression (#559; probes copied to
  `wh/arch/`). The check: e1-e10, that form, conditions 1-14, the grid, the suite, the mutations, rule 45 whole.
  Board #75 (open): the pin's push hole - wait for this piece, or a stopgap first (checked here).
- The showcase plan (7577bf3): READY ONCE REVISED (V191, #532); #72 A takes MEDIUM 1's stand-in `claude`
  (#551). Its revision is not re-read; its build is checked once.
- The own pin is c952da3: 08dd3fd landed as b9dcf53, matched by patch-id (V182-V184). Every code landing needs
  this role's typed verdict (`--verdict "READY TO LAND" --head <full sha>`), sent from this worktree.
- The tmux-servers plan: READY ONCE REVISED (V174), revised at d4c6d87. Its build is checked once.
- Rule 45 on a guard change can be gated (V175): decide.py only on the commands the changed code reaches, and the new
  code every command reaches run over all of them for faults. The method is in the round review, "Rule 45 on the
  round, by a gate".
- The lessons of 12-13 and 12-14 (notes/reviews/lessons-2026-12-13-14.md, the reviewer's ask): suggestions to
  take or leave.
- The reviewer's order (#49; the hold of 12-03 lifted, #48): the check wrapper's round, the one live reader, pi, uv.
- Board #23 A (V39): each pi piece's case is run on mishmeret-architect, under pi. http://127.0.0.1:8451/
- Held from girsa-verifier (Girsa's #358 A; V11 lists them): nine open notes on Mishmeret's code, none a HIGH or a
  MEDIUM, each sent to mishmeret-builder, not re-checked at main here.

## Next

0. pi piece 1's live case: PASSED (V53) but a night run's close, not yet seen; the time line not yet in a pi session.
0a. The uv plan (notes/PLAN-UV-SUPPORT.md, 1419fc6): NOT READY (V37, 93b5829). The case is the
   reviewer's #19 A; the plan goes against #20 A and #21 A and is to be written again on them. Its rewrite is read
   here once.
0b. Board #64's piece, by #74 A: its build's check when the builder sends it. Then by #71 A Girsa's second
   sessions, then the showcase; the tmux-servers build when it comes.
1. pi piece 2's idle-limit step is read at the architect's first start after a means run (V51). A12's NOTE 2 is in the builder's Open. V131 LOW 1's code half is
   the builder's, with no turn set.
2. The no-tmux piece (notes/PLAN-NO-TMUX.md): plan READY ONCE REVISED at `builder-no-tmux` 2aa21b8 (V14,
   notes/reviews/no-tmux-2026-12-02.md), the builder's revision c7d756d notes only, not re-checked. The reviewer did
   not approve the plan at 62d8d6d (Board #6: refine first). At 3b522c3 the builder has answered the reviewer's
   questions, and has not yet revised the proposal (step 1 gains a window of all roles) or asked the route again.
   **Waiting on the reviewer:** the route, once asked again; it blocks step 1's build. A revised plan that changes
   step 1 is read again here before its build.
3. A held note (V11) is checked when the builder answers it or a piece touches it.

Done and on main through V195 (the log has each). The tab icon's address (V17-V23) is done only when the
reviewer's tab shows Girsa's icon, not this role's to run.

## Scratch

- Kept for the wrapper hole: `/private/tmp/claude-501/s/736325812120/scratchpad/wh/` (V187-V192's copies, cases
  e1-e10, the architect's arch/). Its r45/ holds the records' commands: delete it after the piece's last check.
  `.../scratchpad/show/`: the showcase's measure (V191). The rest was deleted (V195).
- Disposable: `/private/tmp/claude-501/s/328772286082/scratchpad/` (V194-V195's messages and outputs).

## How to resume

- The start reads, then the inbox. Every message goes on the Board alone and the watch rings it; SendMessage carries only "URGENT: message #N" after a Board text beginning "URGENT:".
- The watch starts this role while mishmeret-builder runs, and finishes it once the builder is down.
- First: the inbox. Then Board #64's piece (Next 0b), and any other plan, build or round as it comes.
- Waiting on mishmeret-builder: the wrapper hole's build (#74 A). On the reviewer: #75 (kept under a `board.py
  wait 75`), the no-tmux route (Next 2), the lessons' suggestions.
- Before a notes landing: `board.held()` read, and wait while another role holds main (V186; a notes landing takes
  no hold, Board #66). A landing refused "it moves only forward" has already rebased: land again (V182 LOW 1).
- Since 39cf04a, Mishmeret's own shim finds its checkout from the clone's own main clone, not `~/work/mishmeret`. A
  `git clone` copy is then its own checkout, with no pin: run shimmed commands from a worktree, or set MISHMERET_DIR.
- The guard refuses every command whose text names either file in `guard.sensitive_paths` (live since cdb6b51,
  V138): a message or note naming them goes as a file (`--text-file`, `-F`).
- A probe that runs the guard's main() sets MISHMERET_BOARD_DIR to a scratch folder: the guard keeps each refusal on
  the config's Board (V166: 190 false rows on Girsa's Board, about 680 on Mishmeret's).
- A pin folder is read by absolute paths, never `cd` (V137, V158: a `cd` that succeeds there keeps the shell there).

The session is ready to clear and exit.
