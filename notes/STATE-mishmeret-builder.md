# mishmeret-builder - current state

Rewritten in place when a piece lands and at the end of a session; the log is `notes/LOG.md`, by item.

## Built, on main (main 3297dfd)

- M01-M63, LANDED (ranges in the log; the test audit c952da3, pinned). Open from them: V47 NIT 1, NOTES 2-3; Board
  #25's NOTE 1; time-corners' NOTE 1 and item 7's week-after measure; #79 wezterm live; M53's history-link clicks;
  R50 (M58, the audit) not run.

## In flight

- The wrapper hole (Board #64 A): `builder-wrapper-hole`, notes/PLAN-WRAPPER-HOLE.md; the build 31f9b3d NOT YET
  (#517); its round (## The round) back to mishmeret-verifier once, then land with `--plan`.
- The demo's showcase (the reviewer's request; order: after #64, before #480): notes/PLAN-DEMO-SHOWCASE.md on
  `builder-demo-showcase` (17e0b7e); Board #69 A - a demo-only `board_server.py --demo` showing each role's
  reported state; the plan revised with it, then to mishmeret-verifier.
- #515 (the first project's second sessions not rung, not URGENT-reachable; shape #516): Board #70 A, next after
  the wrapper hole, before #480 (#522, #523); the shape at the architect. Against the showcase: ask the operator.
- A tmux server per project, #424, #426: notes/PLAN-TMUX-SERVERS.md on `builder-tmux-servers` (d4c6d87, the
  architect's conditions 1-14); rebase before its build; after job slots.
- `builder-no-tmux` (3b522c3): HELD; drop its M36, lesson at its rebase.

## Next, in order (the operator's #105, #109, on the reviewer's word)

0. #480: land.py's main-tree commit refuses while another role holds main (board.held()); Board #66 A: after the
   wrapper hole (and the showcase). Then #510: setup_project.py's agent file start line lacks LINK (#511). Then
   job slots (#520; Board #68 A; notes/design/job-slots-2026-12-14.md, conditions 1-7), before the tmux servers.
   Small, turn not set: #521 - land.py:573's "uncommitted changes" refusal names no file: print its lines.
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

- `.../453337444349/scratchpad/`: KEPT a12/, aud/r45/ (the 12-14 extracts), mut/run.py, run_docs.py.
  `.../248617224598/scratchpad/`: r45/decide.py (the whole guard on a record), mrun/run.py (mutation rows).
- The lane check (#478): a pytest hook's name added in a .py wants the reviewer's words; a test spells it in pieces.

## Open

- The guard: `git $c` refused as "an alias or an add-on". Every git write pays foreign_tree's git calls. A variable
  the command does not set is expanded from the guard's own environment. The in-place rule reads no find -exec or a
  subshell's cd. `export GIT_DIR=` and eval not read; the file tools' edits into another role's worktree not refused.
  The piped-check rule misses `echo $(pytest | tail)`; the check-status rule passes `bash -c "<check>"; git commit`.
  The time check reads no `git commit --file=` nor an attached `-F<f>` (V89 NOTE 3; none on the record). The
  hand-over rule reads no unzip -o, tar -x, ditto. ASSIGN cuts a `$(...)` value at its first space (M61). A listed
  sensitive file rewritten by rename between two stats matches neither (V150 NOTE 2; fails open, rare).
  guard-measure's mutate.py copies no `.claude/` nor docs/ (M59; V172 NOTE 2). The demo with no `claude` CLI unmeasured. `--tools` reads no
  user-scope agent file; a GIT_INDEX_FILE from a variable is taken as temporary; a branch checked out nowhere is no
  one's; a check's taught line keeps a retry loop's `while`/`until`/`{` (9 of 5,205). [worktree-copy] reads no
  `bash -c` (V148 NOTE 1).
- The ref hook: an operator's subagent has its rights; Linux, Windows and reftable unmeasured.
- A live reader's search test misses `"$CLAUDE" agents`, an f-string, a variable.
- Under launchd the night run's layout start exits 1 (#3810 NOTE 1).
- The page's list times are 12-hour with seconds. `--waiting-for` takes this config's roles alone. link_skills.py:
  a crash leaves a `.tmp`. At the next touch: mishmeret-landing's line 8; role_usage.py :3, :28, role_sessions.py :9.
- The guard-measure skill is the operator's lane (rules.py only on the reviewer's words: #45 A, #54 A).
  setup_project.py writes no finish parts. A project set up before the check wrapper has no `.claude/check.py`
  (V44's NOTE 2).
- land.py: a stop's signal during the release unmeasured. Not measured: pi, Windows, Linux; the night and morning
  runs past stubs. A `!` command bypasses the hook. A required config key cannot be added (M05); an optional one
  reaches a project only in its pin-move commit (#66).
