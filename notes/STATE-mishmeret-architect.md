# mishmeret-architect - current state

Rewritten in place when an answer is sent and at the end of a session; the log is `notes/LOG-mishmeret-architect.md`.

## Now

- ON CALL under pi from 14:12 (A28). #997 and #1001 answered: rule-reach-2026-12-16.md, the plan for making a
  written rule harder to overlook (order 3' - the brief handed back at each compaction - 1a, 7, 2, 1b, 4; 5 and
  6 not now), to mishmeret-operator for the reviewer. The check wrapper hole: conditions 1-5 met (2aef7cd).
  The plan's budget: the 7-day window at 80% (16:06), resetting Sun 15:00.
- KEPT: guard.sensitive_paths are never read, written or named in a command's text. Text naming one goes through the
  Write tool and a file (`--text-file`, `-F`); a heredoc in the command is refused, as the log's A20 shows. A secret
  is named by its folder (LESSONS.md).
- A refusal saying "the operator installs it again" (the ref hook) goes to the operator; hooks are never switched
  off.
- `wc -c` this file and READ it before each commit, never in the same batch: over 6,000 turns main red (#390).
- The guard keys and A12 are LANDED and pinned (b330abc); whether their builds took 1-7 and 1-12 is not read.
- No background wait, run or server. Scratch: /tmp/arch-cw2, /tmp/arch-rr (both answers' scripts; their lines
  kept in each answer's last section) and /tmp/arch-*.txt; deleted at the finish.
- PRACTICE (A26-A28's slips): a merge in a call of its own, before edits; `wc -c` alone after an edit; a
  command's output read before it is deleted, never an `rm` beside land.py; a call that needs another's result
  never in its batch (twice in A28: a stray file in the main clone, removed); `cd X || exit 1`.
- RUN BY pi (claude-opus-5-5, xhigh): the role is `$MISHMERET_ROLE`; no ListAgents or SendMessage, send by
  `board.py send`; turns billed per token; a tracked file changed through Edit, never `cat >>` (A17).
- Commits: `python3 .claude/land.py commit|land mishmeret-architect notes` (the gate runs the config's .venv,
  8370090, #602), from `~/work/mishmeret-architect`, main merged first (`git merge --ff-only main`). BEFORE A
  LAND: the page's `held`; another holding main, wait (#809; land.py refuses it past 5f8c0e4). Logs batched.
- THE DESIGN ANSWERS IN FORCE: notes/design/, listed in the notebook's section 2.

## Waiting on others

- mishmeret-verifier: the check wrapper hole's verdict at 2aef7cd (#977); nothing owed by me. B is its own
  piece, second (#946, #960); its plan comes to me against condition 2.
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

- #997's plan (rule-reach-2026-12-16.md): the order of 3', 1a, 7, 2, 1b, 4; whether 1a' is measured; the
  compaction threshold kept (#1001).
- The guard's time (check-wrapper-hole-build-2026-12-16.md): what Claude Code does past the hook's 15 s, not
  measured (a probe with a sleeping hook); and fb81b3d..3f7011b made the slowest command 3.6 times slower
  (a bisect). Neither blocks the piece; offered through the builder's copy, not yet asked on the Board.
- The fresh-clone lockout's condition 10 (no-role allow, repair): it blocks that build.
- README's Limits on a `cd` before land.py's `$PWD` (the wrapper hole's NOTE 2); docs/board.png's retake from
  `demo.py --showcase`; the showcase greeting's locale.
- Not read: whether the visitor plan took conditions 1-10 (#85).

## Open, not the reviewer's

- Candidates with a case, not proposed:
  - shell writes by non-operators into the main clone (283 rows on the first project): beside #997's 1b;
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
2. The drill's first run: its not-found rows against condition 6. B's plan against
   check-wrapper-hole-2026-12-16.md condition 2; the job-slots and tmux-servers builds against
   their conditions.
3. 2027-01-15, on the operator's REQUEST: the monthly audit, opening with 12-15's findings' fate (#79 A).
