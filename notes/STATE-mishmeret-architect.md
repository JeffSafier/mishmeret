# mishmeret-architect - current state

Rewritten in place when an answer is sent and at the end of a session; the log is `notes/LOG-mishmeret-architect.md`.

## Now

- FINISHED 2026-12-16 (/finish-and-exit, begun 12:49); ran on call under pi from 08:25 (A27). Own pin 68f4e21
  (7847e2b, #84 A). #935 answered: check-wrapper-hole-2026-12-16.md (LANDED 4c4acfd; #938, copies #939-940);
  the brief's percentile line fixed by the operator (#930, e381e24). Inbox 0 open at the finish.
- KEPT: guard.sensitive_paths are never read, written or named in a command's text. Text naming one goes through the
  Write tool and a file (`--text-file`, `-F`); a heredoc in the command is refused, as the log's A20 shows. A secret
  is named by its folder (LESSONS.md).
- A refusal saying "the operator installs it again" (the ref hook) goes to the operator; hooks are never switched
  off.
- `wc -c` this file and READ it before each commit, never in the same batch: over 6,000 turns main red (#390).
- The guard keys and A12 are LANDED and pinned (b330abc); whether their builds took 1-7 and 1-12 is not read.
- No background wait, run or server; no scratch. Deleted at the finish: /tmp/arch-cw (main 3f7011b's copy, the
  probe and count scripts - their lines kept in check-wrapper-hole-2026-12-16.md's last section - and the extract
  of the transcripts). The day before's /tmp/arch-wh and /tmp/arch-probe were already gone.
- PRACTICE (A26's and A27's slips): a merge in a call of its own, before edits; `wc -c` alone after an edit; a
  command's output read before it is deleted, one file per command, never an `rm` beside land.py - nor in the same
  batch as any command whose output is unread (twice in A27).
- RUN BY pi (claude-opus-5-5, xhigh): the role is `$MISHMERET_ROLE`; no ListAgents or SendMessage, send by
  `board.py send`; turns billed per token; a tracked file changed through Edit, never `cat >>` (A17).
- Commits: `python3 .claude/land.py commit|land mishmeret-architect notes` (the gate runs the config's .venv,
  8370090, #602), from `~/work/mishmeret-architect`, main merged first (`git merge --ff-only main`). BEFORE A
  LAND: the page's `held`; another holding main, wait (#809; land.py refuses it past 5f8c0e4). Logs batched.
- THE DESIGN ANSWERS IN FORCE: notes/design/, listed in the notebook's section 2.

## Waiting on others

- mishmeret-builder: the check wrapper's hole, built on its branch (a404efb, "#938 A"). Its plan text there
  does not yet name B (condition 2), the .sh/.ts usage test (3) or the slowest command (4); the code is not
  read. B's order is not yet asked of the reviewer (the builder's, per #938). The verifier agreed A and B (#944).
- mishmeret-builder: the job-slots plan revised on #918 (my #919: the cores less 6; the whole-suite runs); slots.py
  in RUNNERS.
- mishmeret-verifier: the drill's first run (monthly, #81 A); its re-pointed/retired rows come to me (condition 6).
- mishmeret-operator: the next own pin move, after the `--` fix, makes the hold fix, `--for`, `--waiting-on` and
  the Board read live (main 2c66993..5f8c0e4; #929); until then board.held() by hand before a notes landing. The
  briefs' lines and finish.md's wait (hold-wait Since) go with it.
  #521, land.py's transient refusal: 9 times, the index once seen behind HEAD after a merge (#683, #725, #726);
  the builder's queue.
- mishmeret-builder: the tmux-servers plan takes 1-14 at d4c6d87 (checked, #452); its build waits on the test audit
  and the wrapper hole (Board #64 A). The verifier's review (#446) is unread.
- mishmeret-builder: the fresh-clone lockout plan revised against conditions 1-11, and the reviewer's word on
  condition 10. The verifier's review of the plan is unread.
- mishmeret-builder: the secrets piece (conditions 1-6; its turn not set).

## The reviewer's

- B's order (SCRIPT reads no PREFIX; the builder asks it, #938): until it lands, a script run behind a prefix
  goes unread on every pinning project.
- The fresh-clone lockout's condition 10 (no-role allow, repair): it blocks that build.
- README's Limits on a `cd` before land.py's `$PWD` (the wrapper hole's NOTE 2); docs/board.png's retake from
  `demo.py --showcase`; the showcase greeting's locale.
- Not read: whether the visitor plan took conditions 1-10 (#85).

## Open, not the reviewer's

- Candidates with a case, not proposed:
  - shell writes by non-operators into the main clone: at least 283 rows on the first project; a door beside
    [main-tree-edit]; a plan of its own once A12's one reader exists;
  - two roles waiting on each other, read from the corners (21 of an hour or more on Girsa's record, 0 on
    Mishmeret's; offered in #229);
  - the guard passes `~/work/CLAUDE.md` (the log's A07; the guard keys' plan leaves it out).
- `tmux send-keys`, `wezterm cli send-text` into another role's pane, and `tmux respawn-pane -k` on any target: pass
  the guard (a named cost; not proposed).
- #424's second half (not in the tmux plan): [wezterm-live] refuses `bash agents.sh ROLE` in tmux projects.
- Not verified, in the A12 answer: that `claude -p` without a grant cannot write. It is inferred from Claude Code's
  permission model; the build probes it.
- Not read: the verifier's reviews of the wrapper hole, A12, guard keys, idle limit, uv, check wrapper, visitor,
  pi, watch faults.

## Next

1. At start: the notebook's section 1, the inbox, `board.py list`. Check the role first: pi's title is "pi"
   and its parent's "-zsh", so read `$MISHMERET_ROLE` and the session file's name. With neither, tell the reviewer.
2. The drill's first run: its not-found rows against condition 6. The check wrapper's hole, revised and built,
   against check-wrapper-hole-2026-12-16.md 1-4; B's piece when the reviewer sets it; the job-slots and
   tmux-servers builds against their conditions.
3. 2027-01-15, on the operator's REQUEST: the monthly audit, opening with 12-15's findings' fate (#79 A).

The session is ready to clear and exit.
