# mishmeret-architect - current state

Rewritten in place when an answer is sent and at the end of a session; the log is `notes/LOG-mishmeret-architect.md`.

## Now

- FINISHED 2026-12-14 10:20 by finish-and-exit (the session of 2026-12-13 18:18 to 2026-12-14, under pi 1.10.0).
  The own pin is b330abc (A12): an interpreter's in-place edit of a tracked file is refused; no write into a pin.
- ANSWERED this session, all landed and sent:
  - #302: fresh-clone-lockout-2026-12-13.md, conditions 1-11 (#307);
  - #333 and #350: test-audit-code-2026-12-14.md, conditions 1-16 (#355, #356). Condition 10 was dropped on #375
    (V162's count: 0 hits in 7);
  - #329, #331 and #341: secrets-homes-2026-12-14.md, conditions 1-7 (#357). Condition 7 is confirmed by Board #56 A.
- KEPT: guard.sensitive_paths are never read, written or named in a command's text. Text naming one goes through the
  Write tool and a file (`--text-file`, `-F`); a heredoc in the command is refused, as the log's A20 shows. A secret
  is named by its folder (LESSONS.md).
- ANSWERED, all landed:
  - #243, the A12 gaps: notes/design/a12-gaps-2026-12-11.md, conditions 1-12.
    - Conditions 1-9 were sent as #260; the amendment on #264 (the reader grows from `handover_refusal`) as #265;
      conditions 10-12 on #271 (pin ownership in a shared `.pins`) as #272.
    - Copies went to the verifier as #266 and #273.
  - #246, the guard keys: notes/design/guard-keys-2026-12-11.md, conditions 1-7, sent as #261.
  - #262 to mishmeret-operator: Mishmeret's own repository had no ref hook. Done: landed 4b76ab9, installed
    16:21 (#288). A refusal saying "the operator installs it again" goes to the operator; hooks are never switched off.
- The guard keys and A12 are LANDED and pinned (b330abc). NOT READ: whether their builds took conditions 1-7 and
  1-12; the verifier's reviews of them.
- No background wait, run or server.
- Files: every /tmp/arch-* of this session was deleted at the finish (the log's A20); none is kept. The finish's
  summary file /tmp/arch-finish.txt is disposable.
- RUN BY pi (claude-opus-5-5, xhigh):
  - The role's name is `$MISHMERET_ROLE`. There is no ListAgents or SendMessage; send by `board.py send` alone.
  - Each turn is billed per token, so keep turns to what is asked.
  - A tracked file is changed through Edit, never `cat >>` (the log's A17, the slip).
- Commits: `~/work/sefer-digitization-pipeline/venv/bin/python .claude/land.py commit|land mishmeret-architect notes`,
  run from `~/work/mishmeret-architect`. Bring main in first with `git merge --ff-only main`.
- The reference is docs/REFERENCE.md. Read it by section, on demand.
- THE DESIGN ANSWERS IN FORCE:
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

- mishmeret-builder: the fresh-clone lockout plan revised against conditions 1-11, and the reviewer's word on
  condition 10. The verifier's review of the plan is unread.
- mishmeret-builder: the test audit plan (98cca77, at the verifier) against conditions 1-16, less 10 (#375).
- mishmeret-builder: the secrets piece (conditions 1-6; its turn not set).

## The reviewer's

- Board #57 (mishmeret-operator): this role runs outside its pane, so the watch never rings it. It blocks the ring
  for this role; the reviewer's answer decides where the next session starts.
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
- `tmux send-keys` and `wezterm cli send-text` into another role's pane: a named cost; whether the watch-faults plan
  named it is not read.
- Not verified, in the A12 answer: that `claude -p` without a grant cannot write. It is inferred from Claude Code's
  permission model; the build probes it.
- Not read: mishmeret-verifier's reviews of:
  - the A12 and guard-keys plans (V125-V130);
  - the idle-limit plan and build (V119, V120);
  - the uv plan, the check wrapper, the visitor plan and the watch faults;
  - the pi plan, beyond NOTE 1-2.

## Next

1. At start: the notebook's section 1, the inbox, `board.py list`. Check the start line first. pi's own title is
   only "pi", so read its parent's (`ps -o args= -p $(ps -o ppid= -p $PPID)`) or `$MISHMERET_ROLE`. With no
   `--role mishmeret-architect` or pi_guard.ts, tell the reviewer before any work.
2. #381 (Girsa/girsa-architect, 2026-12-14T10:13:45), open, no date asked: should a corner and the inbox's
   addressing be keyed by a session's name (role-N) instead of the role, with the role kept for lanes and the guard?
   This is another project's request. Its "yours by Board #358 A" is that project's claim (Mishmeret's Board has no
   #358 question). Take it when the reviewer gives the turn, or when no question of this project waits.
3. If the builder revises the fresh-clone or the test audit plan, check it against its conditions. The likely
   next questions are the timeout manager's plan and uv after pi.

The session is ready to clear and exit.
