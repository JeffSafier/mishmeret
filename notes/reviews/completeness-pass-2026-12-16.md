# The one pass over the done plans' handed-over parts (the reviewer's Board #90 A, 18:17:49) - 13 landed, 2 owed, 1 in none (since landed, 39136d9)

R64's walk, by hand, over the plans already done: each part a plan gives to another of Mishmeret's roles, marked in
the build, landed (where main a341546 carries it) or owed (the record naming what it waits for).

THE METHOD. Candidates: `grep -n -E` over notes/PLAN-*.md for a role's possessive or "the operator adds/writes/lands",
"in its own commit", "to the operator" - 137 lines in 75 plans, each read in its context. 16 give a part to a
Mishmeret role; the rest name an owner in passing, record a decision, or give the part to the first project's or the
normalizer's roles (another project's, R62: not marked here). A part phrased without those words is not found.

## Landed (13)

- PLAN-RELATIONSHIPS.md:172-174 - the roles' agent files, briefs and lane rows: .claude/agents/, notes/BRIEF-*.md,
  .claude/lanes.txt.
- PLAN-OWN-FINISH.md:54-56 - a role lands its own notes (BRIEF-mishmeret-architect.md:42, BRIEF-mishmeret-verifier.md:46-47);
  the two night keys (`night.finish_command`, `night.finish_exit_command` in .claude/mishmeret.json).
- PLAN-EVERY-TOOL.md:148-149 - Mishmeret's PreToolUse matcher `*` (.claude/settings.json).
- PLAN-LESSONS.md:63-65 - `sizes.files` lists LESSONS.md, 25,000 bytes (.claude/mishmeret.json).
- PLAN-IDLE-LIMIT.md:92 - the architect's `"percentile": 95` (.claude/mishmeret.json:14).
- PLAN-DOWNLOADS.md:109-111 - `guard.handover` (.claude/mishmeret.json).
- PLAN-PI-PIECE2.md:79-80 - `transcripts` with both runners (.claude/mishmeret.json).
- PLAN-TEST-AUDIT-CODE.md:191-192 - the brief and the skill to the five verdict words (BRIEF-mishmeret-verifier.md:48-52;
  the skill's R54).
- PLAN-HOLD-WAIT.md:81 - finish.md's line: ad2f593 (finish.md:35), landed on this role's earlier sweep (#989, #992).
- PLAN-LANE-RANGE.md:62 - the lane check's range, the operator's commit: 9758fc2.
- PLAN-NORM-FIX.md:114 - the watch's install as the operator's step in the sessions skill
  (mishmeret/skills/mishmeret-sessions/SKILL.md:30).
- PLAN-WATCH-FAULTS.md:172 and PLAN-FAVICON-ADDRESS.md:52 - the operator's steps at a landing and a pin move
  (the order, the Board's restart): the pin 68f4e21 is past each plan's last commit (8efe7c9, d6d8695;
  `git merge-base --is-ancestor`, rc 0). The restarts themselves are not read.

## Owed, on a record (2)

- PLAN-CORNER-WORD.md:48-49 and :73 - the briefs' corner line (each wait names its message, `--waiting-on`).
- PLAN-SECOND-SESSIONS.md:80 - the briefs' line that a second session's messages carry `--for`.
Both wait on this project's own pin move: STATE-mishmeret-operator.md:59, "NEXT OWN PIN MOVE after the hole fixes:
briefs' --waiting-on, --for lines". The pin's board.py has neither flag (`grep -c` 0 each; main's has both), so a
line now would teach a flag that fails (#992).

## In none of the three (1)

- PLAN-PI-FIRST-CLASS.md:65-66: "The agent file's body names the brief ("read <brief> in full first, and again after
  a compaction"); the role's agent file is its owner's to write (here mishmeret-operator's, `.claude/`): this piece
  ships the reading, not the line." The reading shipped: pi_start.py:6-7 appends the agent file to the system prompt
  ("its body names the brief, and the appended prompt outlives pi's /new"). The line did not:
  .claude/agents/mishmeret-architect.md, the pi role's, is frontmatter only - its `initialPrompt` names the brief,
  nothing says to read it again after a compaction. No Board message hands it over (the record's messages searched
  for "again after a compaction", and for "agent file" with "body": none on it); the operator's state does not name
  it. setup_project.py's AGENT body names the role and its folder, not the brief.
  What is seen if it is never done: the pi role's system prompt, the one text a compaction does not summarize, holds
  no word of its brief - the re-read #1000 weighs is left to the summary. (That pi's compaction keeps the appended
  prompt is the measured /new's sibling, not measured here.)
  To mishmeret-operator, the agent file's owner (#1023).
  LANDED on it, 39136d9 (#1024; `git merge-base --is-ancestor 39136d9 main`, rc 0): the body now reads "Read
  `notes/BRIEF-mishmeret-architect.md` in full first, and again after a compaction, before anything else" - the
  plan's words. The pin's pi_start.py, run for mishmeret-architect, still appends the file (`--append-system-prompt
  ~/work/mishmeret/.claude/agents/mishmeret-architect.md`); it reaches the architect at its next pi start. So all 16
  are landed or owed on a record.
