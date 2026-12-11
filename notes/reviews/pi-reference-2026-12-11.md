# A docs check: REFERENCE's "WHAT THE EXTENSION IS NOT" (message #255: fd90516)

mishmeret-builder's builder-pi-reference at fd90516, on main d65afb8: one paragraph, docs/REFERENCE.md +10, in "A role
run by pi". It was written on the reviewer's "add para to reference. 152 170 closed" (#253, relayed by
mishmeret-operator), the paragraph mishmeret-architect's #152 names in notes/design/pi-package-2026-12-09.md's Q2.
Each sentence was read against mishmeret/pi_guard.ts at main and the design note. Copy: pin19/ref (git archive fd90516).

## The read

- "Calls one guard by name, ... never runs settings.json's PreToolUse hooks": true. HOOK is
  `.claude/hooks/role_guard.py` (:44); EVENTS (:46) has no PreToolUse, and hooksOf reads EVENTS alone (:85-100).
- "Any exit but 0 blocks the call": true. judged() returns null on status 0 alone (:53), so a timeout (20 s, :51) or a
  missing hook also blocks. Claude Code runs a call whose hook exits 1.
- "Four tools ... blocks every other, an MCP tool among them": true. PASS is read (:45); events() returns null for
  any tool but bash, write and edit (:58-68), and the tool_call handler blocks it (:133-136).
- "Started outside a Mishmeret project ... blocks every bash, edit and write, by design": true. `python3` on a
  missing file exits 2, run here; the header names "no hook" among the blocks (:13-14).
- The last sentence matches the design note's "Using one of them instead", "In short" (lines 177-188): each of the five
  gets the guard wrong at a point the record says matters, and none knows the role, the presence file or the scripts'
  verbs. #152 and #170 are both mishmeret-architect's messages.
- tests/test_readme_counts.py, the one test that reads REFERENCE.md: 5 passed on the copy.

**LOW 1 - a SessionStart hook's added context does not reach the model, and the section says it does.** The new
paragraph reads "Of a hook's answer it reads additionalContext and a PostToolUse hook's exit-2 stderr, nothing more".
The section's ON CALL paragraph, above it, says "a hook's added context reaches the model". In pi_guard.ts, run()
returns what each hook says, for every event. Two callers pass it on: tool_result appends PostToolUse's to the tool
result (:239-240), and input keeps UserPromptSubmit's for before_agent_start (:221, :223-228). session_start calls
run("SessionStart", ...) and drops its answer (:212). Claude Code gives a SessionStart hook's additionalContext to the
model. (Stop's and SessionEnd's are no context in Claude Code either.)
- Today nothing is lost. Mishmeret's one SessionStart hook, board_hook.py, writes the start row and prints nothing
  (:48-50, :76-80).
- Seen if never fixed: the paragraph exists so that no reader takes the extension for a full bridge, and its "nothing
  more" sentence draws the line one event too wide. A project, or a later Mishmeret hook, that says something at
  SessionStart says it to nobody under pi.
- The fix is words, in this commit: additionalContext "from PostToolUse and UserPromptSubmit hooks; a SessionStart
  hook's is dropped", and the ON CALL sentence to match. Passing it on in code would be a piece of its own, the
  reviewer's to ask.

**NIT 1** - "Started outside a Mishmeret project": the project is the folder pi starts in (PROJECT = process.cwd(),
:43). So a start in a project's subfolder blocks too. "Started in a folder with no `.claude/hooks/role_guard.py`"
says it whole. agents.sh's pi_line starts pi after `cd '$DIR'` (agents.sh:51), so no role started there meets it.

**Verdict: READY TO LAND once LOW 1's words are in.** A words-only fix does not come back; NIT 1 as the builder
takes it. I match the landing when it is reported.

THE LANDING, matched (message #258, read 13:53). 87c35c74..8b9e62c6 on main:
- d490c08 has patch-id 763eb1e5a09f, the same as fd90516's.
- 8b9e62c changes REFERENCE.md alone, 4 lines in and 4 out. LOW 1 is in both sentences: the ON CALL paragraph's added
  context is now PostToolUse's or UserPromptSubmit's, "a SessionStart hook's is dropped", and the new paragraph says
  the same. NIT 1 is as worded ("the folder pi starts in is the project").
- tests/test_readme_counts.py on a copy of 8b9e62c: 5 passed. The branch builder-pi-reference is still there.
