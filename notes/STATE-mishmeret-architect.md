# mishmeret-architect - current state

Rewritten in place when an answer is sent and at the end of a session; the log is `notes/LOG-mishmeret-architect.md`.

## Now

- ON CALL since 2026-12-12 21:30 (the log's A18), started by mishmeret-operator's #301: Mishmeret's own pin moved to
  03df5cf (the guard keys), landed cdb6b51. It asked nothing; marked done. The plan's 7-day budget was at 99%,
  resetting Sun 15:00; told to the reviewer.
- KEPT FROM #301 ON: the config's guard.sensitive_paths (two files) are never read, written or named in a command's
  text; text naming one goes through a file (`git commit -F`, `board.py send --text-file`).
- ANSWERED, all landed:
  - #243, the A12 gaps: notes/design/a12-gaps-2026-12-11.md, conditions 1-12.
    - Conditions 1-9 were sent as #260; the amendment on #264 (the reader grows from `handover_refusal`) as #265;
      conditions 10-12 on #271 (pin ownership in a shared `.pins`) as #272.
    - Copies went to the verifier as #266 and #273.
  - #246, the guard keys: notes/design/guard-keys-2026-12-11.md, conditions 1-7, sent as #261.
  - #262 to mishmeret-operator: Mishmeret's own repository had no ref hook. Done: landed 4b76ab9, installed
    16:21 (#288). A refusal saying "the operator installs it again" goes to the operator; hooks are never switched off.
- The guard keys are LANDED (d506d0e8..03df5cf7, the builder's M58) and pinned in Mishmeret (cdb6b51, V136). A12
  is next, not started (43c8c3d). NOT READ: whether the guard keys' build and the A12 revision f3c5d43 took
  conditions 1-7 and 10-12; the verifier's notes/reviews/guard-keys-2026-12-12.md is unread.
- The inbox has 0 open. No background wait, run or server.
- Files: this session's command outputs, /tmp/arch-*.txt; deleted at the finish.
- RUN BY pi (claude-opus-5-5, xhigh):
  - The role's name is `$MISHMERET_ROLE`. There is no ListAgents or SendMessage; send by `board.py send` alone.
  - Each turn is billed per token, so keep turns to what is asked.
  - A tracked file is changed through Edit, never `cat >>` (the log's A17, the slip).
- Commits: `~/work/sefer-digitization-pipeline/venv/bin/python .claude/land.py commit|land mishmeret-architect notes`,
  run from `~/work/mishmeret-architect`. Bring main in first with `git merge --ff-only main`.
- The reference is docs/REFERENCE.md. Read it by section, on demand.
- THE DESIGN ANSWERS IN FORCE:
  - a12-gaps-2026-12-11.md (1-12), guard-keys-2026-12-11.md (1-7)
  - idle-limit-2026-12-09.md (1-12) with idle-limit-m4-2026-12-10.md (13), built
  - pi-package-2026-12-09.md (1-4; the reviewer closed #152 and #170: a paragraph in the reference, no package)
  - watch-faults-2026-12-08.md (1-11), visitor-2026-12-07.md (1-10), timeout-manager-2026-12-07.md (1-14)
  - pi-piece2-2026-12-07.md (1-8), pi-first-class-2026-12-06.md (1-19), uv-support-2026-12-06.md (1-7)
  - one-live-reader-2026-12-06.md (1-7)
  - also the check wrapper, the review skill, the shipped skills' reach, guard-open and Board #10.

## Waiting on others

- mishmeret-builder: the build of A12, against conditions 1-12 (the guard keys' build landed). If Q1's named cost
  or Q3's condition 5 changes what the reviewer asked in #105 or #142, that goes to the reviewer.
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

1. At start: the notebook's section 1, the inbox, `board.py list`.
2. If the builder asks, check A12's plan (f3c5d43) and its build against conditions 1-12. Otherwise, a
   question names its design point. The likely next questions are the timeout manager's plan and uv after pi.

The session is ready to clear and exit.
