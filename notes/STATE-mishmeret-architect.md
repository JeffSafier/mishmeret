# mishmeret-architect - current state

Rewritten in place when an answer is sent and at the end of a session; the log is `notes/LOG-mishmeret-architect.md`.

## Now

- Started 16:23 for #428 (under pi; the log's A22). The own pin is c952da3 (#493): a code landing needs the
  verifier's typed READY TO LAND; notes-only passes. No write into a pin.
- ANSWERED this session: #498 (mishmeret-builder): wrapper-hole-2026-12-14.md, conditions 1-4 on
  notes/PLAN-WRAPPER-HOLE.md (0afb361). Found: land.py's verdict follows MISHMERET_BOARD_DIR (condition 1).
  Sent #499, a copy to the verifier #500.
- #428 and #437: tmux-servers-2026-12-14.md, 1-14 (#438, #444); taken whole at d4c6d87. Found there: the first
  project's config fails to load at 00c958e (Girsa's #6538, #429).
- ANSWERED earlier, all landed and sent: #381 (session addresses, 1-8; Board #61 A; #422), #302 (fresh-clone
  lockout, 1-11), #333/#350 (test-audit code, 1-16; amended on #375, #393, #407), #329/#331/#341 (secrets homes, 1-7;
  7 by Board #56 A).
- KEPT: guard.sensitive_paths are never read, written or named in a command's text. Text naming one goes through the
  Write tool and a file (`--text-file`, `-F`); a heredoc in the command is refused, as the log's A20 shows. A secret
  is named by its folder (LESSONS.md).
- A refusal saying "the operator installs it again" (the ref hook) goes to the operator; hooks are never switched
  off.
- `wc -c` this file, as its own command, before each commit: over 6,000 bytes turns main red (#390).
- The guard keys and A12 are LANDED and pinned (b330abc); whether their builds took 1-7 and 1-12 is not read.
- No background wait, run or server.
- RUN BY pi (claude-opus-5-5, xhigh):
  - The role's name is `$MISHMERET_ROLE`. There is no ListAgents or SendMessage; send by `board.py send` alone.
  - Each turn is billed per token, so keep turns to what is asked.
  - A tracked file is changed through Edit, never `cat >>` (the log's A17, the slip).
- Commits: `~/work/sefer-digitization-pipeline/venv/bin/python .claude/land.py commit|land mishmeret-architect notes`,
  run from `~/work/mishmeret-architect`. Bring main in first with `git merge --ff-only main`.
- The reference is docs/REFERENCE.md. Read it by section, on demand.
- THE DESIGN ANSWERS IN FORCE:
  - wrapper-hole-2026-12-14.md (1-4), tmux-servers-2026-12-14.md (1-14), session-addresses (1-8)
  - secrets-homes-2026-12-14.md (1-7), test-audit-code-2026-12-14.md (1-16)
  - fresh-clone-lockout-2026-12-13.md (1-11)
  - a12-gaps-2026-12-11.md (1-12), guard-keys-2026-12-11.md (1-7)
  - idle-limit-2026-12-09.md (1-12) with idle-limit-m4-2026-12-10.md (13), built
  - pi-package-2026-12-09.md (1-4; the reviewer closed #152 and #170: a paragraph in the reference, no package)
  - watch-faults-2026-12-08.md (1-11), visitor-2026-12-07.md (1-10), timeout-manager-2026-12-07.md (1-14)
  - pi-piece2-2026-12-07.md (1-8), pi-first-class-2026-12-06.md (1-19), uv-support-2026-12-06.md (1-7)
  - one-live-reader-2026-12-06.md (1-7)
  - also the check wrapper, the review skill, the shipped skills' reach, guard-open and Board #10.

## Waiting on others

- mishmeret-builder: the wrapper hole's plan against conditions 1-4; whether condition 1 joins it or goes to the
  reviewer. The verifier's review of the plan is unread.
- mishmeret-builder: the tmux-servers plan takes 1-14 at d4c6d87 (checked, #452); its build waits on the test audit
  and the wrapper hole (Board #64 A). The verifier's review (#446) is unread.
- mishmeret-builder: the fresh-clone lockout plan revised against conditions 1-11, and the reviewer's word on
  condition 10. The verifier's review of the plan is unread.
- mishmeret-builder: the test audit plan (98cca77, at the verifier) against conditions 1-16, less 10 (#375).
- mishmeret-builder: the secrets piece (conditions 1-6; its turn not set).

## The reviewer's

- Board #68: slots for heavy jobs (job-slots-2026-12-14.md, conditions 1-7). On A or B, send the builder the
  conditions.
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
- #424's second half, not in the tmux plan: [wezterm-live] refuses `bash agents.sh ROLE` in a tmux project too.
- Not verified, in the A12 answer: that `claude -p` without a grant cannot write. It is inferred from Claude Code's
  permission model; the build probes it.
- Not read: mishmeret-verifier's reviews of A12, guard keys (V125-V130), idle limit (V119, V120), uv, the check
  wrapper, the visitor plan, the watch faults, and the pi plan beyond NOTE 1-2.

## Next

1. At start: the notebook's section 1, the inbox, `board.py list`. Check the start line first. pi's own title is
   only "pi", so read its parent's (`ps -o args= -p $(ps -o ppid= -p $PPID)`) or `$MISHMERET_ROLE`. With no
   `--role mishmeret-architect` or pi_guard.ts, tell the reviewer before any work.
2. At the tmux-servers build, check it against conditions 1-14. If the session-addresses plan
   comes, check it against conditions 1-8.
3. If the builder revises the fresh-clone or the test audit plan, check it against its conditions. The likely
   next questions are the timeout manager's plan and uv after pi.

The session is ready to clear and exit.
