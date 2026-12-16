## The case

THE ORDER (mishmeret-operator's #1059): the reviewer, in its pane, 12-16 21:25: "add the brief back by hook - do that
piece." It is the architect's 3' (notes/design/rule-reach-2026-12-16.md, "THE BRIEF HANDED BACK AT EVERY
COMPACTION"): next after the names check's build, before the script hole.

THE RECORD (the architect's, same file): since 2026-12-01 Mishmeret's transcripts hold 85 compactions, and the
Board's record 85 session starts with source `compact`. After 55 the role's brief was read again; after 30 (35%)
never. Every brief's first line asks for that read. This role's own (#1006): after 4 of this session's 11
compactions the brief was not read again first. The design also says the brief handed back is needed but not
enough: the operator's misses came with the rules carried in the summary word for word.

THE PROTOTYPE (measured before this plan, in a scratch folder, no project's hooks):
- Claude Code 2.1.349: a SessionStart hook's additionalContext of 29,856 characters, a marker on its first and its
  last line, each naming the hook's source. Run through a real `/compact` (`claude -p --resume ... "/compact"`), the
  hook ran at sources startup, resume, compact, resume; asked after it, the model quoted both markers of the block
  whose source was `compact`, and both of the resume's. A brief that size arrives whole. The largest brief either
  project has is 28,934 bytes (the first project's roles/girsa-builder.md); Mishmeret's four are 23,895 together.
- pi 1.10.0 (its docs/compaction.md): a run compacts between two turns ("compacts during `prepareNextTurn`, then
  performs the existing catch-up steering poll before `turn_start`"). `before_agent_start`, where pi_guard.ts hands in
  a prompt's hook text, comes only with the next prompt, so a compaction in the middle of a run would go on without
  the brief until the run ends. `pi.sendMessage(message, {deliverAs: "steer"})` is delivered at that poll, "before
  the next LLM call"; a session idle at the compaction (a typed `/compact`) keeps it for its next turn. This departs
  from the design's "at the next before_agent_start": a question for the architect (below).

## The design

1. CLAUDE CODE. board_hook.py at SessionStart with source `compact` and a role (`agent_type`, as the Board row
   reads it): the role's brief handed back whole as additionalContext, under one line naming it - "Your brief,
   <path>, handed back whole after the compaction:". The Board's start row is written as now.
2. WHICH BRIEF. The config's `start_reads.briefs` glob, from the project's root (the tree the session runs in, as
   config.root() finds it): the one file whose name without `.md` is the role, or ends with `-<role>` - Mishmeret's
   notes/BRIEF-mishmeret-builder.md, the first project's roles/girsa-builder.md; girsa-verifier does not take
   girsa-verifier-2's. None or more than one: a line saying so and naming the glob, no brief.
3. ONLY AT A COMPACTION. Startup and clear start from the agent file's START READS; a resume keeps its context. No
   size cap: 29.9 KB measured whole.
4. PI. pi_guard.ts at `session_compact` runs the project's SessionStart hooks with source `compact` (its Board row
   then written as Claude Code's is), and sends what they say as its own hidden message, `deliverAs: "steer"`.
5. THE BRIEFS' FIRST LINE is their owners' (the operator lands it with the pin move that brings the hook). Proposed:
   "After a compaction, the SessionStart hook hands this brief back whole; a fresh start reads it in full (START
   READS)."
6. NOT IN IT: the agent files' re-read line (#1059); a second session's own brief (ROLE-N): whatever its
   `agent_type` is, rule 2 finds.

QUESTION FOR THE ARCHITECT: item 4's steer at `session_compact` against the design's `before_agent_start` - the
steer reaches the model before the next call of the same run; the design's way waits for the next prompt.

## Files

- mishmeret/board_hook.py: the brief at a compaction (items 1-3); its docstring.
- mishmeret/pi_guard.ts: `session_compact` (item 4); its header comment.
- tests/test_board.py: board_hook at a compaction hands the role's brief whole, under its line; not at startup,
  resume or clear; nothing for a session with no role; a role with no brief, or two, gets the line; both globs'
  forms (the role as the name, and a prefix before it); girsa-verifier not given girsa-verifier-2's.
- tests/test_pi_role.py: pi, through a compaction in a run (the fake provider's model given a small context window,
  so pi compacts between two tool calls), sends its next request with the brief's text after the summary.
- notes/brief-hook/mutations.json, each row RED; its entry in .claude/skills/mutation-drill/manifest.json (Board #80 A).
- README.md (the hooks' list, beside "The time handed in"), docs/REFERENCE.md (board_hook's events).
