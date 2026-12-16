# The brief handed back at a compaction, its plan (#1068; the reviewer's order, #1059; the architect's 3'): NOT READY

notes/PLAN-BRIEF-HOOK.md at 90e14e31f3c2 on builder-brief-hook (one commit on main 09bd4ce, the plan alone, `git diff
--numstat`), read at its commit (`git show 90e14e3:notes/PLAN-BRIEF-HOOK.md`, R46). This role's read below was written
before any answer of the architect's to the plan's question; the architect's three conditions (#1067) were read
before it, as the plan's input. Every run is in `<scratch>/bh/`.

## The case, re-run (R1)

- The order: the reviewer, in the operator's pane (#1059, relayed in #1061): "add the brief back by hook - do that
  piece." The reviewer's own word: the case is theirs to call, and it stands.
- The record. The plan cites the architect's count (85 compactions since 12-01; the brief read again after 55, never
  after 30). Its script, reread.py, is not committed. recount.py, this role's own (compact_boundary records, and pi's
  `compaction` entries, since 2026-12-01 in Mishmeret's three Claude Code transcript folders and its pi sessions; after
  each, the first tool call that Reads a `BRIEF-*.md`, or a Bash cat/sed/head/tail naming one): 25 files, 88
  compactions; read again after 66 (20 at the first tool call), never after 22 (11 before the next compaction, 11 to
  the end). The counts differ by method (NOTE 1); the case holds on both - after a quarter to a third of compactions
  the brief is never read again.
