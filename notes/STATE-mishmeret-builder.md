# mishmeret-builder - current state

Rewritten when a piece lands and at a session's end; the log: `notes/LOG.md`.

## Built, on main (main 3297dfd)

- M01-M63, LANDED (ranges in the log; the test audit c952da3, pinned). Open from them: V47 NIT 1, NOTES 2-3; Board
  #25's NOTE 1; time-corners' NOTE 1 and item 7's week-after measure; #79 wezterm live; M53's history-link clicks;
  R50 (M58, the audit) not run.

## In flight

- The wrapper hole: READY TO LAND (#644), landing. Its notes 1-3 in the plan's end. Queued: #530 LOW 1, NOTE 1.
- The Norm fix (#580, #510): `builder-norm-fix` 14fee39, its round at the verifier (#643).
- The mutation drill: `builder-mutation-drill` (plan 38ea4ab, conditions 1-8 #611/#619/#630); built, uncommitted
  (notes/mutation-drill/, tests/test_mutation_drill.py); timing trials in scratch drill/. Board #80, #81 open.
- The showcase: notes/PLAN-DEMO-SHOWCASE.md on `builder-demo-showcase` (7577bf3), READY ONCE REVISED (#532; Board
  #72 A: a stub `claude` first on the demo's PATH, no `--demo`; NOTE 1, another architect question).
- Tmux servers (#424, #426): notes/PLAN-TMUX-SERVERS.md on `builder-tmux-servers` (d4c6d87); after job slots.
  `builder-no-tmux` (3b522c3): HELD.

## Next, in order (#581, #592)

0. The Norm fix landed, then the drill's run. Then notes/design/audit-2026-12-15.md Should fix 1, 3, 4 (#592), and
   beside them: check.py's EPERM (#633, #637: killpg's PermissionError taken as ProcessLookupError; :56's except
   narrowed; a stub test; the suite's check-*.log left in the temp folder); land.py's frozen gate copy failing on a
   file gone mid-copy (#642: _frozen_gate :802, `cp -c -R`; a test). 1 = #548, the double delivery
   (role_guard.py:2974's scaffold pass, _send_out's print); 3 the Board's incremental read; 4 the corner's newest
   message. Then second sessions (#515, #71 A; cases #567 same-role `--for`, #592 a `-<n>` session neither blocks
   nor is resumed as its role), the showcase, #480 (#66 A), job slots (#520, #68 A).
   Small, turn not set: #521 land.py:573's refusal lines; #547 the frozen gate's copy keeps its dates.
- A plan only, turn the reviewer's (#445): notes/PLAN-ACTION-JOURNAL.md, history first.
1. The timeout manager (notes/design/timeout-manager-2026-12-07.md, conditions 1-14; #244). V122 (#249, #251 kept
   open): a killed call must give non-zero and its own line.
   - Later, turn not set: V131 LOW 1 (#284) - ref_hook.py's HOOK refuses every transaction with the main clone's
     shim missing: a checkout to before the shim locks every ref.
2. UV after pi (review 93b5829 NOT READY, MEDIUM 1-3; #21 A; its item 3 meets #102 at project_python()). Then the
   push skills (#31), the `#item-N` links (#14), #10 open -t, the dangerous-open rule.
- Session addresses (#422, Board #61 A; notes/design/session-addresses-2026-12-14.md, conditions 1-8): a plan
  after the test audit and the secrets piece, before the first project's pin move to the watch's doorbell.
- To-do, turn not set: #107 + #111 + #123 - setup_project.py: a starter brief and state per role kind; a narrow
  guard hook said; the board part and stand-ins. girsa-architect's audit findings 2, 4, 5 (M31). The secrets piece
  (notes/design/secrets-homes-2026-12-14.md whole; Board #56 A; #383), after A. #432: push-and-pin step 3 - a
  value the pin retires changes in the bump's commit; load the config through the new pin first.

## Waiting on the reviewer's own word

- Each project's `projects` entry; the first project's config moving ~/work/mishmeret and the normalizer to
  `guard.foreign` (198 refused). The normalizer's skill steps (#22's (3)).

## The scratch

- `.../248617224598/scratchpad/`: mrun/run.py (mutation rows; the venv's Python), wh/ (probes, rule 45).
- The lane check (#478): a pytest hook's name added in a .py wants the reviewer's words; a test spells it in pieces.

## Open

- The guard: `git $c` refused as "an alias or an add-on". Every git write pays foreign_tree's git calls. A variable
  the command does not set is expanded from the guard's own environment. The in-place rule reads no find -exec or a
  subshell's cd. `export GIT_DIR=` and eval not read; the file tools' edits into another role's worktree not refused.
  The piped-check rule misses `echo $(pytest | tail)`; the check-status rule passes `bash -c "<check>"; git commit`.
  The time check reads no `git commit --file=` nor an attached `-F<f>` (V89 NOTE 3; none on the record). The
  hand-over rule reads no unzip -o, tar -x, ditto. ASSIGN cuts a `$(...)` value at its first space (M61). A listed
  sensitive file rewritten by rename between two stats matches neither (V150 NOTE 2; fails open, rare).
  mutate.py copies no `.claude/` nor docs/ (M59). The demo with no `claude` CLI unmeasured. `--tools` reads no
  user-scope agent file; a GIT_INDEX_FILE from a variable is taken as temporary; a branch checked out nowhere is no
  one's; a check's taught line keeps a retry loop's `while`/`until`/`{` (9 of 5,205). [worktree-copy] reads no
  `bash -c` (V148 NOTE 1).
- The ref hook: an operator's subagent has its rights; Linux, Windows and reftable unmeasured.
- A live reader's search test misses `"$CLAUDE" agents`, an f-string, a variable.
- Under launchd the night run's layout start exits 1 (#3810 NOTE 1).
- The page's list times are 12-hour with seconds. `--waiting-for` takes this config's roles alone. link_skills.py:
  a crash leaves a `.tmp`. At the next touch: mishmeret-landing's line 8; role_usage.py :3, :28, role_sessions.py :9.
- guard-measure is the operator's lane (rules.py on the reviewer's words). setup_project.py writes no finish parts. A project set up before the check wrapper has no `.claude/check.py`
  (V44's NOTE 2).
- land.py: a stop's signal during the release unmeasured. Not measured: pi, Windows, Linux; the night and morning
  runs past stubs. A `!` command bypasses the hook. A required config key cannot be added (M05); an optional one
  reaches a project only in its pin-move commit (#66).
