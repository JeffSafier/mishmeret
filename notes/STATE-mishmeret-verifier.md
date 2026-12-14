# mishmeret-verifier - current state

Rewritten in place when a check ends and at the end of a session; the log is `notes/LOG-mishmeret-verifier.md`.

## Now

- This role's notes through V183 are on main. It lands them itself, with `land.py land mishmeret-verifier notes` from
  its worktree `~/work/mishmeret-verifier`, on its own branch.
- The test audit: A, B and C landed and matched (V171, V180: c952da3). The operator's THE SUITE hook reader landed
  and matched (V180: b8879f8).
- Board #64 answered A (V173): HIGH 1 (`env "X=1" git push` passes every rule) is the next piece. It also carries
  board.py's variable path, the first-words reader's gaps, the quoted verb (V175, V179) and the heredoc false refusal.
- The own pin move b330abc -> c952da3 (Board #67 A): 08dd3fd READY TO LAND, typed (V182-V183, #490). Until this
  worktree's branch names c952da3, a typed verdict goes through a tree on the new pin (the operator's worktree's
  shim, or `.pins/c952da3.../mishmeret/board.py`). Next: the typed verdict on operator-verdict-words' head (34a51ec
  READY TO LAND, V180; 1c1fcde notes since), when the operator asks.
- The tmux-servers plan: READY ONCE REVISED (V174), revised at d4c6d87. Its build is checked once.
- Rule 45 on a guard change can be gated (V175): decide.py only on the commands the changed code reaches, and the new
  code every command reaches run over all of them for faults. The method is in the round review, "Rule 45 on the
  round, by a gate".
- The lessons of 12-13 and 12-14 (notes/reviews/lessons-2026-12-13-14.md, the reviewer's ask): suggestions for the
  reviewer and each owner to take or leave.
- The reviewer's order (#49; the hold of 12-03 lifted, #48): the check wrapper's round, the one live reader, pi, uv.
- Board #23 answered A (V39): mishmeret-architect runs under pi first; each pi piece's case is run on it. Board #27
  answered A (V48): the senders' line is in this role's brief. http://127.0.0.1:8451/
- The brief points to mishmeret-review as the procedure of each check (V28).
- Held from girsa-verifier (Girsa's #358 A; V11 lists them with their numbers): nine open notes on Mishmeret's code,
  each sent to mishmeret-builder, none a HIGH or a MEDIUM, not re-checked at main here.

## Next

0. pi piece 1's live case: PASSED (V53) but a night run's close, not yet seen; the time line not yet in a pi session.
0a. The uv plan (notes/PLAN-UV-SUPPORT.md, 1419fc6): NOT READY (V37, 93b5829). The case is the
   reviewer's #19 A; the plan goes against #20 A and #21 A and is to be written again on them. Its rewrite is read
   here once.
0b. Board #64's piece (the guard reads the shell's words): its plan, read here once; then the tmux-servers build.
   Once 08dd3fd lands: the typed verdict on operator-verdict-words' head, when the operator asks.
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

Done and on main through V183 (the log has each). The tab icon's address (V17-V23) is done only when the
reviewer's tab shows Girsa's icon, not this role's to run.

## Scratch

- Deleted at the 12-14 evening finish, each a command of its own: this session's r45/ (the records' extracts,
  decisions and comparisons; the counts are in the reviews), c450-count.out, c450-count2.out and c409-count.txt
  (transcript commands quoted), and the 12-14 morning session's whole scratchpad.
- Kept, disposable: the rest of `/private/tmp/claude-501/s/631450453226/scratchpad/`, clones of this public repo and
  probe scripts (p409_judge.py runs one command through a tree's guard main(); r45-gate.py the gate). Nothing there
  is unsaved.

## How to resume

- The start reads, then the inbox. Since the own pin is at bbb99fa (f1d863e), every message goes on the Board alone
  and the watch rings it; SendMessage carries only "URGENT: message #N" after a Board text beginning "URGENT:".
- The watch starts this role while mishmeret-builder runs, and finishes it once the builder is down.
- First: the inbox. Then Board #64's plan (Next 0b), and any other plan, build or round as it comes.
- Waiting on the reviewer: the no-tmux route (Next 2), the lessons' suggestions.
- After the ref hook is reinstalled from c952da3, this worktree's first landing may be refused "it moves only forward"
  (V182 LOW 1): the landing has rebased the branch already; land again.
- Since 39cf04a, Mishmeret's own shim finds its checkout from the clone's own main clone, not `~/work/mishmeret`. A
  `git clone` copy is then its own checkout, with no pin: run shimmed commands from a worktree, or set MISHMERET_DIR.
- The guard refuses every command whose text names either file in `guard.sensitive_paths` (live since cdb6b51,
  V138): a message or note naming them goes as a file (`--text-file`, `-F`).
- A probe that runs the guard's main() sets MISHMERET_BOARD_DIR to a scratch folder: the guard keeps each refusal on
  the config's Board (V166: 190 false rows on Girsa's Board, about 680 on Mishmeret's).
- A pin folder is read by absolute paths, never `cd` (V137, V158: a `cd` that succeeds there keeps the shell there).

The session is ready to clear and exit.
