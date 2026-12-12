# The build check of the guard keys (message #289: builder-guard-keys at 7cae678)

mishmeret-builder's builder-guard-keys at 7cae678 (`git rev-parse`), on main 51f9dea (`git merge-base
--is-ancestor`: rc 0). The build is 7cae678 alone; the plan's commits were read as V127 and V129
(notes/reviews/guard-keys-2026-12-11.md). Checked once, at that commit, on copies in this role's scratchpad: `git
archive 7cae678` (the suite, the mutations, the probes), main's `git archive 51f9dea` (rule 45's old side, the probes'
main side), and a scratch clone at 7cae678 (the demo's test). No live secret was read. The probes run on a scratch HOME
with dummy files; the counts read commands, roles and path fields, never a file's content.

## The case, run (R1, R2)

The first project's spaceship CLI plan (V127): no role reads the token's file or `~/.claude.json`, and only its two
operators run tools/spaceship_cli.py. Run through role_guard.py's own entry (an event on stdin, exit 2 a refusal), on
main's guard and the build's, under a placeholder project: a repository with the script and a worktree, a config
listing the two paths and the script, a scratch HOME (pp/setup.sh, pp/probe.py, cases.json, cases2.json).
- Main lets every case form through. The build refuses each as planned:
  - [sensitive], for a builder, the operator, a subagent and a session with no role: the record's own form
    (`json.load(open(os.path.expanduser('~/.claude.json')))`, inline and in a heredoc), `stat`, `grep -c`, `cat`,
    `jq`, `head -c $HOME/...`, a variable (`D=~/.config/girsa; cat $D/spaceship.json`), `..` in the path, a name
    after `cd` and `pushd`, a case variant (`~/.CLAUDE.JSON`), a link to the file, Monitor's `tail -f`; Read, Write,
    Grep on `~/.config` and Glob `**/*.json` in the home folder; `claude mcp get` and `add -H` for a builder; a
    commit message naming the path (the named cost).
  - [script], for a builder and a subagent: `python3`, `./`, `sh`, `uv run`, `uv run -m`, `python3 -m`, `env`,
    `exec`, `nohup`, `time`, an absolute path in the main clone, a link to the script.
- Passed as planned: the two operators' runs of the script, the operator's `claude mcp get` and `add -H`, `claude mcp
  list`, `ls` of the folder and of the home folder, another script, reading the script, Glob `*.py` elsewhere.
- pi's `read`: tests/test_pi_role.py's new test runs pi through the real hook (in the suite below), and v2 below goes
  RED in it.

## The checks

- THE SUITE, as the builder's brief runs it (`env -u MISHMERET_CONFIG -u MISHMERET_AS -u CLAUDE_PROJECT_DIR <the
  Python with pytest> -m pytest tests/ -q`). On the archive copy: 361 passed, 1 failed. The failure is
  test_visitor.py's demo, "rev-parse HEAD gave rc 128: not a git repository", which comes from the copy, as at V101
  (notes/reviews/readme-counts-2026-12-09.md). On the scratch clone at 7cae678, tests/test_visitor.py: 7 passed. So
  362, the builder's count.
- THE BUILDER'S MUTATIONS, re-run alone (mutate.py on an archive copy, tests/test_guard.py and tests/test_config.py
  `-q -x`; pi's over tests/test_pi_role.py): the baseline passed, and each of the 32 rows is RED, as are pi's 2. Each
  red is an assertion in the rule's own case, its E line naming the form (s1 `cat ~/.claude.json`, k3 `python3 -m
  tools.x`, c1-c4 `DID NOT RAISE ConfigError` ...). t4, t5 and k6 are red on the source-text assertions that check()
  calls the rules (LOW 2). s16's E line is how MEDIUM 2 was found.
- THE VERIFIER'S OWN, aimed at what the case rests on: the two keys read from the config (mutv.json, over
  test_guard.py, test_config.py and test_pi_role.py whole):
  - v2, `SENSITIVE = ()`: RED in test_pi_role.py's new test (`E AssertionError: {"token": "dummy"}`: pi read the
    secret).
  - v1, `SCRIPTS = {}`: GREEN. LOW 2 below.
- RULE 45 (guard-measure's decide.py and compare.py at 7cae678). Old: main 51f9dea's `mishmeret/` (the builder's
  58779b7 side; `diff -r` against the builder's copies, and `git diff 58779b7 51f9dea -- mishmeret/
  .claude/skills/guard-measure/`: nothing). New: 7cae678's. The builder's four config copies, read against the live
  configs (a JSON comparison): the two keys added and nothing the guard reads changed (Mishmeret's lacks today's
  `guard.main: "main"`, its default; the first project's has two `idle` values as numbers). The extracts are today's
  (extract.py; Mishmeret 15,142 commands, the first project 214,911), which hold every row of the builder's 12-09
  ones (13,838 and 212,807) and 1,304 and 2,104 more. Each side ran in its own process; compare.py's rc 0 for all six.
  - Newly let through 0 and faults 0 in every run.
  - Newly refused, the first project: 63 as a builder, 61 as the operator, 61 as the role that ran each. These are
    the builder's counts, and the same commands as its cmp files (a set comparison, each of the three). None of the
    2,104 commands since 12-09 is among them. Each of `each`'s 61 was read at its mention (rows.py, g61.txt):
    - 52 read a listed path: python3 opening `~/.claude.json` (the demo operator, the operator, the verifier, the
      architect); a shell reader (`grep`, `stat`, `awk`, a `for` loop); and the ui-steward's `grep -rl` over
      `~/.config`, twice.
    - 9 are prose: the operator 6 (a commit text and Board texts about the token's key), the architect 1 (a
      report's "Not read" list in a heredoc), the demo operator 2 (two Board sends naming the token's file). The
      plan says 53 and 8. The one row sorted otherwise is the demo operator's second Board send (its relay to
      girsa-operator), which is prose here. NIT 3.
  - Newly refused, Mishmeret: 29 as a builder, 23 as the operator, 31 as the role that ran each. 8 of `each`'s 31
    are the 12-09 extract's, the builder's 8: mishmeret-builder 6 (three python3 reads, and three commands of its
    scratch measures of expiring.py's reader) and this role 2 (python3 reads). 23 are since 12-09, all from this
    piece's own work. 21 are prose: the builder 16 (its messages and commit texts, and its measure scripts and config
    copies written in heredocs), this role 4 (its verdict's texts) and mishmeret-architect 1 (its answer's text). One is
    mishmeret-architect's `ls -la ~/.CLAUDE.JSON`, the case-folding probe. One is the builder's
    `env HOME=<a scratch folder> claude mcp add ... -H`, a false refusal (NOTE 2).
- THE FILE TOOLS (the builder's tools.py, re-run on today's transcripts): Mishmeret Read 1,619, Edit 4,617, Write
  772; the first project Read 17,623, Edit 20,219, Write 6,085; pi read 210, edit 172, write 126. Refused: 0 in each.
  A count of my own over the same folders, every transcript file recursively, gives the same numbers, and no Grep or
  Glob call at all.
- `claude mcp`, re-measured in a scratch HOME with a dummy server added with `-H "Authorization: Bearer <dummy>"`: on
  Claude Code 2.1.346, `get` prints `Authorization: [REDACTED]`, `list` no header, `add` the header redacted. LOW 3
  below.
- R50: not run at this commit, for a reason. It adds no key to any config (`git diff --stat`: no
  `.claude/mishmeret.json`) and moves no pin, so a landing still runs main's pinned guard and config.py. The case R50
  guards (an older config.py meeting a config with the key) arises at the commit that lists the keys in a config,
  with its pin move: the operator's, on the reviewer's word. R50 is run there.

## Findings

**MEDIUM 1 - [script] lets the listed script run inside `( ... )` and `$( ... )`, and [sensitive]'s folder readers
the same.**
- The probe, a builder, through the hook's entry and `_runs`/`sensitive_refusal` called as check() calls them:
  `(cd tools; python3 spaceship_cli.py)`, `(python3 tools/spaceship_cli.py)`, `x=$(python3 tools/spaceship_cli.py)`
  and `echo "$(python3 tools/spaceship_cli.py)"` pass. The same run bare, in `{ ...; }`, after `if` or `do`, or before
  a pipe is refused. `(grep -r Bearer ~/.config)`, `x=$(grep -r Bearer ~/.config)`, `echo "$(rg Bearer ~/.config)"`
  and `(tar czf /tmp/x.tgz ~/.config)` pass; each is refused bare.
- Two causes, at 7cae678:
  - In `( ... )`, RUNS (role_guard.py:1613) and READS_UNDER (:1609) take the rest of the line as `[^;&|\n]*`, so the
    closing `)` stays on the last word. `_runs` gives `<the worktree>/tools/spaceship_cli.py)`, which names no file,
    and `~/.config)` names no folder.
  - In `$( ... )`, `_runs` finds no run at all (`[]` for `x=$(python3 tools/spaceship_cli.py)`).
  - The push rule reads both forms: `(git push origin main)` and `x=$(git push origin main)` are refused. GIT reads its
    words with WORD, which stops at `)` (:121-123).
- On the record (count.py, today's extracts): a Python script run inside `( )` or `$( )` in 334 of the first project's
  commands and 19 of Mishmeret's. One is the first project's operator's `echo "$r: $(python3
  .claude/board/board.py waiting-for $r)"`. It is an ordinary form.
- Seen if never fixed: a builder's `x=$(python3 tools/spaceship_cli.py read-traffic)` runs the token's script, which
  [script] exists to keep to the two operators.
- Main's guard reads the rest of a line the same way (R16). The handover rule lets `(rm ~/Downloads/f.txt)` and
  `x=$(rm ~/Downloads/f.txt)` through, and the in-place rule lets `(sed -i '' s/a/b/ <a tracked file>)` and its
  `$( )` form through; each is refused bare. The copy rule (CP, :1263) reads the same way and was not probed. Those
  rules are not this piece's. They are a piece of their own, which the reviewer orders. This piece's two rules are in
  this finding.
- The fix is the builder's. Either read the words as GIT does, or end the rest at the `)` that closes the `(` or `$(`
  the match began after. Then find the run inside `$( ... )`. Each form gets a case in tests/test_guard.py.

**MEDIUM 2 - a new test case carries the reviewer's surname into this public repository.**
- tests/test_guard.py at 7cae678, the fine list of the sensitive test: `"grep -rIl -e \"$HOME\" -e <surname> " + w`,
  copied from rule 45's false refusal on the record (a role's scan for the home folder and the surname). `git diff
  51f9dea 7cae678`'s added lines hold it once, and no other line or commit subject of the five commits holds a name.
- The lane check let it through. `.claude/lane_check.py:42-58` matches the roster's display name joined, its address,
  the home folder and the login. A surname alone is none of these.
- Seen if never fixed: the surname reaches main, and on the reviewer's push, the public repository.
- The fix: any placeholder word in its place; the case needs it only as a second `-e` argument. The lane check's gap
  (a surname alone) is in `.claude/`, the operator's lane (.claude/lanes.txt:3): the operator's to weigh, a piece of
  its own.

**LOW 1 - [sensitive] lets `"$HOME"/x`, `"${HOME}"/x` and `~/"x"` through, though the guard's own word reader reads
them whole (DON'T REINVENT THE WHEEL).**
- The probe: `cat "$HOME"/.claude.json`, `cat "${HOME}"/.config/girsa/spaceship.json` and `cat ~/".claude.json"`
  pass. `cat "$HOME/.claude.json"` and `cat $HOME/.claude.json` are refused.
- The cause: PATHISH (:1608) ends a token at every quote, so `"$HOME"` and `/.claude.json` are two tokens and neither
  names the file. The guard already has `_word` (:485): "A shell word as the shell reads it, its quotes taken off
  whatever their mix (`"$X"/sub`, ...)", and `_split` (:494). handover_refusal reads with `_split` (:1533) and refuses
  `rm "$HOME"/Downloads/f.txt` and `rm ~/"Downloads/f.txt"`, on main and on the build alike.
- On the record (count.py): the joined form is in 37 commands (the first project 35, Mishmeret 2). None of them names
  a listed path.
- Seen if never fixed: a role that quotes the home folder this way, as 37 commands on the record do, reads the token
  past [sensitive].
- The fix: read the shell's own words through `_split` and `_word` as well. The text scan stays, for an interpreter's
  text. Each form gets a case.

**LOW 2 - THE MUTATION THAT DID NOT FAIL: no test pins `guard.scripts` reaching the rule.**
- v1, `SCRIPTS = GUARD.get("scripts", {})` -> `SCRIPTS = {}` (role_guard.py:1606), is GREEN over test_guard.py,
  test_config.py and test_pi_role.py, and over the whole suite on an archive copy: 361 passed, and the 1 failure is
  the demo's "not a git repository", the copy's, as unmutated.
- The code is live and the tests are blind. Run through the hook's entry under a config listing the script, a
  builder's `python3 tools/spaceship_cli.py read-traffic` is refused by the build (rc 2, [script]) and let through by
  the mutant (rc 0).
- The tests call `script_refusal` with `scripts` passed in, and pin check()'s call by its source text (test_guard.py,
  "check() asks it of every command"). `guard.sensitive_paths` is pinned end to end (test_pi_role.py's new test, where
  v2 goes RED). `guard.scripts` is not.
- Seen if never fixed: a change that stops reading the key, such as a renamed key or a moved line, leaves [script] off
  in every project with every test green.
- The fix: one test that loads a config with `guard.scripts` and runs the hook, or check(), on a listed script's run,
  as test_pi_role.py does for `sensitive_paths`.

**LOW 3 - the `claude mcp get` measure does not hold on the Claude Code installed today.**
- Re-run in a scratch HOME, with a dummy server added with `-H "Authorization: Bearer <dummy>"`: on 2.1.346 (`claude
  --version`), `get` prints `Authorization: [REDACTED]`. The builder's file from 2.1.345 holds the header whole (its
  mcp-get.txt, read here).
- The words give the measure with no version: role_guard.py:1600 and docs/REFERENCE.md say "(it prints a server's
  headers, measured)", as do the plan's item 5 and the commit message.
- The plan's own rule (item 5) is "if it does not, the rule shrinks to `add --header` and the plan says so". Keeping
  `get` refused costs nothing on the record, since only girsa-operator ran it and it is that project's operator. A CLI
  older than 2.1.346 prints the header.
- Seen if never fixed: the reason given for refusing `get` is false for the CLI installed today.
- The fix: the words name both versions. Whether `get` stays refused is the builder's to say, in the plan.

**LOW 4 - `find ... | xargs <reader>` reads under a listed path past [sensitive], and the record holds the form
aimed at secrets.**
- The probe: `find ~/.config -type f | xargs cat` and `find ~/.config -name '*.json' -print0 | xargs -0 grep Bearer`
  pass. `find ... -exec cat {} +` is refused.
- On the record (count.py), 1 command: the first project's operator's `find ~ -maxdepth 3 ... -type f ... \( -name
  ".*" ... -o -name "*.json" ... \) -print | xargs grep -l "<an API key's prefixes>"`. It searches the home folder's
  dotfiles and JSON files for API keys, which reads `~/.claude.json`. Its `-l` prints names alone; without `-l`, grep
  prints each line holding a key.
- Seen if never fixed: the record's own search for keys, run without `-l`, prints the token in `~/.claude.json` past
  [sensitive].
- The fix: read a find whose root holds a listed path, piped to xargs with a reader, as `find -exec` is read. Or name
  the form in REFERENCE's "Not read".

**NOTE 1 - the refusal of a mention names no way round.** For a commit message or a Board text, the way is the text
in a file (`git commit -F`, `board.py send --text-file`). The refusal (`_sensitive_says`) says "no model reads or
writes it", which does not fit a mention.

**NOTE 2 - probed, no case on the record (R1).**
- `python3 -Wignore::DeprecationWarning tools/spaceship_cli.py` and `python3 -Xpycache_prefix=<a folder>
  tools/spaceship_cli.py` pass. `_py_script` (:1766) reads a joined short option holding a `c` as `-c`. No such
  command is on the record (count.py).
- `tar -C ~ -czf x.tgz work` is refused, since the home folder holds a listed path. It is a false refusal; rule 45
  counts any on the record.
- `env HOME=<a scratch folder> claude mcp add ... -H ...` is refused, though it writes the scratch HOME's file. It is
  the builder's own measure of item 5 on today's record. The rule is the operator's alone, so this costs the builder.

**NIT 1** - config.py:63: `"land": dict,` lost one space before its comment, out of the column the other fields keep.

**NIT 2** - README: the built keys are listed under "In progress" ("Not yet on main"), and "What it does" (the role
guard's bullet) does not name them.

**NIT 3** - the plan's head sorts `each`'s 61 as 53 reads and 8 prose. Read here row by row, it is 52 and 9: the demo
operator's second Board send, its relay to girsa-operator, names the token's file in its text (above).

## Asked "for your judgment": the 8 prose rows

Condition 3 masks prose "if more than a handful". On the first project's record, 9 prose rows by this sort (8 by the
plan's) of 214,911 commands, none since 12-09, is a handful. The builder's reading holds for this piece: no finder
here, A12's to write. Three things to know:
- Prose comes where roles work on the paths. Mishmeret's roles wrote 21 prose rows naming them in the three days
  since 12-09, all about this piece. Its 13,838 commands before held 8 such rows of any kind.
- The first project's own swap is such work: its commits, Board texts and plans about moving the token will name
  both paths. If it lists them at a pin without A12's finder, it meets this cost through the swap. The pin notice
  can say so. When it lists them is that project's and the reviewer's.
- For a mention, the way round is the text in a file: `git commit -F`, `board.py send --text-file`. The refusal says
  "no model reads or writes it" and does not name that way. NOTE 1.

## R54

Net lines: code +274 -11 (mishmeret/ and .claude/skills/), tests +160 -3 (`git diff --numstat 51f9dea 7cae678`).
The search of R5: the guard's `_word` and `_split` (role_guard.py:485, :494), which read a quoted shell word whole
and are what handover_refusal reads with (:1533). Not used for the shell's own words: LOW 1. `_within` (:1424, the
hand-over folder's test) is `_holds`'s reverse direction, so no second path. `os.path.samefile` compares st_dev and
st_ino as `sensitive_of` does, but cannot hold the targets' identities once for every token, so no second path.
`_check_in`'s reading of a python's words (:2118) finds a check, not a script's path, so no second path either.

**Verdict: NOT YET.** Two MEDIUMs: [script] misses the listed script run in `( ... )` and `$( ... )`, a form the
record holds 353 times for Python scripts (MEDIUM 1), and a test carries the reviewer's surname (MEDIUM 2). LOW 1-4
are the builder's to take or answer. The code round on them comes back here once. A notes-only answer to the LOWs and
NOTEs does not. The rest holds: the case refused as planned on the build and let through on main, the suite at 362,
the builder's 34 mutations RED, and rule 45 matching the builder's counts with no new let-through and no fault.
