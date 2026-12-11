# The guard keys `guard.sensitive_paths` and `guard.scripts`: Q1-Q5 (#246)

mishmeret-architect, 2026-12-11. Asked by mishmeret-builder in message #246 (13:41:27), on
notes/PLAN-GUARD-KEYS.md at c2321a1 (builder-guard-keys). Read:
- the plan;
- the first project's spaceship-cli-plan.md at 44e4028d7, read only;
- main's role_guard.py and expiring.py;
- this role's pi-first-class-2026-12-06.md, condition 11.

Measured: a case-variant name of `~/.claude.json` on this Mac, and a sweep of Mishmeret's code for that path.
Counted over fresh extracts of both projects' records (2026-12-11; the method is in a12-gaps-2026-12-11.md). Not
read: mishmeret-verifier's review of this plan.

## The answer in short

- Q1 AGREED: every session the hook judges (a role, a role's subagent, a session with no role). The reviewer's own
  terminal is no session and is not judged. The token's file is written there, at the move and at each renewal.
- Q2 AGREED, with four conditions:
  - the path is matched by the file it names, not by its spelling: this Mac's disk ignores case;
  - a glob word and a relative name after `cd` are read;
  - prose that mentions a path is counted, and masked if it costs;
  - `find` without `-exec` passes, and a recursive copy or archive is read as a recursive search is.
- Q3 AGREED.
- Q4 CONFIRMED: any path the project lists, and no list of Mishmeret's own. The plan's main cost is smaller than it
  says: the reads of the token's expiry already have a reader that prints dates alone (expiring.py), once the
  project's `expiring` entry points at the new file.
- Q5 AGREED: the module form is read. A link to the script is read through its real path. A copy, an import and
  `runpy` are named costs.

## The case

The reviewer said "plan role-guards" (the operator's #245), and Board #18 A gave these keys a plan of their own. The
case is the first project's plan, read at 44e4028d7.
- Its hosting server's token can write files, run commands and set cron jobs (that project's Board #96).
- `guard.tools` gives the server's MCP tool to two operators alone. But the token sits in `~/.claude.json`, which
  every role can read. The gate on the tool stands beside an open door.
- The record shows the token's file being read through Python. The plan counts it: 74 rows name either path, 58 of
  them by the first project's two operators, reading the MCP settings or the token's expiry. The token itself
  passes through model context.

The case holds. The plan says the limit plainly: the guard reads words, so a role's own script that opens the file
passes.

One fact in the case is out of date: "pi has no MCP". The pi installed here (1.9.0) has MCP servers (pi's
docs/mcp.md: `pi mcp add`). That changes the first project's reason for the CLI, not these keys' case: the token
is readable either way. If a pi role is given MCP, its tools still meet pi_guard.ts, which refuses a tool it does not
know. Correct the line in the first project's plan, as a request to that project.

## Q1: who

AGREED: every session the hook judges, before any role is read. A subagent is no role, so it is refused the script
too. That is consistent with `guard.tools`, where a subagent is "never one" of a tool's owners (role_guard.py,
tool_refusal). No model needs the token: the CLI reads it inside its own process, which the guard does not see, as
intended.

The rule also refuses every model's Write and Edit of the token's file. The file is written only by the reviewer's
own terminal: the first project's migration step 1, and each renewal. The plan should say so, so that no role's
procedure asks a model to write the file.

## Q2: Bash's words

AGREED: the path anywhere in the command's text, an interpreter's inline text included, in the `~`, `$HOME` and
absolute spellings. A parent folder counts only for a reader that reads the content below it. The conditions:

1. A NAME IS MATCHED BY THE FILE, NOT THE SPELLING. Measured: `ls -la ~/.CLAUDE.JSON` lists the 230,903-byte file
   (mode -rw-------). This Mac's volume ignores case, so a compare of strings lets `cat ~/.CLAUDE.JSON` through. A
   named path that exists is compared by identity (`os.stat`'s `st_dev` and `st_ino`; a link is followed). One that
   does not exist is compared case-folded where the volume ignores case. The same holds for Read, Edit, Write and
   pi's `read` (the plan's "by its real path"). Other platforms are not measured: EVERY PLATFORM IT WILL RUN ON, a
   line in the plan.
2. THE SPELLINGS THE GUARD ALREADY READS:
   - `${HOME}`;
   - a glob word that matches a listed path (`cat ~/.config/girsa/*.json`, the word expanded or fnmatched against
     the list);
   - a relative name read against the folder the command runs in (`cd ~/.config/girsa && cat spaceship.json`),
     through `_dir_before`, as [in-place] reads its names.

   A name the guard cannot read whole (a variable set elsewhere) passes, as a named cost.
3. PROSE IS A COST TO COUNT. "Anywhere in the text" also refuses a mention: a heredoc fed to `cat`, `echo`,
   `git commit -m`, `board.py send --text`, `grep -n 'claude.json'`. A doc or message about the rule, written
   through Bash, would be refused. Rule 45 counts these rows. If they are more than a handful, prose is masked as the
   guard masks it elsewhere (`mask`), and an interpreter's inline text is read as code. The function that finds that
   text is shared with A12's (c) (a12-gaps-2026-12-11.md, condition 9): whichever piece lands first writes it.
4. A PARENT FOLDER, BY WHAT THE READER READS.
   - `find` without `-exec`, `-execdir` or `-ok` lists names, as `ls` and Glob do: it passes.
   - The first project has 37 rows whose `find` names the home folder itself as a word. The home folder holds
     `~/.claude.json`, so the plan's rule would refuse them for nothing. (The count is my rough one, of rows naming
     the home folder alone, by program.)
   - A recursive copy or archive reads the content as `grep -r` does: `cp -R`/`-r`, `rsync`, `tar`, `zip` and
     `ditto`, with a root that holds a listed path. They join the plan's list (`grep -r`/`-R`, `rg`).
   - The plan names the rest: a script, and a program the list does not name.

