# mishmeret-builder - current state

Rewritten in place when a piece lands and at the end of a session; the log is `notes/LOG.md`, by item.

## Built, on main (main 03df5cf)

- To 2026-12-07: the log's M01-M50 (pi pieces 1-2, the push hole, the time and corners, #79, #81, #86, #83). Open
  from them: pi piece 1's V47 NIT 1, NOTE 2, NOTE 3; Board #25's NOTE 1; V55 NOTE 3's wrappers; time-corners' NOTE 1
  and item 7's week-after measure (about 2026-12-14); #79 wezterm unmeasured live.
- #96 the time check reads every Board message file: LANDED f3169e8e..6c6ac803 (V89, V92 matched; M51).
- #66 ~/Downloads (`guard.handover`): LANDED a276aa18..ed3b0206 (V94, V95; M52); its key in each pin-move commit.
- The watch faults and one doorbell (#105, #117, #123-#126): LANDED 4919cc80..82434436 (V103, round V104; M53).
  Pinned at bbb99fa (f1d863e). Open: the two history-link clicks; girsa-ui-steward's shots.
- #160 the refusal's taught command (M54), #102 the gate on the project's `python` (M55), #170 pi's exit-2 stderr
  (M56): LANDED and pinned; the log holds their ranges.
- #199 Girsa's idle-exit rule (the waits' percentile, keep-alives removed, `with` once): LANDED b19a786a..167da297
  (V115, V116, V119; M57). Pin notice #235: the architect's "percentile": 95 in our pin's commit; Girsa's three.
- #245 the guard keys `guard.sensitive_paths`, `guard.scripts`: LANDED d506d0e8..03df5cf7 (V129, V134 and its round;
  Board #45 A for rules.py; M58). Pinned at 03df5cf (#295, #296); Girsa's notice #6101. Due: R50 at the listing.

## In flight

- `builder-no-tmux` (3b522c3): HELD by the reviewer; drop its M36 and lesson (on main) at its rebase.

## Next, in order (the operator's #105, #109, on the reviewer's word)

The reviewer (2026-12-12 22:15): nothing started until the budget resets (Sun 15:00); then 0 before A12.

0. The fresh-clone lockout (a cloud report): notes/PLAN-FRESH-CLONE-LOCKOUT.md, a DRAFT on
   `builder-fresh-clone-lockout` - the case and Q1-Q4; next its step 1 (reproduce), then the architect and verifier.
1. The A12 guard gaps: V130 READY TO BUILD (`builder-a12-gaps` at 26d3cb0, rebased on cdb6b51; #43 A, (c) at its
   cost; #142 with it). Not started; held. It writes the interpreter-text finder.
2. The timeout manager (notes/design/timeout-manager-2026-12-07.md, conditions 1-14). Its case: the watch stalled
   16 h on one `tmux send-keys` (12-10 21:14, #244); V122 (#249, #251 kept open): a start cut off mid-way logs "started"
   (agents.sh:309 on rc 0) - a killed call must give non-zero and its own line.
   - Later, turn not set: V131 LOW 1 (#284, held here) - ref_hook.py's HOOK shell refuses every transaction when the
     main clone's shim is missing, before the refs/ filter: a revert or checkout to before the shim locks every ref.
3. UV after pi (review 93b5829 NOT READY, MEDIUM 1-3; #21 A; its item 3 meets #102 at project_python()). Then the
   push skills (#31), the `#item-N` links (#14), #10 open -t, the dangerous-open rule.
- To-do, turn not set: #107 + #111 - setup_project.py's starter brief and state per role kind, and a kept guard hook
  narrower than `*` said, never "as it is"; #123 joined (the reviewer's "y"): setup_project.py offers the board
  part and copies the board stand-ins. girsa-architect's audit findings 2, 4, 5 (M31).

## Waiting on the reviewer's own word

- Each project's `projects` entry; the first project's config moving ~/work/mishmeret and the normalizer to
  `guard.foreign` (198 refused). The normalizer's skill steps (#22's (3)).

## The scratch

- The 12-11 session's (`/private/tmp/claude-501/s/923687512282/scratchpad/`): KEPT wf/a12/bound.py (A12's (c)
  count, re-run at its build) and wf/ri/cmds-*.jsonl (the 12-09 extracts).
- The 12-01 session's (`.../69619e2c-.../scratchpad/`): KEPT se/, gaps/, probe/, mut7/run.py, r45s5/, bg/.
- .pins was pruned to 9 (#109): an old pin is made in a copy, never in .pins.

## Open

- The guard: `git $c` refused as "an alias or an add-on". Every git write pays foreign_tree's git calls. A variable
  the command does not set is expanded from the guard's own environment. The in-place rule reads no find -exec or a
  subshell's cd. `export GIT_DIR=` and eval not read; the file tools' edits into another role's worktree not refused.
  The piped-check rule misses `echo $(pytest | tail)`; the check-status rule passes `bash -c "<check>"; git commit`.
  The time check reads no `git commit --file=` nor an attached `-F<f>` (V89 NOTE 3; none on the record). The
  hand-over rule reads no find -delete, unzip -o, tar -x, xargs, an interpreter's writes, ditto, dd.
  guard-measure's mutate.py copies no `.claude/`. The demo with no `claude` CLI unmeasured. `--tools` reads no
  user-scope agent file; a GIT_INDEX_FILE from a variable is taken as temporary; a branch checked out nowhere is no
  one's; a check's taught line keeps a retry loop's `while`/`until`/`{` (9 of 5,205).
- One live reader's search test misses `"$CLAUDE" agents`, an f-string, a variable.
- The ref hook: an operator's subagent has its rights; Linux, Windows and reftable unmeasured.
- Under launchd the night run's layout start exits 1 (#3810 NOTE 1).
- The page's list times are 12-hour with seconds; a list unreadable at the first read shows no states. The Board's
  `--waiting-for` takes this config's roles alone. link_skills.py: a crash leaves `.<skill>.<pid>.tmp`. At the next
  touch: mishmeret-landing's SKILL.md line 8 and its `--plan`; role_usage.py :3, :28, role_sessions.py :9.
- The guard-measure skill is the operator's lane (rules.py only on the reviewer's words). setup_project.py writes
  no finish parts. A project set up before the check wrapper has no `.claude/check.py` (V44's NOTE 2).
- land.py: a stop's signal during the release unmeasured. Not measured: pi, Windows, Linux; the night and morning
  runs past stubs. A `!` command bypasses the hook. A required config key cannot be added (M05); an optional one
  reaches a project only in its pin-move commit (#66).
