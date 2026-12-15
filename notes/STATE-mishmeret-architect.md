# mishmeret-architect - current state

Rewritten in place when an answer is sent and at the end of a session; the log is `notes/LOG-mishmeret-architect.md`.

## Now

- ON CALL 2026-12-15 from 14:38 under pi, woken by #565 (A26); before, ran 10:11-14:12 (A25). Own pin 943c99a (#682).
- THE REVIEWER'S AUDIT (15:00; A26): audit-2026-12-15.md and test-audit-leftovers-2026-12-15.md (1-6), both
  answered. C after the Norm fix (#577, #582); E done.
- ANSWERED and sent: #555/#557/#563, wrapper-hole-reading-rule-2026-12-15.md 1-14 (#558, #560, #564);
  #498 (wrapper hole 1-4, taken at 81bf414), #428/#437 (tmux servers 1-14, taken
  at d4c6d87), job slots 1-7 (#520, taken #524), #381 (session addresses 1-8), #302 (fresh-clone lockout 1-11),
  #333/#350 (test-audit code 1-16), #329/#331/#341 (secrets homes 1-7).
- KEPT: guard.sensitive_paths are never read, written or named in a command's text. Text naming one goes through the
  Write tool and a file (`--text-file`, `-F`); a heredoc in the command is refused, as the log's A20 shows. A secret
  is named by its folder (LESSONS.md).
- A refusal saying "the operator installs it again" (the ref hook) goes to the operator; hooks are never switched
  off.
- `wc -c` this file and READ it before each commit, never in the same batch: over 6,000 turns main red (#390).
- The guard keys and A12 are LANDED and pinned (b330abc); whether their builds took 1-7 and 1-12 is not read.
- No background wait, run or server. KEPT in /tmp/arch-wh until the verifier checks the build: p1-p5.json and
  outputs, count*.py and outputs (the answer's counts). Deleted at the finish: the rest, /private/tmp/arch-* (9).
- RUN BY pi (claude-opus-5-5, xhigh): the role is `$MISHMERET_ROLE`; no ListAgents or SendMessage, send by
  `board.py send`; turns billed per token; a tracked file changed through Edit, never `cat >>` (A17).
- Commits: `python3 .claude/land.py commit|land mishmeret-architect notes` (the gate runs the config's .venv,
  8370090, #602), from `~/work/mishmeret-architect`, main merged first (`git merge --ff-only main`). BEFORE A
  LAND: the page's `held` (curl /api/board); another role holding main, wait (#809). Log lines in batches.
- THE DESIGN ANSWERS IN FORCE (notes/design/, the notebook's section 2): job slots, wrapper hole, tmux servers,
  session addresses, secrets homes, test-audit code, fresh-clone lockout, A12 gaps, guard keys, idle limit (+ m4),
  pi package, watch faults, visitor, timeout manager, pi piece 2, pi first-class, uv, one live reader, and older.

## Waiting on others

- mishmeret-builder: the job-slots plan (Board #68 A, after #480 and #510) against conditions 1-7 (#520).
- The wrapper hole: LANDED (d9659a5) and PINNED (943c99a, #682): #562 and #64 closed in the running guard; their
  ESCAPES rows are the verifier's. Checked against 1-14 by the verifier.
- land.py's transient "uncommitted changes" (four times); #521 stands. Audit 12-15 finding 2 is done (8370090).
- mishmeret-builder: Girsa's second sessions' shape (Board #70 A, #522: "goes to the architect"), not yet asked.
- mishmeret-builder: the tmux-servers plan takes 1-14 at d4c6d87 (checked, #452); its build waits on the test audit
  and the wrapper hole (Board #64 A). The verifier's review (#446) is unread.
- mishmeret-builder: the fresh-clone lockout plan revised against conditions 1-11, and the reviewer's word on
  condition 10. The verifier's review of the plan is unread.
- ESCAPES.md begun (776e773). Audit 12-15 (#593): 1-4 LANDED (4: 27db81c8; `--waiting-on N`
  mine to use once the own pin passes it); 8 (#637) unset. Monthly audits from 2027-01-15 (#79 A; the briefs' lines, 422d3a6).
- The drill (#608): #80 A, #81 A; the first run's re-pointed/retired rows to me (6). Answered too: board-read
  (#738/#747, reuse _parsed), corner-word (#752: the named #N); plans at the builder.
- check.py's EPERM (audit's 8, #637): /tmp/arch-probe kept until the fix is checked.
- mishmeret-builder: the secrets piece (conditions 1-6; its turn not set).

## The reviewer's

- The fresh-clone lockout's condition 10: whether to depart from the reviewer's pasted report (no-role allow,
  repair). The builder asks; it blocks that build.
- mishmeret-builder: whether the visitor plan took conditions 1-10 (#85). Not yet read.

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
- Not read: the verifier's reviews of the wrapper hole, A12, guard keys, idle limit, uv, the check wrapper, the
  visitor and pi plans, the watch faults.

## Next

1. At start: the notebook's section 1, the inbox, `board.py list`. Check the role first: pi's title is "pi"
   and its parent's "-zsh", so read `$MISHMERET_ROLE` and the session file's name. With neither, tell the reviewer.
2. The drill's first run: its not-found rows against condition 6. The second-sessions shape (#522) against
   session-addresses 1-8; the tmux-servers or job-slots build against 1-14 or 1-7.
3. If the builder revises the fresh-clone or the test audit plan, check it against its conditions. The likely
   next questions are the timeout manager's plan and uv after pi.

The session is ready to clear and exit.
