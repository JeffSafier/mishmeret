## The case

THE ORDER (mishmeret-operator's #1059): the reviewer, in its pane, 12-16 21:25: "add the brief back by hook - do that
piece." It is the architect's 3' (notes/design/rule-reach-2026-12-16.md, "THE BRIEF HANDED BACK AT EVERY
COMPACTION", with its conditions 1-9 since): next after the names check's build, before the script hole.

THE RECORD, the count carried (mishmeret-verifier's #1076 NOTE 1, its recount.py: compact_boundary and pi compaction
entries since 2026-12-01 in Mishmeret's Claude Code and pi transcripts; the brief read again = the first tool call
that Reads a BRIEF-*.md or cats or seds one): 88 compactions; after 66 the brief was read again (20 at the first tool
call), after 22 never (11 before the next compaction, 11 to the transcript's end). The architect's count from its
reread.py was 85 / 55 / 30; the difference is not found, and the case holds either way. The design adds: the brief
handed back is needed but not enough - the operator's misses came with the rules carried in the summary.

WHAT CLAUDE CODE PASSES ON, MEASURED (notes/brief-hook/measure_cut.py, committed; Claude Code 2.1.349): a
SessionStart hook's additionalContext reaches the model whole up to 10,000 characters and is cut from 10,001 - the
transcript's hook_additional_context then holds "Output too large", a 2 KB preview and a saved file's path. Runs:
7,000, 9,000, 9,500, 9,990 and 10,000 whole; 10,001, 10,010, 10,240 and 10,500 cut; 9,000 two-byte letters (about
18,000 bytes) whole - so characters, not bytes. The cut is per hook output (the verifier: another hook's context beside
it did not count). THIS PLAN'S FIRST READING WAS WRONG (#1076 HIGH 1): its prototype took the model's quote of the end
marker for the context arriving whole, and the model had opened the saved file; the script reads the record instead.
BY CHARACTERS: Mishmeret's four briefs (5,162-6,730) and girsa-verifier (5,609) fit; girsa-demo-operator (9,294) fits
with a short heading line; girsa-ui-steward, girsa-architect, girsa-operator and girsa-builder (15,696-28,934) do not.

PI 1.10.0 (its docs/compaction.md:37): a run compacts between two turns, then polls for steered messages before
turn_start; `before_agent_start` comes only with the next prompt. A steer at `session_compact` reaches the model
before the next call of the same run (the architect agrees, #1073; the design's line corrected).

## The design

1. AT A COMPACTION ONLY (condition 3). board_hook.py at SessionStart with source `compact` and a role (`agent_type`,
   as the Board's start row reads it; a subagent, with an `agent_id`, none). A second session's `agent_type` is its
   role - its `-<n>` is only its address (board._second_session_role) - so it gets its role's brief. Startup and clear
   read the brief through START READS; a resume keeps its context.
2. FOUND BY THE CONFIG (condition 1). start_reading_report.py gains `brief_of(role)`: of the files its own glob
   (`start_reads.briefs`, :28) finds, the one whose name without `.md` is the role or ends with `-<role>` -
   notes/BRIEF-mishmeret-builder.md, roles/girsa-builder.md; girsa-verifier never takes girsa-verifier-2's. None or two:
   the hook says so in one line naming the glob, and hands no brief.
3. ONE CAP (condition 6). `BRIEF_CAP = 9_500` in start_reading_report.py, beside `brief_of`: Claude Code's measured
   10,000 less a margin for a release that moves it. The script above measures it again; a release moves the constant
   only through that script's run, its output in this plan.
4. WHOLE UNDER THE CAP (condition 7). Heading and brief together within BRIEF_CAP: "Your brief, <path>, handed back
   whole after the compaction:" and the text.
5. A PART OVER IT, SAID (condition 8). The kept part is the brief's lines before a line its owner writes alone,
   `<!-- the part handed back after a compaction ends here -->`, when heading and part fit; otherwise its first whole
   lines that fit. The heading: "Your brief's first part, <path>, lines 1-N of M, handed back after the compaction; read
   the rest of it now, from line N+1." Never "whole" for a part; never a text the runner cuts.
6. PI, WHOLE. The hook input's `runner` names pi ("pi <version>", pi_guard.ts): pi hands back the whole brief, no cap
   - its test hands back the largest brief on record (condition 2; #1076 LOW 1). pi_guard.ts at `session_compact` runs
   the project's SessionStart hooks with source `compact` (its Board start row then written, as Claude Code's is) and
   sends what they say by `pi.sendMessage({customType: "mishmeret-hook", content, display: false}, {deliverAs:
   "steer"})` - the time line's own form (condition 5), `triggerTurn` left unset (condition 4): an idle session keeps
   it for its next turn and no turn starts.
7. THE OWNER SEES IT (condition 9). start_reading_report.py's report says each brief over BRIEF_CAP whose kept part
   (item 5's marker) is missing or does not fit: "<role>: <n> characters, over the hook's <cap>: mark the part handed
   back after a compaction, or shorten it".
8. THE BRIEFS' FIRST LINE (the operator's #1071): no brief in this plan's Files. The operator changes Mishmeret's four
   with the pin move that brings the hook, and tells their owners; girsa-operator the first project's at its own pin
   move. The words: "After a compaction, the hook hands this brief back whole (Claude Code's SessionStart, pi's
   session_compact); if it did not arrive whole, read this file again before anything else. A fresh start reads it in
   full (START READS)."
9. NOT IN IT: the agent files' re-read line (#1059); a brief split across several hook entries (the architect: not
   taken). THE LIMIT: in the first project, four briefs are over the cap until their owners mark or shorten them; for
   them the rest is still a request, said as one.

## Files

- mishmeret/start_reading_report.py: `brief_of`, `BRIEF_CAPS`, the kept part's marker and reader; the report's line.
- mishmeret/board_hook.py: the brief at a compaction (items 1-6); its docstring.
- mishmeret/pi_guard.ts: `session_compact` (item 6); its header comment.
- tests/test_board.py: at a compaction, a brief under the cap handed back whole under its heading; one over it, its
  marked part and the heading's lines; one with no marker, its first whole lines; a part's heading and text within the
  cap; none at startup, resume or clear, nor for a subagent; none or two found, the line; both globs' forms;
  girsa-verifier not given girsa-verifier-2's; under pi's runner the whole of a 28,934-character brief.
- tests/test_reports.py (start_reading_report's tests): a brief over the cap with no fitting part is reported; one with
  a marker that fits is not.
- tests/test_pi_role.py: pi through a compaction inside a run (the fake model reports a context past pi's threshold,
  so it compacts between two tool calls) sends its next request with the whole brief of about 58,000 characters
  (#1089), its last line in it, after the summary; an idle compaction starts no turn, and the brief comes with the
  next prompt. tests/pi/fake_server.py (the usage reported; the summary's answer), tests/pi/compact_at_input.ts (the
  idle compaction).
- THE CLAUDE CODE CHECK, at the build (not in the suite: it needs a model): the built hook run under Claude Code
  through a real `/compact` for one brief under the cap and one over it; the transcript's hook_additional_context read
  for the whole brief and for the part and its heading - no "Output too large" in either. A script beside
  measure_cut.py; its output in this plan.
- notes/brief-hook/measure_cut.py (this revision); notes/brief-hook/mutations.json, each row RED; its entry in
  .claude/skills/mutation-drill/manifest.json (Board #80 A).
- README.md (the hooks' list, beside "The time handed in"), docs/REFERENCE.md (board_hook's events, the report).

## The review (#1076, NOT READY) and the answers since

- HIGH 1 (the prototype's record: 2 KB and a path): the case's measure, read from the record by a committed script;
  items 3-5, the architect's conditions 6-8 (#1079); the Claude Code check at the build.
- LOW 1 (pi's test at no stated size): item 6 and the pi test, the 28,934-character brief whole.
- NOTE 1 (two counts): the case carries the verifier's, with its method; the architect's named beside it.
- The architect's conditions 4-5 (#1073): item 6. The operator's line (#1071): item 8.
- The architect's #1089 (condition 10, after e99f73a): the cap is per runner, in one place - BRIEF_CAPS, keyed
  by the hook input's runner: Claude Code 9,500, pi none. pi's none is a measure: its test hands back a brief of about
  58,000 characters (twice the largest on record), not the largest itself; if pi ever cuts, it gets a measured cap
  the same way. Items 3 and 6 and the pi test read so at the build.

## The build

- THE CLAUDE CODE CHECK, `python3 notes/brief-hook/check_hook.py <scratch>` (Claude Code 2.1.349, haiku; the built
  board_hook.py as the SessionStart hook, a real `/compact`; the transcript's hook_additional_context read), its
  output as run (its lines 66 characters; the run printed 64 x n, 3,840 and 29,440 - corrected, #1119 NIT 1):
  - a 3,960-character brief: 4,047 recorded, "Output too large" not in it, lines 1-60 of 60; heading "Your brief,
    notes/BRIEF-mishmeret-builder.md, handed back whole after the compaction:"
  - a 30,360-character brief, no mark: 9,461 recorded, "Output too large" not in it, lines 1-141 of 460; heading
    "Your brief's first part, notes/BRIEF-mishmeret-operator.md, lines 1-141 of 460, handed back after the
    compaction; read the rest of it now, from line 142:"
- PI'S COMPACTION IN A TEST: pi 1.10.0 compacts only when it has something older than `keepRecentTokens` (20,000) to
  cut; it did not read that setting from the project's `.pi/settings.json` here, so the test sets it to 1 in an agent
  folder of its own (`PI_CODING_AGENT_DIR`). A typed `/compact` under `pi -p` goes to the model as text, so the idle
  case compacts from an `input` handler (tests/pi/compact_at_input.ts) and waits for it.
- THE MUTATIONS, notes/brief-hook/mutations.json: 18 rows (board_hook 5, start_reading_report 7, pi_guard.ts 6),
  18 RED on a snapshot.

## The code round (#1119, NOT YET at 971d072)

- LOW 1 (condition 5 held by no test): the pi test keeps pi's session file (`pi_run`'s `sessions`, a
  `--session-dir`; else `--no-session` as before) and reads the brief's one entry there: a `custom_message`,
  "mishmeret-hook", display false, whole. Rows b17 (another customType) and b18 (display true), both RED.
- NIT 1: the placeholder lines are 66 characters: check_hook.py's comment and sizes, this plan's two sizes, and
  test_board.py's `_brief` docstring and comments corrected.
