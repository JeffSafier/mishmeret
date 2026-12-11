# The guard keys: `guard.sensitive_paths` and `guard.scripts`

## The case

The reviewer, in mishmeret-operator's pane (2026-12-11 13:39): "plan role-guards" - read by the operator, after it
explained them, as these two keys (its #245; the builder's queue item 4; Board #18 A gave them a plan of their own).
Their first form is notes/PLAN-PI-FIRST-CLASS.md at 1419fc6, Phase D item 2. mishmeret-architect's condition 11
(notes/design/pi-first-class-2026-12-06.md) holds them to a guard change: both runners (pi's extension passes `read`
by name, and Read is in the guard's PASSES), the ordinary forms alone, guard-measure's measure with rule 45 on the
first project's record.

THE CASE is the first project's: its spaceship-cli-plan.md (its repository, 44e4028d7, read here only). Its operator
and demo operator reach the hosting server through an MCP server Claude Code runs (pi gained MCP in 1.9.0; the
plan's reasons are its own: a small allowlisted script, one boundary for both runners). The plan swaps the server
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

## What changes

mishmeret-architect's answer to Q1-Q5 (its #261; notes/design/guard-keys-2026-12-11.md): all five agreed, with
conditions 1-7, built in below.

1. CONFIG (mishmeret/config.py): `guard.sensitive_paths`, OPTIONAL - a list of paths, `~` expanded, a glob allowed;
   the project's list alone, Mishmeret keeps none of its own (Q4). `guard.scripts`, OPTIONAL - {script path: [role,
   ...]}: the path relative to the repository with no `..`, each role one the config names; config.py refuses any
   other (condition 7). Each reaches a project only in its pin-move commit (an older config.py refuses the key: #66).
2. SENSITIVE PATHS, refused as [sensitive] to every session the hook judges, before any role is read - a role, a
   subagent, a session with no role (Q1):
   - Read, Write, Edit, NotebookEdit whose file is one. The token's file is written only from the reviewer's own
     terminal (the first project's move, each renewal): no role's procedure asks a model to write it.
   - Grep whose path is a listed file or a folder holding one (it reads content); Glob only when its path or pattern
     names the file (it lists names) (Q3).
   - A Bash or Monitor command whose text names one - an interpreter's inline text included - in the `~`, `$HOME`,
     `${HOME}` and absolute spellings, a glob word matching a listed path, and a relative name read against the
     folder the command runs in (`_dir_before`) (condition 2). A name the guard cannot read whole passes, named.
   - A parent folder only for a reader of the content below it: `grep -r`/`-R`, `rg`, `cp -R`/`-r`, `rsync`, `tar`,
     `zip`, `ditto` with a root holding a listed path. `ls`, and `find` without `-exec`, `-execdir` or `-ok`, list
     names and pass (condition 4; the first project's 37 `find` rows naming the home folder).
   - MATCHED BY THE FILE, NOT THE SPELLING (condition 1): a named path that exists is compared by `st_dev` and
     `st_ino`, links followed - this Mac's volume ignores case, and `ls -la ~/.CLAUDE.JSON` lists the file; one that
     does not exist is compared case-folded where the volume ignores case. The file tools and pi's `read` the same.
     Measured on macOS alone: EVERY PLATFORM IT WILL RUN ON is not claimed.
   - PROSE (condition 3): a mention in a heredoc fed to `cat`, in `git commit -m`, `board.py send --text`, a `grep`
     pattern would be refused too. Rule 45 counts these rows; if more than a handful, prose is masked as the guard
     masks it elsewhere (`mask`), and an interpreter's inline text is read as code - its finder shared with the A12
     piece's (c) (notes/PLAN-A12-GAPS.md; whichever lands first writes it).
3. SCRIPTS, refused as [script] for a session not listed (a subagent and no role included): a Bash or Monitor command
   that runs a listed script - `python3`, `./`, `uv run` or `bash` with its path from any of the project's trees, an
   absolute path in the main clone or a worktree, and `python3 -m` or `uv run -m` with the dotted name read as the
   path in the tree the command runs in (Q5). A word that exists is compared through its real path, so a link to the
   script is read as the script (condition 5). A copy, an import, `runpy` and a script that runs it are named costs
   (condition 6).
4. pi (both runners, condition 11): pi_guard.ts sends `read` through the guard as Read with its path, no longer
   passing it by name. pi_start.py passes no `--tools`, so pi runs read, bash, edit and write, and the extension
   refuses any other: nothing else of pi's needs reading.
5. `claude mcp` (V127 LOW 1): it reads ~/.claude.json in its own process - `get <name>` may print a server's
   Authorization header past [sensitive], and `add --header` puts a token in a command's text. Where a listed path
   is ~/.claude.json, `claude mcp get|list|add` is refused to every session but the config's operator (the record:
   girsa-operator's 11 runs alone - list 4, get 2, add 3 with `--help` 1, remove 2). Whether `get` prints the header
   is measured at the build with a dummy server and header in a scratch HOME, never the live file; if it does not,
   the rule shrinks to `add --header` and the plan says so.
6. Words: docs/REFERENCE.md's guard section, its config table and "Not read" (condition 6's costs), README's Limits
   (the two keys stop a mistaken read, not a determined one).

THE BOUNDARY IS PER PROJECT; THE SECRET IS PER MACHINE (V127 MEDIUM 1). Each project's guard reads its own config, so
a path the first project lists is closed to its six roles alone: Mishmeret's four and the citation normalizer's read
it as before (Mishmeret's record holds 8 such rows, its builder's and verifier's, 4 through python3). The first
project's plan says "no model can inspect" the token; that holds only once every project on the machine lists the
same paths. So: the pin notice to each project names the two paths and asks it to list them at its pin move; for
Mishmeret's own config, the reviewer's word is asked at this piece's landing (the operator's lane). A machine-wide
list beside the project's would close it in one place, against Q4 as answered: not planned, named here.

THE COST, ~/.claude.json closed (Q4): the first project's operators' reads of it are of two kinds, each with a way
after its CLI plan: the token's expiry, which expiring.py's `jwt` reader prints as dates alone (expiring.py:68-85)
once the project's `expiring` entry points at the new file; and the MCP settings, which go with the server's block
(that plan's step 3). Rule 45's refused expiry reads are read as having that reader. No file in Mishmeret's
`mishmeret/` or `.claude/` names `.claude.json` (the architect's grep).

## Not in this piece

- ~/work/CLAUDE.md passing the guard (the architect's state, from A07): a write to the user's shared preferences,
  not a read of a secret - a rule of its own, if the reviewer wants it.
- The first project's CLI and its config: its own plan, after its pin moves past this piece. Its "pi has no MCP" is
  out of date (pi 1.9.0, docs/mcp.md; the architect's): for that plan, not these keys' case.

## Measure (guard-measure)

The hole first, each form on main's guard, on a scratch HOME with dummy files (the case's forms run there, never on
the live files); each form a refused and a let-through test in tests/test_guard.py, tests/test_config.py (R50: the
two keys) and tests/test_pi_role.py (pi's `read`); each rule red with it taken out (notes/guard-keys/mutations.json) -
the inode match, the relative name after cd, the glob word, prose masking, find without -exec, `-m`, a link to the
script, `claude mcp` among them (V127); the file tools counted from the transcripts by path field and by a folder
holding a listed path; rule 45 with the first project's config given the case's two keys, as a builder, the operator
and `each` - every newly refused command read, the ~/.claude.json reads named.

THE PIN NOTICE says: the two paths to list in each project's config; pi's `read` through the guard reaches a running
pi session only at its next start (V127 NOTE 1). THE ORDER of this piece and A12 is the reviewer's; the second to land
calls the first's interpreter-text finder (V127 NOTE 2).

## Files

- mishmeret/role_guard.py, mishmeret/config.py, mishmeret/pi_guard.ts; .claude/skills/guard-measure/rules.py (the two
  Bash rules in RULES - the operator's lane: the reviewer's words asked on the Board then)
- tests/test_guard.py, tests/test_config.py, tests/test_pi_role.py
- docs/REFERENCE.md, README.md
- notes/guard-keys/mutations.json, notes/PLAN-GUARD-KEYS.md, notes/LOG.md, notes/STATE-mishmeret-builder.md
