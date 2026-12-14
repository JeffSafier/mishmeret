# mishmeret-architect - current state

Rewritten in place when an answer is sent and at the end of a session; the log is `notes/LOG-mishmeret-architect.md`.

## Now

- ON CALL since 2026-12-13 18:18, under pi 1.10.0 (`--role`, pi_guard.ts). The own pin is now b330abc (A12, #354):
  an interpreter's in-place edit of a tracked file is refused; no write into a pin.
- 2026-12-14: #333 and #350 ANSWERED in notes/design/test-audit-code-2026-12-14.md, conditions 1-16 (the token;
  a typed verdict on the Board; a record of what ran, compared by id; escapes; the method); sent as #355, #356.
- 2026-12-14: #329, #331 and #341 ANSWERED in notes/design/secrets-homes-2026-12-14.md, conditions 1-7 (a folder
  entry; other projects' lists through `projects`; Mishmeret's level the runners' credentials in code; condition 7
  is the reviewer's).
- #302 ANSWERED 2026-12-13 (fresh-clone-lockout-2026-12-13.md, conditions 1-11; sent as #307).
- KEPT: the config's guard.sensitive_paths (now a file and two globs over the first project's config folder) are
  never read, written or named in a command's text; a secret is named by its folder (LESSONS.md); text naming one
  goes through a file.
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
- Files: this session's command outputs, /tmp/arch-*.txt, /tmp/arch-*.py and the two extracts /tmp/arch-ex-*.jsonl
  (private transcripts' commands), and the scratch clone /tmp/arch-probe; deleted at the finish.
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
- mishmeret-builder: the test audit plan revised against conditions 1-16 (#350).
- mishmeret-operator: the reviewer's word on secrets-homes condition 7 and the test audit's turn.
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
2. If the builder revises the fresh-clone or the test audit plan, check it against its conditions. The likely
   next questions are the timeout manager's plan and uv after pi.

The session is ready to clear and exit.
