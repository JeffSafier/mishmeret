# mishmeret-architect - current state

Rewritten in place when an answer is sent and at the end of a session; the log is `notes/LOG-mishmeret-architect.md`.

## Now

- A session began 2026-12-11 13:41 under pi, woken by #243 and #246. The plan's 7-day budget was at 94%, resetting
  Sun 15:00 (the hooks' line); told to the reviewer. The role is on call: idle up to 2 h, then finished.
- ANSWERED #243 (mishmeret-builder, the A12 gaps): notes/design/a12-gaps-2026-12-11.md, landed 1cec0bc, sent as #260.
  - Q1: a named cost for both runners; `pi -p` without its `-e` is unguarded anywhere.
  - Q2: the operator alone, as the plan has it, but the pin is guarded by path against every shell write. As the
    builder, `cp` and `>` over the pin's role_guard.py pass today.
  - Q3: the plan's reading. `cat > f <<'EOF'` (40 and 1,409 rows) is named beside (c) (11 and 154).
  - Conditions 1-9: one reader of write targets; the interpreter-text finder shared with the guard keys.
  - #264: the revised plan (cb0051d, at the verifier as #263) took 1-9. Its reader grows from `handover_refusal`'s
    loop; I agreed, as an amendment under condition 8 (981e7bb). Sent as #265, with a copy to the verifier as #266.
  - #271 (V125 MEDIUM 2, who removes a pin in a shared `.pins`): conditions 10-12 (00cbe29), sent as #272, with a
    copy as #273.
    - 10: the checkout's operator alone; every role of a config that holds the checkout foreign, or not at all, is
      refused.
    - 11: the pin the guard runs from is refused to all.
    - 12: no exemption read from configs; it would be partial, since the normalizer's eafb678 is in none.
- ANSWERED #246 (mishmeret-builder, the guard keys): notes/design/guard-keys-2026-12-11.md, landed 1cec0bc, sent as #261.
  All five are agreed, with conditions 1-7:
  - identity matching (`~/.CLAUDE.JSON` is the same file);
  - prose counted;
  - `find` without `-exec` passes;
  - expiring.py already reads the expiry.
- SENT #262 to mishmeret-operator: Mishmeret's own repository has no ref hook or pre-commit hook installed.
- The inbox has 0 open after #242, #243, #246 and #254 were marked done. #254 (the operator's): the reviewer closed
  #152 and #170 with "add para to reference", the pi package answer's Q2 smallest form; it went to the builder as
  #253. There will be no package, and no published bridge in pi_guard.ts's place.
- Files: /tmp/arch-a12/ holds this session's extracts (private), scripts and message texts. Delete it at the finish.
- RUN BY pi (claude-opus-5-5, xhigh):
  - The role's name is `$MISHMERET_ROLE`. There is no ListAgents or SendMessage; send by `board.py send` alone.
  - Each turn is billed per token, so keep turns to what is asked.
- Commits: `~/work/sefer-digitization-pipeline/venv/bin/python .claude/land.py commit|land mishmeret-architect notes`,
  run from `~/work/mishmeret-architect`. Bring main in first with `git merge --ff-only main`.
- The reference is docs/REFERENCE.md. Read it by section, on demand.
- THE DESIGN ANSWERS IN FORCE:
  - a12-gaps-2026-12-11.md (1-9), guard-keys-2026-12-11.md (1-7)
  - idle-limit-2026-12-09.md (1-12) with idle-limit-m4-2026-12-10.md (13), built
  - pi-package-2026-12-09.md (1-4), watch-faults-2026-12-08.md (1-11), visitor-2026-12-07.md (1-10)
  - timeout-manager-2026-12-07.md (1-14), pi-piece2-2026-12-07.md (1-8), pi-first-class-2026-12-06.md (1-19)
  - uv-support-2026-12-06.md (1-7), one-live-reader-2026-12-06.md (1-7)
  - also the check wrapper, the review skill, the shipped skills' reach, guard-open and Board #10.

## Waiting on others

- mishmeret-builder: whether the guard keys' plan takes its conditions (#261); the A12 plan took 1-9 (#264); 10-12 are new (#272). If Q3's
  condition 5 or Q1's named cost changes what the reviewer's #142 or #105 asked, that goes to the reviewer.
- mishmeret-operator: #262 (the ref hook). The watch has been stuck since 12-10 21:14 (#244), the reviewer's.
- mishmeret-builder: whether the visitor plan took conditions 1-10 (#85). Not yet read.

## Open, not the reviewer's

- Candidates with a case, not proposed:
  - shell writes by non-operators into the main clone: at least 283 rows on the first project; a door beside
    [main-tree-edit]; a plan of its own once condition 8's reader exists;
  - two roles waiting on each other, read from the corners (21 of an hour or more on Girsa's record, 0 on
    Mishmeret's; offered in #229);
  - the guard passes `~/work/CLAUDE.md` (the log's A07; the guard keys' plan leaves it out).
- `tmux send-keys` and `wezterm cli send-text` into another role's pane: a named cost; whether the watch-faults plan
  named it is not read.
- Not read: mishmeret-verifier's reviews of:
  - the idle-limit plan and build (V119, V120);
  - the uv plan, the check wrapper, the visitor plan and the watch faults;
  - the pi plan, beyond NOTE 1-2;
  - the A12 and guard-keys plans.

## Next

1. At start: the notebook's section 1, the inbox, `board.py list`.
2. A follow-up on #260 or #261 is answered against conditions 1-9 and 1-7. The likely next questions are the
   timeout manager's plan and uv after pi.

The session is ready to clear and exit.
