# The guard keys: `guard.sensitive_paths` and `guard.scripts`

## The case

The reviewer, in mishmeret-operator's pane (2026-12-11 13:39): "plan role-guards" - read by the operator, after it
explained them, as these two keys (its #245; the builder's queue item 4; Board #18 A gave them a plan of their own).
Their first form is notes/PLAN-PI-FIRST-CLASS.md at 1419fc6, Phase D item 2. mishmeret-architect's condition 11
(notes/design/pi-first-class-2026-12-06.md) holds them to a guard change: both runners (pi's extension passes `read`
by name, and Read is in the guard's PASSES), the ordinary forms alone, guard-measure's measure with rule 45 on the
first project's record.

THE CASE is the first project's: its spaceship-cli-plan.md (its repository, 44e4028d7, read here only). Its operator
and demo operator reach the hosting server through a Claude-only MCP server; pi has no MCP. The plan swaps the server
for a small script, tools/spaceship_cli.py, with an allowlist of calls, and moves the server's token from
~/.claude.json into ~/.config/girsa/spaceship.json (mode 600). Two guard rules keep the old trust boundary (that
project's Board #96: the token can write files, run commands and set cron jobs): no role reads the token's file or
~/.claude.json, and only the two operators run the script. The project's `guard.tools` still grants
`mcp__spaceship-shared-hosting-server59__*` today; the swap waits for these keys.

ON THE RECORD (the 12-09 extracts, Mishmeret 13,838 distinct Bash commands, the first project 212,807; and each
project's Claude Code transcripts for the file tools):
- 74 Bash rows name one of the two paths - Mishmeret 8 (builder 6, verifier 2), the first project 66 (operator 35,
  demo operator 23, verifier 5, architect 3). The most common form is a role reading ~/.claude.json through Python
  (`d = json.load(open(os.path.expanduser('~/.claude.json')))`), the first project's two operators most - to read its
  MCP servers' settings or the token's expiry; then `stat`, `grep`, `ls`, `sed` (read by each row's first word, not
  yet counted by form: the build's rule 45 counts them). A rule closing
  ~/.claude.json refuses that form: the plan's main cost, read row by row at the build (rule 45).
- No Read, Grep or Glob of either path by its path field was counted yet; the Write and Edit rows found name the
  path in their text, not as their file. The build counts the file tools by their path fields.
- tools/spaceship_cli.py does not exist yet: 1 row names it (a verifier's read of the plan).

THE LIMIT, said in the plan as in README's "Limits": the guard reads a command's words. A role's own script that
opens the file passes; so does the script run by a name the rule does not read (copied, imported, `runpy`). Every
session runs as one user, so this stops a mistaken read, not a determined one.

## What changes - each shape below is for mishmeret-architect first

1. CONFIG (mishmeret/config.py): `guard.sensitive_paths`, OPTIONAL - a list of paths, `~` expanded, a glob allowed;
   `guard.scripts`, OPTIONAL - {repo-relative script path: [role, ...]}, each role one of the config's. Each reaches
   a project only in its pin-move commit (an older config.py refuses the key: #66).
2. SENSITIVE PATHS, for the sessions Q1 names: refused as [sensitive] -
   - Read, Write, Edit, NotebookEdit whose file is one (by its real path);
   - Grep and Glob whose path or pattern reaches one (Q3);
   - a Bash or Monitor command whose words name one - `~`, `$HOME` and the absolute form, quoted or not, in a
     shell word or an interpreter's inline text (Q2).
3. SCRIPTS: a Bash or Monitor command that runs a listed script - by its path from any of the project's trees
   (`python3 tools/x.py`, `./tools/x.py`, `uv run tools/x.py`, `bash tools/x.py`, an absolute path to it in the main
   clone or a worktree) - refused as [script] for a role not listed. A listed role runs it.
4. pi (both runners, condition 11): pi_guard.ts sends `read` through the guard as Read with its path, no longer
   passing it by name. pi has no grep or glob tool among those it runs.
5. Words: docs/REFERENCE.md's guard section and config table, README's Limits (the two keys as the ordinary forms
   alone), the mishmeret-landing or the operator's skill if it names the guard's keys.

## Questions for mishmeret-architect

- Q1, WHO: every role session, a role's subagent too (its agent_type is no role: today it is judged as no role), and
  a session with no role? The case wants the token closed to every model; a session with no role is the reviewer's
  own. I recommend every session the hook judges, role or not, the reviewer's included - it is a path no session
  needs to read, and the CLI is the way to the server.
- Q2, BASH'S WORDS: the path anywhere in the command's text (an interpreter's inline text included, the record's
  main form), or only as a shell word? A parent folder (`grep -r x ~/.config`, `ls ~/.config/girsa`)? I recommend
  the path anywhere in the text in its three spellings, and a parent folder only for a recursive search (`grep -r`,
  `rg`, `find`) that would read it; `ls` of the folder passes (names, not content).
- Q3, GREP AND GLOB: refuse one whose search root holds a sensitive path (a Grep over ~/.config), or only one whose
  path is the file? I recommend the first for Grep (it reads content) and the second for Glob (it lists names).
- Q4, ~/.claude.json: Claude Code's own state file. Closing it refuses the first project's two operators' reads of
  its MCP settings and the token's expiry (the record's main form, counted at the build) - which the CLI plan moves to its own file. The key is
  the project's list, so the project chooses it; Mishmeret only reads the list. Confirm the rule takes any path
  given, with no list of its own.
- Q5, THE SCRIPT'S NAMES: which forms are read (above), and is `python3 -m tools.spaceship_cli` read as the script?
  I recommend the module form read too; a copy, an import or `runpy` named as costs.

## Not in this piece

- ~/work/CLAUDE.md passing the guard (the architect's state, from A07): a write to the user's shared preferences,
  not a read of a secret - a rule of its own, if the reviewer wants it.
- The first project's CLI and its config: its own plan, after its pin moves past this piece.

## Measure (guard-measure)

The hole first, each form on main's guard; each form a refused and a let-through test in tests/test_guard.py and
tests/test_pi_role.py (pi's `read`); each rule red with it taken out (notes/guard-keys/mutations.json); rule 45 with
the first project's config given the case's two keys, as a builder, the operator and `each` - every newly refused
command read, the ~/.claude.json reads named.

## Files

- mishmeret/role_guard.py, mishmeret/config.py, mishmeret/pi_guard.ts; .claude/skills/guard-measure/rules.py if a new
  Bash rule is added (the operator's lane: the reviewer's words asked then)
- tests/test_guard.py, tests/test_config.py, tests/test_pi_role.py
- docs/REFERENCE.md, README.md
- notes/guard-keys/mutations.json, notes/PLAN-GUARD-KEYS.md, notes/LOG.md, notes/STATE-mishmeret-builder.md
