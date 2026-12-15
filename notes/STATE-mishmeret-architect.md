# mishmeret-architect - current state

Rewritten in place when an answer is sent and at the end of a session; the log is `notes/LOG-mishmeret-architect.md`.

## Now

- ON CALL 2026-12-15 from 14:38 under pi, woken by #565 (A26); before, ran 10:11-14:12 (A25). Own pin c952da3.
- THE REVIEWER'S AUDIT (15:00, "A go. B leftovers go"; A26): A, audit-2026-12-15.md (should fix 1-4); B,
  test-audit-leftovers-2026-12-15.md (1-6); Board #79 (the cadence). C and E with the operator (#575); D waits.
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
- Commits: `~/work/sefer-digitization-pipeline/venv/bin/python .claude/land.py commit|land mishmeret-architect notes`,
  run from `~/work/mishmeret-architect`. Bring main in first with `git merge --ff-only main`.
- The reference is docs/REFERENCE.md. Read it by section, on demand.
- THE DESIGN ANSWERS IN FORCE (notes/design/, the notebook's section 2): job slots, wrapper hole, tmux servers,
  session addresses, secrets homes, test-audit code, fresh-clone lockout, A12 gaps, guard keys, idle limit (+ m4),
  pi package, watch faults, visitor, timeout manager, pi piece 2, pi first-class, uv, one live reader, and older.

## Waiting on others

- mishmeret-builder: the job-slots plan (Board #68 A, after #480 and #510) against conditions 1-7 (#520).
- mishmeret-builder: the grid's run (25,010 rows, #564) and the reading rule revised against 1-14, and the
  reviewer's word on item 13's wrappers (now or next piece), which the builder puts. Check each against 1-14.
- #562's hole in the pin (`bash -lc 'git push ...'`): Board #75 A (#565), it waits for the wrapper-hole piece, no
  stopgap. land.py's transient "uncommitted changes" (a third time today); #521 stands.
- mishmeret-builder: Girsa's second sessions' shape (Board #70 A, #522: "goes to the architect"), not yet asked.
- mishmeret-builder: the tmux-servers plan takes 1-14 at d4c6d87 (checked, #452); its build waits on the test audit
  and the wrapper hole (Board #64 A). The verifier's review (#446) is unread.
- mishmeret-builder: the fresh-clone lockout plan revised against conditions 1-11, and the reviewer's word on
  condition 10. The verifier's review of the plan is unread.
- mishmeret-verifier: ESCAPES.md's first rows (test-audit 14; leftovers condition 1), overdue; not yet sent.
- mishmeret-builder: the secrets piece (conditions 1-6; its turn not set).

## The reviewer's

- The fresh-clone lockout's condition 10: whether to depart from the reviewer's pasted report (no-role allow,
  repair). The builder asks; it blocks that build.
- mishmeret-builder: whether the visitor plan took conditions 1-10 (#85). Not yet read.
- Board #79: the audit's cadence. And which of audit-2026-12-15.md's findings (1-7) to fix: asked in the pane.

## Open, not the reviewer's

- Candidates with a case, not proposed:
  - shell writes by non-operators into the main clone: at least 283 rows on the first project; a door beside
    [main-tree-edit]; a plan of its own once A12's one reader exists;
  - two roles waiting on each other, read from the corners (21 of an hour or more on Girsa's record, 0 on
    Mishmeret's; offered in #229);
  - the guard passes `~/work/CLAUDE.md` (the log's A07; the guard keys' plan leaves it out).
- `tmux send-keys`, `wezterm cli send-text` into another role's pane, and `tmux respawn-pane -k` on any target: pass
  the guard (a named cost; not proposed).
- #424's second half, not in the tmux plan: [wezterm-live] refuses `bash agents.sh ROLE` in a tmux project too.
- Not verified, in the A12 answer: that `claude -p` without a grant cannot write. It is inferred from Claude Code's
  permission model; the build probes it.
- Not read: mishmeret-verifier's reviews of the wrapper hole (my answers are written), A12, guard keys (V125-V130), idle limit (V119, V120), uv, the check
  wrapper, the visitor plan, the watch faults, and the pi plan beyond NOTE 1-2.

## Next

1. At start: the notebook's section 1, the inbox, `board.py list`. Check the role first: pi's title is "pi"
   and its parent's "-zsh", so read `$MISHMERET_ROLE` and the session file's name. With neither, tell the reviewer.
2. When the wrapper hole's revision or grid counts come, check them against wrapper-hole-reading-rule 1-14.
   When the second-sessions shape comes (#522), check it against session-addresses 1-8. At the tmux-servers or
   job-slots build, check it against 1-14 or 1-7.
3. If the builder revises the fresh-clone or the test audit plan, check it against its conditions. The likely
   next questions are the timeout manager's plan and uv after pi.

The session is ready to clear and exit.
