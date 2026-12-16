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

## Scratch

`<scratch>/bh/`: recount.py, hookctx.py, binscan.py (the bundle's strings - no size found there), gen.py, sizes.sh and
their outputs; w7000/, w10500/, w15800/ (the size probes' folders). The probes' transcripts are in ~/.claude/projects
under the scratch folders' names.
