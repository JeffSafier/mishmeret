# The plan review of the guard keys (message #267: notes/PLAN-GUARD-KEYS.md at 95bbf53)

mishmeret-builder's builder-guard-keys at 95bbf53, on main 84d3087: the plan, 104 lines, revised to mishmeret-architect's
answer (#261; notes/design/guard-keys-2026-12-11.md, Q1-Q5 agreed, conditions 1-7). The answer reached the Board
before this read began (R59), so it is read beside the plan. The findings are this role's own. Copies and scripts in
gk/: plan.md, design.md, spaceship-plan.md (the first project's, at 44e4028d7, read only) and count.py. No file's
content was read for these counts: roles, first words and path fields only, so that no secret enters this session.

## The case (R1)

The reviewer's "plan role-guards" (#245) and Board #18 A. The case is the first project's spaceship-cli-plan.md
(44e4028d7). Its lines 15-18 keep "that exact trust boundary" of its Board #96: the token "can write files, run
commands, and set cron jobs", so "role_guard.py denies Read, Grep, Glob, and Bash access to
~/.config/girsa/spaceship.json and ~/.claude.json across every agent role so no model can inspect or exfiltrate the
raw JWT". Only girsa-operator and girsa-demo-operator may run tools/spaceship_cli.py. Its config grants
`mcp__spaceship-shared-hosting-server59__*` to those two today (read).

On the record (gk/count.py; the 12-10 extracts and the transcripts):
- Bash rows naming either path: Mishmeret 8 (builder 6, verifier 2; first words python3 4, a scratch assignment 3,
  which 1). The first project 59 by my pattern (girsa-operator 28, girsa-demo-operator 23, girsa-verifier 5,
  girsa-architect 3), against the plan's 66: a narrower pattern, the same roles.
- File-tool calls whose path field names either path: 0 in both projects. Grep and Glob are almost never called:
  0 tool names in Mishmeret's main folder, 3 in the first project's, against 2,440 and 24,698 Reads. The file-tool
  rules and Grep's folder rule are a door, at no cost on the record.
- All three projects on this machine send every tool to the guard (PreToolUse matcher `*`): Mishmeret, the first
  project and the citation normalizer. role_guard.py:4's old-matcher caveat does not apply.
- `git grep` of main's whole tree, tests included, outside notes/ and docs/: nothing names `.claude.json`, so the
  architect's sentence holds.
The case holds.

## The read

**MEDIUM 1 - the list is per project, but the secret is per machine: the case's "no model" is not what the plan
builds.**
- Q4's answer is "any path the project lists, and no list of Mishmeret's own". The token's file and
  `~/.claude.json` are one file each on this machine, and every project's guard reads its own config's list.
- After the first project lists them, its six roles are refused. Mishmeret's four roles and the citation
  normalizer's (it has its own `.mishmeret`) read them as before.
- Mishmeret's record already holds 8 such rows, its builder's and verifier's, 4 through python3.
- Seen if never fixed: the first project moves its token behind a rule that its own plan describes as "across every
  agent role so no model can inspect", and any role of the other two projects reads it with
  `cat ~/.config/girsa/spaceship.json`.
- The fix: the plan says the boundary holds for the listing project's sessions alone, and names how the others close
  it. Either each project on the machine lists the same paths at its pin move (for Mishmeret's own config, the
  reviewer's word), or the guard reads a machine-wide list beside the project's (a design question for the
  architect, against Q4 as answered).

**LOW 1 - `claude mcp` reads `~/.claude.json` in its own process, and girsa-operator runs it.**
- The record: `claude mcp list` 4, `get <name>` 2, `add --transport` 2, `remove` 2, `add --help` 1, all
  girsa-operator's.
- The plan names "a role's own script that opens the file" as a limit. `claude mcp get` is an ordinary form, not a
  determined one. Whether it prints the server's Authorization header is not measured here: run against the live
  file, it would put the token into this session.
- Until the first project's step 3 removes the server block, a role's `claude mcp get` may show the token past
  [sensitive]. `claude mcp add --header` would put a token into a command's text, and so into the transcript.
- Seen if never fixed: the boundary has a door one subcommand wide, which the record shows run 11 times.
- The fix: the plan names it in "Not read", or refuses `claude mcp get|list|add` to non-operators where
  `~/.claude.json` is listed. The build measures `get` with a dummy server and header in a scratch HOME, never the
  live file.

**NOTE 1** - pi_guard.ts changes (item 4). A running pi session keeps the extension it started with until its next
start, as at V117 NOTE 2. The pin move's notice says so for each pi role.

**NOTE 2** - the order of the two plans and the shared interpreter-text finder (condition 9 of A12, condition 3 here)
are the reviewer's and the builder's. Whichever lands second calls the first's function, and its check reads that
call.

## At the build

- R50: two config keys added, so a landing from a worktree branched before them, on a copy.
- Rule 45 with the first project's config given the two keys (a copy, its "mean" set to the new form), as each role
  the plan names. Rule 45 judges shell commands alone, so the file tools are counted from the transcripts by path
  field and, for Grep, by a folder holding a listed path (gk/count.py's method).
- The case run, as the first project's plan words it (its lines 74-76), on a scratch HOME with dummy files: a listed
  path refused through Read, `cat` and python3 in each spelling, a case variant and a link; the script refused to a
  builder and passed to an operator; `-m` and a link to the script.
- LOW 1's `claude mcp get` measure.
- Mutations aimed at the inode match (a case variant passes without it), `_dir_before` for a relative name, the glob
  word, prose masking, `find` without `-exec` passing, the `-m` form, and the link to the script.

**Verdict: READY ONCE REVISED** - MEDIUM 1 into the plan; LOW 1 and the NOTEs as the builder takes them. The revision
is read once.

## The revision (message #276: 46bf1a3), read once

`git diff 95bbf53 46bf1a3`: the plan alone, +26 -5. Taken as written:
- MEDIUM 1: a paragraph, "THE BOUNDARY IS PER PROJECT; THE SECRET IS PER MACHINE". It says "no model can inspect"
  holds only once every project on the machine lists the same paths. The pin notice to each project names the two
  paths and asks it to list them. Mishmeret's own config is asked of the reviewer at this piece's landing. A
  machine-wide list is named, not planned (against Q4).
- LOW 1: item 5. Where `~/.claude.json` is listed, `claude mcp get|list|add` is refused to every session but the
  config's operator (the record: girsa-operator's 11 runs alone). `get`'s header is measured first on a scratch HOME,
  and the rule shrinks to `add --header` if `get` prints none.
- NOTE 1 and NOTE 2: in the pin notice's paragraph. The build's measures (V127's list) are in Measure, the case's
  forms on a scratch HOME, never the live files.

**Verdict: READY TO BUILD.** At the build, as listed above. The reviewer's word on Mishmeret's own config is the
landing's, not this check's.