- The sizes (condition 2's): the first project's six briefs (its config's `roles/girsa-*.md`): 20,471, 28,934, 9,294,
  27,955, 15,696, 5,609 bytes - four over 15,000, the largest 28,934, as #1067 says; Mishmeret's four 5,445, 5,162,
  6,730, 6,558 (23,895 together, as the plan says).

## The measure, read as run (R6) - HIGH 1

The plan: "Run through a real `/compact` ..., the model quoted both markers of the block whose source was `compact`
... A brief that size arrives whole", and item 3: "No size cap: 29.9 KB measured whole."

The prototype's own transcripts say otherwise (the two Claude Code transcripts of 2026-12-16 19:28-19:29 in the
builder's scratch folder brief-proto-w, read by hookctx.py and a reader of each record). Each SessionStart context
the probe's hook gave - startup, resume, compact, resume - is recorded as Claude Code passed it on:

    <persisted-output>
    Output too large (29.2KB). Full output saved to: ~/.claude/projects/<the folder>/<session>/tool-results/hook-...-SessionStart-...-additionalContext.txt
    Preview (first 2KB):
    BRIEF-START-4421 (source compact)
    Line 0: ...
    ...
    </persisted-output>

No end marker is in any of them. Asked for the first and last lines, the model called Read on the saved file twice
(19:29:25, 19:29:26), and Bash and Read in the other transcript (19:28:30, 19:28:34), and only then quoted the end
marker. The quote shows the model can find the file when asked; it does not show the brief in what it reads. A
compaction would hand a role a 2 KB preview and a path - the read the piece exists to make unneeded.

Where the cut begins (sizes.sh: three `claude -p --model haiku` runs at startup, each in a scratch folder of its own
with one SessionStart hook printing gen.py's context of a set size; Claude Code 2.1.349): 7,000 characters recorded
whole, end marker in; 10,500 and 15,800 recorded as "Output too large (10.3KB)" and "(15.5KB)", preview only. A
context of another hook beside it (10,724 characters together) did not count against the cut: it is per hook
output. So today:

- Mishmeret's four briefs (5.2-6.7 KB) and the first project's girsa-verifier (5.6 KB) would arrive whole.
- girsa-demo-operator (9.3 KB) lies between the two sizes measured.
- girsa-architect, girsa-builder, girsa-operator and girsa-ui-steward (15.7-28.9 KB) would arrive as a 2 KB
  preview and a path - under the hook's own line "Your brief, <path>, handed back whole after the compaction:".

That is the architect's condition 2 exactly (#1067: "Where a runner cuts it, the hook hands back the path with a line
saying to read it whole - never a silent cut that reads as the whole brief"), and the plan has no branch for it. The
briefs' proposed first line ("the SessionStart hook hands this brief back whole") would be false for those four.

If never fixed: in the first project, four of six roles are told after each compaction that their brief is handed
back whole, and get 2 KB of it.

The revision needs: the cut's size measured (its exact value, characters or bytes, the hook's own line counted) by a
committed script, its output in the plan (R6); the design's answer above it - the architect's to give (condition 2's
path and line, or another), not chosen here; and a test, per condition 2, of what the model reads under Claude Code -
at least the transcript's recorded `hook_additional_context` for the largest brief on record, since board_hook's own
output is not what reaches the model.

## The rest of the design

- Condition 1 (the brief by the config): item 2 takes the config's `start_reads.briefs` glob from the root, as
  start_reading_report.py does (`glob.glob(os.path.join(repo, BRIEFS))`), and matches the role by file name. A second
  session runs `--agent ROLE --name ROLE-N` (role_sessions.py's `address`), so its `agent_type` is the role and the
  match finds the role's brief. Met.
- Condition 3 (at a compaction only): item 3. Met.
- pi (item 4): pi 1.10.0's docs/compaction.md:37 (a run "compacts during `prepareNextTurn`" between tool results and
  the next response) and docs/extensions.md:1645 (`"steer"` "Delivered after the current assistant turn finishes
  executing its tool calls, before the next LLM call") read as the plan reads them. The question is the architect's.
- The texts (R64): `git grep` on main for "after a compaction", "at a compaction", "each compaction", "every
  compaction" in the README, docs, the shipped skills, mishmeret's scripts, the agent files, LESSONS.md and CLAUDE.md
  finds only the architect's agent file (.claude/agents/mishmeret-architect.md:11), which #1059 keeps. The briefs'
  first lines are their owners', with the pin move.

## Findings

HIGH 1. The measure, above.

LOW 1. Condition 2 under pi: tests/test_pi_role.py's compaction test hands back "the brief's text" at no stated size.
It should hand back the largest brief on record (28,934 bytes) and find its last line in the next request. If never
fixed: a cut in pi's own path (unmeasured) passes the test.

NOTE 1. The case's counts: the plan's are the architect's (85/55/30, reread.py, not committed); this role's recount.py
gives 88/66/22. The plan should name the count it carries and its command; either way the case holds.

## The answers that came while this read was written (R59)

The operator's #1072 (21:32:04) and the architect's #1074 (21:33:34) reached the Board while the read above was
being written, and were read after it: every finding above is this role's own.

- The architect (#1074; its design, "THE BUILDER'S QUESTION", 5a06726): the steer at `session_compact` is right;
  conditions 4 (`triggerTurn` left unset; tests of a compaction inside a run and of an idle /compact) and 5 (the time
  line's own form, customType "mishmeret-hook", display false). Agreed; neither touches HIGH 1. But its last
  sentence - "Your prototype answers my condition 2 for Claude Code (29,856 characters, both markers quoted after a
  real /compact)" - rests on the plan's reading of the prototype, which HIGH 1 shows is not what its record holds:
  condition 2 is not answered for Claude Code, and the four large briefs of the first project meet the cut.
- The operator (#1072): the briefs' first line names both runners and keeps the read as the fallback ("if it did not
  arrive whole, read this file again before anything else"); it lands with each project's pin move, so the plan's
  Files hold no brief. Agreed. The fallback carries condition 2's line in the brief itself; above the cut the role
  meets Claude Code's "Output too large ... Preview (first 2KB)" and the read is its own again - the design's answer
  above the cut is still owed (HIGH 1).

## The verdict

NOT READY: HIGH 1 (with LOW 1, NOTE 1); the architect's conditions 4-5 and the operator's line to take whole. The case is the reviewer's and occurs; the design rests on a measure its own
record contradicts, and its answer above Claude Code's cut is the architect's to give. The revised plan is read once.

## The revision at e99f73a43f5b (#1086): READY

One commit on 90e14e3: the plan and notes/brief-hook/measure_cut.py (`git diff --numstat 90e14e3 builder-brief-hook`),
read at its commit (R46). Each finding, where it is met:

- HIGH 1: the case's new section carries the cut as measured by a committed script that reads the transcript's
  hook_additional_context, not the model's answer and not hook_success (the hook's raw stdout). The script, re-run
  here from its commit (`measure_cut.py <scratch>/bh/cut 10000 10001`): "10000 characters: whole (rc 0)", "10001
  characters: cut (rc 0)" - its boundary holds; this role's 7,000 / 10,500 / 15,800 agree. The design takes the
  architect's conditions 6-9 (#1080) whole: one cap, `BRIEF_CAP = 9_500` beside `brief_of` (items 2-3), the heading
  counted (item 4); a part over it, the owner's marked part or the first whole lines, under a heading that says
  "lines 1-N of M" and asks for the rest, never "whole" (item 5); the report names a brief over the cap (item 7); and
  a Claude Code check at the build that reads the built hook's record through a real /compact, for a brief under the
  cap and one over it (Files). Met.
- LOW 1: pi's test hands back the 28,934-character brief and finds its last line in the next request (Files). Met.
- NOTE 1: the case carries this role's count with its method, the architect's beside it. Met.
- The architect's conditions 4-5 (item 6: `triggerTurn` unset, the "mishmeret-hook" form, an idle compaction's test)
  and the operator's line (item 8, no brief in Files). Met.
- Condition 1 again: `brief_of` reads start_reading_report.py's own glob; every role starts in the main clone
  (config.main_clone's docstring), so the brief handed back is main's, as START READS reads it.

Two notes, neither holding the verdict:

- NOTE 2. Item 6 hands pi the whole brief, no cap, on the builder's reading of condition 8 ("no cap where the runner
  cuts nothing"); the builder names it as the architect's to confirm. The pi test (the largest brief's last line in
  the next request) holds either form. The architect (#1090, after this verdict was sent): agreed, with condition 10 -
  one cap per runner beside BRIEF_CAP, keyed by the hook input's runner (Claude Code 9,500, pi none), and pi's test
  handing back about 58,000 characters, twice the largest brief. Read at the build.
- NOTE 3. measure_cut.py went in a code commit with `--tests none`, and its message does not say why; the builder
  said so in #1086. Read; nothing for the build.

## The build at 971d0725835 (#1105): NOT YET

One commit on e99f73a (`git log e99f73a..builder-brief-hook`), on main 09bd4ce; checked on `<scratch>/bb/copy`, a
`clone -s` checked out at 971d072583569f6167de747a7768b390fab1cd68 (`git rev-parse HEAD`).

THE GATE. `land.py gate --tree <scratch>/bb/copy`: rc 0, "400 passed, 5 warnings in 487.74s" (main's 397 before the
names check, and this branch's three).

THE CASE, RUN (R2): the builder's Claude Code check, re-run from the copy (`python3 notes/brief-hook/check_hook.py
<scratch>/bb/ch`: two haiku sessions, the built board_hook.py as the SessionStart hook, a real /compact, the
transcript's hook_additional_context read):
- mishmeret-builder: "4,047 recorded, 'Output too large' not in it, lines 1-60 of 60 in it; heading: Your brief,
  notes/BRIEF-mishmeret-builder.md, handed back whole after the compaction:"
- mishmeret-operator: "9,461 recorded, 'Output too large' not in it, lines 1-141 of 460 in it; heading: Your brief's
  first part, notes/BRIEF-mishmeret-operator.md, lines 1-141 of 460, handed back after the compaction; read the rest
  of it now, from line 142:"
The same as the plan's "## The build". What Claude Code recorded is the hook's text to the character: the placeholder
lines are 66 characters (`wc -c`: 3,960 and 30,360 bytes, ASCII), so 3,960 + the 87-character heading = 4,047, and
141 x 66 + its heading = 9,461 - within the cap, under Claude Code's 10,000. The first project runs board_hook.py at
every SessionStart, no matcher (its .claude/settings.json), so the piece reaches it at its pin move.

THE MUTATIONS (R35). drill.py from the copy, `--only notes/brief-hook/mutations.json --workers 2`: "rows 16: RED 16,
GREEN 0, apart 0, EXIT 0, faults 0, timeouts 0". Each first `E` line (said.txt, in scratch) read against its rule:
b1-b3 the quiet case named (startup; a subagent; "Explore"); b4 None for the whole brief; b5 the fault's line
missing; b6-b7 the glob's forms; b8 "handed back whole" over the cap; b9 the first lines where the mark fits; b10
"9588 <= 9500"; b11 a part under pi; b12 the report's line missing; b13, b14, b16 the brief not in the next request
(StopIteration). b15 (`triggerTurn: true`) is red in the compaction inside the run - pi refuses it while working
("Agent is already processing. Specify streamingBehavior ...") - not at the idle half; the row holds the rule
either way (NOTE 1).

THE PLAN'S PARTS (R64): start_reading_report.py (`brief_of`, `BRIEF_CAPS` per runner - condition 10 - `KEPT`,
`_fit`, `handed_back`, the report's line); board_hook.py (`compacted`, its docstring line); pi_guard.ts
(`session_compact`, its header); tests in test_board.py, test_reports.py, test_pi_role.py with tests/pi/; check_hook.py;
the mutations and the manifest entry; README.md and docs/REFERENCE.md - each in the build. OWED, by record: the
briefs' first line, the operator's with the pin move that brings the hook (#1072), and girsa-operator's in the first
project at its pin move.

MAIN SINCE. Main now carries the names check (bd5010e3). `git merge-tree --write-tree main 971d072`: one conflict,
.claude/skills/mutation-drill/manifest.json - both pieces appended an entry; README.md and docs/REFERENCE.md merge
clean. The landing keeps both entries (tests/test_mutation_drill.py holds the manifest to the tracked files); read at
the landing check.

LOW 1. The architect's condition 5 is built and held by no test. pi_guard.ts:225 steers the brief as
`{customType: "mishmeret-hook", ..., display: false}`; no test names "mishmeret-hook" (`git grep` over tests/ and
mishmeret/: only pi_guard.ts:240, the time line's), and no row changes it. Probed on a copy of its own
(`<scratch>/bb/probe`, pi_guard.ts:225 changed by the Edit tool to `customType: "mishmeret-brief"` and `display:
true`): the pi test -k steers_the_brief, "1 passed"; the whole tests/test_pi_role.py, "7 passed". If never fixed: a
later change of the steered message's form passes the suite, and the readers of pi's session files meet a record
kind they were not tested on - the case condition 5 names (the missed ring came from such a record). Fix: the pi test
reads the compaction's entry in pi's session file (a custom_message, "mishmeret-hook", display false), and a row.

NIT 1. The placeholder lines are 66 characters, not 64: check_hook.py's comment ("lines of 64 characters: 3,840 and
29,440") and its printed sizes, the plan's "## The build" ("a 3,840-character brief", "a 29,440-character brief"),
and test_board.py's `_brief` docstring and comments ("2,560", "57,600: twice 28,934" - 900 lines are 59,400) say 64.

NOTE 1. Row b15 goes red before the test's idle half runs (above), so that half's "no third call" is not shown to
see `triggerTurn: true` by itself. Nothing to change unless a later pi takes the option while working.

R54. Net lines (`git diff --numstat e99f73a 971d072`): start_reading_report.py +61, board_hook.py +22, pi_guard.ts
+10, check_hook.py +85, tests +139 (and tests/pi +14), README and REFERENCE +15. Helpers R5 tried: the report's own
glob (used by `brief_of`), board.ROLES (used), pi_guard's `run` and the time line's message form (used); no second
path found.

THE VERDICT: NOT YET - LOW 1, NIT 1 (NOTE 1). The case is run and holds under Claude Code (whole under the cap, a said part
over it, no "Output too large"), and under pi by its test; the round comes back once.

## The round at 8891c3022673 (#1128): READY TO LAND

builder-brief-hook at 8891c30 (`git rev-parse`): three state commits (54a1033, e6d84ca, 09a7c6b) and the round on
971d072. `git diff --numstat 971d072 8891c30`: notes/PLAN-BRIEF-HOOK.md +13 -5, the builder's state +19 -13,
check_hook.py +3 -3, mutations.json +3 -1, tests/test_board.py +4 -4, tests/test_pi_role.py +16 -5; no product file.

- LOW 1: FIXED. `pi_run` takes `sessions` (`--session-dir`, else `--no-session` as before); the compaction test reads
  pi's session file for the brief's one entry, `[("custom_message", "mishmeret-hook", False, True)]`. LOW 1's own
  probe re-run on the probe copy checked out at 8891c30 (pi_guard.ts:225 changed to customType "mishmeret-brief",
  display true): `-k steers_the_brief` rc 1, its `E` line the entry's `'customType': 'mishmeret-brief'` and
  `'display': True`. At 971d072 the same change passed ("1 passed").
- NIT 1: FIXED - check_hook.py's comment and both printed sizes (n x 66), the plan's two sizes (3,960, 30,360, the
  run's printed 64 x n said), test_board.py's `_brief` docstring and comments (2,640; 59,400), the part's bound (+ 66).
- NOTE 1: nothing to change; none changed.
- The gate: `land.py gate --tree <a clone -s at 8891c30>`, rc 0, "400 passed, 5 warnings in 681.66s".
- THE MUTATIONS: drill.py from copy2, `--only notes/brief-hook/mutations.json --workers 2`: "rows 18: RED 18, GREEN
  0, apart 0, EXIT 0, faults 0, timeouts 0", rc 0. b1-b12 and b15 on the same first `E` lines as at 971d072. b13,
  b14, b16 now red one assertion sooner, on the session file's entry (`AssertionError: []`, no brief in the run)
  where they read StopIteration - the same rule. b17 and b18 on the new entry (`'customType': 'mishmeret-brief'`;
  `'mishmeret-hook'` with display true).
- At the landing: `git merge-tree --write-tree main 8891c30` conflicts in .claude/skills/mutation-drill/manifest.json
  (both entries kept) and notes/STATE-mishmeret-builder.md (the builder's to keep).

R54: the round's net lines - tests +11 (test_pi_role +11, test_board 0), check_hook.py 0, rows +2; helpers tried: the
pi test's own `pi_run` (widened, not copied) and pi's own session file (`--session-dir`); no second path found.

THE VERDICT: READY TO LAND (NOTE 1 stands as a note).

## The rebase at 631b1edd9d8a (#1159): READY TO LAND

land.py's rebase onto main f94aeef stopped on the two conflicts named above; resolved, no commit's patch-id matched
8891c30 and land.py refused. builder-brief-hook at 631b1ed (`git rev-parse`), f94aeef under it and on main.

- Per file (perfile.sh: `git diff | git patch-id --verbatim`, 09bd4ce..8891c30 against f94aeef..631b1ed): 16 files,
  14 the same; DIFFERS in the manifest (the resolution) and the builder's state.
- The manifest as JSON (manifest.py): main's 40 entries, then the branch's one added entry, in order - "rebased ==
  main + added (in order): True"; nothing of main's dropped.
- Main's changes since 09bd4ce touch none of the piece's code or test files (both sides changed only the manifest,
  README.md, docs/REFERENCE.md and the builder's state), so the 18 rows ran on the code as it lands.
- tests/test_mutation_drill.py on a copy at 631b1ed: "2 passed". One state commit after the round (notes alone).
- Not run: the whole gate at 631b1ed - land.py's at the landing.

THE VERDICT: READY TO LAND at 631b1ed (#1161, typed; copies #1162, #1163).

## Scratch

`<scratch>/bb/`: copy2 (8891c30; gate2.out, drill2/, runs2/), copy (971d072), probe (LOW 1's), ch/ (check_hook.py's scratch project and runs), drill/ and runs/.
`<scratch>/bh/`: measure_cut.py (from e99f73a) and cut/ (its two runs); recount.py, hookctx.py, binscan.py (the bundle's strings - no size found there), gen.py, sizes.sh and
their outputs; w7000/, w10500/, w15800/ (the size probes' folders). The probes' transcripts are in ~/.claude/projects
under the scratch folders' names.