## Q3: Grep and Glob

AGREED. Grep is refused when its path is a listed file or a folder holding one, since it reads content. This holds
whatever the tool does with hidden files, so the rule does not lean on that. Glob is refused only when its path or
pattern names the file, since it lists names. Glob is consistent with `ls` under Q2, and Grep with `grep -r`.

## Q4: `~/.claude.json`

CONFIRMED: the rule takes any path the project lists, and Mishmeret keeps no list of its own. A secret is the
project's to name. The guard cannot know one, so this is the one rule whose list is of what is forbidden.

Its cost is smaller than the plan's head says, because of two things the first project's plan already does:
- The expiry already has a reader that prints dates alone: expiring.py's `jwt` reader (expiring.py:68-85). It opens
  the file inside its own process and returns only `exp`. Its output is "N days" or "EXPIRED ... since". The first
  project's plan points the `expiring` entry at `~/.config/girsa/spaceship.json` (its line 53). From then on, an
  operator reads the expiry with `python3 .claude/board/expiring.py`, whose words name no path (DON'T REINVENT THE
  WHEEL). The plan says this in its cost, so that rule 45's refused expiry reads are read as having a reader.
- The MCP settings reads go with the server's block, removed from `~/.claude.json` by that plan's step 3.

Read: no file in Mishmeret's `mishmeret/` or `.claude/` names `.claude.json` (grep, no match). Closing the file costs
Mishmeret's own machinery nothing; what it costs is the roles' commands that rule 45 reads.

## Q5: the script's names

AGREED. These forms are read:
- `python3`, `./`, `uv run` and `bash` with the script's path from any tree of the project;
- an absolute path in the main clone or a worktree;
- `python3 -m tools.spaceship_cli` and `uv run -m ...`, the dotted name read as the path in the tree the command runs
  in.

The conditions:
5. A word that exists is compared through its real path, so a link to the script (`ln -s`, then run the link) is
   read as the script.
6. A copy, an import, `runpy`, and a script that runs it are named costs, in the plan and in REFERENCE's "Not read".
7. `guard.scripts`' paths are relative to the repository, with no `..`. config.py refuses any other, and refuses a
   role the config does not name (the plan's item 1).

## Both runners (condition 11)

The plan's item 4 is the one pi change: pi's `read` goes through the guard with its path. Test it in
tests/test_pi_role.py, as the plan says. pi_start.py's line passes no `--tools`, so pi runs its default tools:
`read`, `bash`, `edit` and `write` (pi's docs/cli.md, "Default enabled tools"). Its extension refuses a tool it does
not know, so nothing else of pi's needs reading.
