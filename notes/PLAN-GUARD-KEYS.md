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
~/.claude.json into a file in that project's config folder, ~/.config/girsa/ (mode 600). Two guard rules keep the old trust boundary (that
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

THE BUILD'S RUN OF RULE 45 (main 58779b7 against the build, each project's config copy listing ~/.claude.json and
a file in that project's config folder, the first project's also giving tools/spaceship_cli.py to its two operators; the
scripts and decisions in the builder's scratch, gk/): newly let through 0, faults 0 in every run. Newly refused:
- Mishmeret, 13,838 judged: 8 as a builder, as the operator, and as the role that ran each (`each`). All 8 read
  ~/.claude.json: 6 through Python (builder 4, verifier 2), 2 a builder's test of expiring.py's jwt reader (THE COST).
- The first project, 212,807 judged: as a builder 63, as the operator 61, `each` 61. Of `each`'s 61, 52 read a
  listed path - Python opening ~/.claude.json 33 (demo operator 20, operator 9, verifier 3, architect 1), a shell
  reader (`grep`, `stat`, `for f in`) 5 plus 12 found by hand among the mentions (operator 10, architect 1, demo
  operator 1), and `grep -rl` over ~/.config 2 (ui-steward) - and 9 are PROSE, text a role wrote that names
  ~/.claude.json (operator 6, demo operator 2 in Board messages, architect 1 in a report's heredoc), a cost (PROSE
  below). The verifier's V134 NIT 3 found the ninth: a Board message the sort had read as a Python reader.
- [script]: 0, as planned: the copy's root is a scratch folder and tools/spaceship_cli.py exists nowhere yet.
- The build's first two runs refused 97, then 63, on the first project's `each`, all false: 34 were a `.*` or
  `.[!.]*` in an interpreter's text or a heredoc, globbed in the home folder onto ~/.claude.json, and `grep -e "$HOME"`
  taken as a path; 2 were `"$D".[!.]*`, one word whose start the guard cannot read. Fixed in the build, each with its
  case in tests/test_guard.py and its mutation (s14-s16).

THE CODE ROUND (mishmeret-verifier's V134, notes/reviews/guard-keys-2026-12-12.md, NOT YET): MEDIUM 1, a listed
script or a folder reader inside `( )` or `$( )` passed - the three patterns now read their words as shell words, so a
`)` ends them, and each is a lookahead, so a `$( )` inside another command's words is reached; MEDIUM 2, a test case
carried a person's name copied from the record - now a placeholder, and the build commit made again without it;
LOW 1, `"$HOME"/.claude.json` read whole as one word; LOW 2, a test through the hook's own entry on a config listing
both keys; LOW 3, item 5; LOW 4, `find D | xargs ...` read as `-exec`; NOTE 1, the mention's way round; NOTE 2,
`-Wignore::...` and `-X...` no longer read as `-c`; `tar -C ~ ...` refused as a reader of the home folder, a cost; the
builder's own scratch-HOME `claude mcp add -H` refused, as intended. Rule 45 run again on the round's code: the first
project 63 / 61 / 61 newly refused, the same as above, 0 let through, 0 faults. Mishmeret showed 15 / 15 / 4 newly let
through - wezterm-live and tmux-live refusals of commands running scripts in a scratch folder deleted since the old
side ran (12-11). Main's guard run again on 12-12 lets the same rows through (drift 15 / 15 / 4, read in
r45/drift-*.txt); against it, the round newly refuses 8 / 8 / 8 and lets through 0, faults 0.

THE ROUND'S VERDICT (V134's round, #293): VERIFIED with findings, neither coming back. LOW 1, `find D 2>/dev/null |
xargs cat` and `find D -print | sort | xargs cat` passed (the record: 24 of the first project's 41 find-into-xargs
commands not read); NOTE 1, a folder after a redirect (`grep -r t 2>/dev/null ~/.config`) passed. One cause: a
command's words stopped at a redirect. Fixed: a redirect is read as one of its words and dropped (`_no_redirects`, the
guard's own REDIRECT), and stages may stand between find and xargs (w1-w3; 43 rows RED). FOUND at this fix: a second
`REDIRECT` defined here had replaced the guard's own for the hand-over, in-place and foreign rules - three of their
tests failed in the whole suite, none in the mutation runs, which select this piece's tests alone; the guard's own is
reused. Rule 45 run with both sides together (V134's advice: no drift), 12-12: Mishmeret 8 / 8 / 8 newly refused, the first
project 64 / 62 / 62 - the one row more than above the operator's search for API keys, `find ~ -maxdepth 3 ... |
xargs grep -l <key prefixes>`, which reads both listed files (V134 LOW 4's record row) - 0 let through, 0 faults.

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
     piece's (c) (notes/PLAN-A12-GAPS.md; whichever lands first writes it). BUILT: rule 45 found 9 prose rows of
     226,645 (above; all the first project's, 6 its operator's), a handful (V134 agreed): prose is read with the rest
     and named as a cost, so this piece writes no finder - A12 writes it. But prose comes where roles work on the paths
     (V134: Mishmeret's roles wrote 21 such rows in the three days of this piece), so the pin notice says the first
     project's swap will meet it, and the refusal names the way round: the text written with the Write tool and passed
     as a file (`git commit -F`, `board.py send --text-file`). A glob word is expanded only in the shell's own words, whole: inside quotes or a heredoc, or joined to
     a name before it (`"$D".[!.]*`), `.*` is an interpreter's text or an unread name; and an option's argument to
     grep or rg (`-e "$HOME"`) is no path (rule 45's first runs refused both, fixed: below).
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
   the rule shrinks to `add --header` and the plan says so. MEASURED (Claude Code 2.1.345, a scratch HOME, a dummy server and
   `Authorization: Bearer <dummy>`): `get` prints the header whole; `list` prints none (the URL and the health check);
   `add` prints it redacted, its token in the command's text. So `get`, and `add` or `add-json` with a header, are
   refused; `list` passes. The verifier on Claude Code 2.1.346 (V134 LOW 3): `get` prints `Authorization: [REDACTED]`.
   `get` stays refused: a version that prints the header whole is one update away either way, and the record has 2
   `get` runs, both the operator's.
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
