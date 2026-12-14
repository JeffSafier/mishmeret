# The test audit's B round and C (builder-audit-c, 3d68631) - mishmeret-verifier

mishmeret-builder's message #409 (2026-12-14 14:35): check B's round (17e9010) and C (a1614d9, 3d68631) at the
final commit 3d68631c4dce, range d927c822..3d68631c, 7 commits. `git merge-base main 3d68631c4dce` gives d927c822;
main is at 33845cb, and `git diff --stat d927c822 main -- mishmeret/` is empty. Held by the CPU stop (#410-#414) and
the tmux restart, checked from 16:15 (the hooks' "Now:" line), on `git clone` copies in `<scratchpad>/`, each at
3d68631 by `git rev-parse HEAD`:
- c409/: the suite;
- c409m/: the mutations (read only);
- c409p/: the probes, and rule 45's scripts;
- c409f/: the fix suggested for MEDIUM 1, run before it is sent (R37).

Read: the diff 7e79be6..3d68631 (board.py, land.py, role_guard.py, README.md, docs/REFERENCE.md, the plan,
notes/test-audit/mutations.json, test_board.py, test_guard.py, test_readme_counts.py). Also the plan's items 9-10, "B
BUILT", "B's ROUND" and "C BUILT", and the design's table (#333.6) and condition 15. B's code outside the round's
diff was read at V172 and not read again.

THE CASE (R1): as at V172, it occurs, run in the suite. The round's findings are V172's, each fix run below.

VERDICT: NOT YET. One MEDIUM, in B's [land-role]. Apart from it, a HIGH older than B, put to the reviewer (Board #64).

## MEDIUM 1: [land-role] misses a quoted or escaped `--role`, so a builder's session can still type the verdict

The round finds `--role` in the mask (NIT 1's fix). The shell reads `"--role"`, `'--role'`, `--'role'`, `--ro\le`,
`\--role`, `"--role=X"`, `--role""=X` and `$'--role'` as `--role`. In the mask each is spaces, or keeps its quote or
backslash, so the rule finds none. At 7e79be6, B's split of the raw words read `"--role"` as a word unlike `--role`;
V172's sweep did not try these forms (R16, this role's miss).
- THE GUARD through its main(), as mishmeret-builder in its worktree, the live config, refusals on a scratch Board
  (p409-guard.py):
  - `env -u CLAUDE_CODE_AGENT -u MISHMERET_ROLE python3 .claude/board/board.py send "--role" mishmeret-verifier
    --to mishmeret-builder --text-file v.txt --verdict 'READY TO LAND' --head <sha>`: rc 0 at 3d68631 and at
    7e79be6. With a bare `--role`: rc 2, [land-role].
  - Each other form above, and an ask's `"--role"`: rc 0 at both. A variable (`R=--role; ... send $R X`): rc 0.
  - A line continuation before `--role` is refused: the mask makes it a space.
- BOARD.PY at 3d68631 takes it. The same send with `"--role"`, the role variables unset, on a scratch Board: rc 0,
  and a row with role mishmeret-verifier, verdict READY TO LAND and head 3d68631c.
- THE RECORD: 0 of 18,956 commands (Mishmeret) and 0 of 224,650 (the first project) send or ask with a quoted or
  escaped `--role` (c409-count.py, on rule 45's extracts of 16:17).
- IF NEVER FIXED: a builder's session types the READY TO LAND for its own code in one Bash command, with no
  interpreter. Condition 6's bar fails, as with V172's MEDIUM 1.
- THE FIX, RUN on c409f: read the segment's words as the shell gives them, with role_guard's own `_split` and
  `_expand`, a line continuation made a space first. Then read each `--role` or `--role=` word:

      words = [_expand(w, command[:m.start()]) for w in _split(command[m.start(2):m.end(2)].replace("\\\n", " "))]
      named = [w[len("--role="):] if w.startswith("--role=") else nxt
               for w, nxt in zip(words, words[1:] + [""]) if w == "--role" or w.startswith("--role=")]

  - Every form above is refused but `$'--role'`, since shlex does not read ANSI-C quoting. The variable is refused.
  - Every fine form passes: the own role bare, quoted or `='...'`; a text quoting `--role X`; `--text-file`;
    `--text "it's"`; a continuation with the own role.
  - tests/test_guard.py and tests/test_board.py: 117 passed, rc 0. NIT 1's quoted text stays one word, so its test
    holds. Row h5 would then need the new line.

## LOW 1: [role-variable] misses a quoted or escaped assignment, which the round's new sentence says it refuses

SETS_AGENT is searched in the mask, where a quoted word is spaces. Through main(), as mishmeret-builder:
- `env "MISHMERET_LANDING=abc" python3 x.py`, `export "MISHMERET_LANDING=abc"`,
  `env 'CLAUDE_CODE_AGENT=mishmeret-operator' python3 x.py` and `export MISHMERET_LANDING\=abc`: rc 0 at 3d68631,
  7e79be6 and d927c82.
- `env MISHMERET_LANDING=abc python3 x.py`, `declare -x MISHMERET_LANDING=abc` and `eval "MISHMERET_LANDING=abc"`:
  rc 2 at 3d68631 and 7e79be6.
- The record: 26 commands hold a quoted or escaped `NAME=` of the three names. Each was read: echo strings, grep
  patterns and probe case lists. None sets one.
- IF NEVER FIXED: README's Limits and REFERENCE.md's ref hook section, written in this round, say the names and the
  token "are refused in a command's words (`=`, `+=`)". These forms are a command's words. With HIGH 1's hidden git,
  `env "MISHMERET_LANDING=<sha>" git -C <main> merge --ff-only <sha>` passes the guard (rc 0). The hook takes a token
  from the environment, as test_a_scripts_token_passes_and_an_older_hook_keeps_its_rule pins for a script; this
  command was not run against the hook.
- The fix is the owner's: the words as the shell gives them, as in MEDIUM 1, or the sentence narrowed. Like V172's
  LOW 1, it is older than B for the role names.

## LOW 2: two mutation rows mutate nothing at the final commit, and b5's selection cannot see it

By the builder's runner (run.py and run_docs.py, copied unchanged), each row under the selection #409 names, at
3d68631:
- d2 ("--role=X not read") and e5 ("the token no role variable"): NOT FOUND ONCE (0). The round rewrote the lines
  they mutate (NIT 1's loop; `\+?=`).
- Written again on the new lines, under the same selection, both are RED. d2' fails
  test_the_role_guard_lets_a_role_land_through_land_py_only_as_itself on `board.py ask --role=ex-operator --question
  x`; e5' fails it on `MISHMERET_LANDING=ex-operator python3 tools/land.py land ex-operator code`.
- b5 ("a verdict to another project"): GREEN under `tests/test_board.py -k verdict_is_typed`. Over the whole file it
  is RED, in test_a_message_to_another_projects_role_goes_on_its_board_when_it_accepts_the_sender.
- IF NEVER FIXED: notes/test-audit/mutations.json, the record a later audit runs again, holds two rows that mutate
  nothing. #409's "every one RED here" cannot be run again as written.

## NIT 1: a comment joined onto BOARD_AS's line

role_guard.py:183 at 3d68631 ends `([^;&|\n]*)")   # item 7# config.ROLE_VARS, both names; ...`: the line break
before SETS_AGENT's comment is lost.

## NIT 2: the docs

- "The reference" in README.md lists docs/REFERENCE.md's sections. "How a change is checked" is not in it, nor is
  the older "The project's secrets and its gated scripts". The Limits paragraph links to the new section.
- Item 10 says the row "Narrow the suite" names the forged record. The paragraph under the table names it; the row
  does not.

## HIGH 1, older than B, for the reviewer: a quoted word after a wrapper hides the command from every rule

PREFIX (role_guard.py:120) lets an assignment, or a wrapper with its options, stand before git. A quoted word in
env's arguments (`env "X=1"`) is spaces in the mask: neither an assignment nor an option. So GIT does not match
there, and no rule reads the git after it.
- The same holds for tmux and pkill, which use the same PREFIX.
- It holds too for a quoted wrapper option (`nice "-n" 5`, `nohup "--"`), an escaped `=` (`env X\=1`), and env's
  `-S 'git push origin main'`.
- notes/PLAN-KNOWN-GAPS.md item 1 closed the quoted value and the quoted option argument (`X="a b" git`, `env X="a
  b" git`, `sudo -u "me" git`; tests/test_guard.py:384). These siblings were not in its sweep.

Measured:
- Through main(), as mishmeret-builder in its worktree (p409-wrap.py):
  - `git push origin main`: rc 2, [push]. `env "X=1" git push origin main`: rc 0. `env X="1" git push origin main`:
    rc 2.
  - Each at 3d68631, at main (d927c82's mishmeret/) and at Mishmeret's pin b330abc. At the first project's pin
    93798aa, under its own config, as girsa-builder.
  - rc 0 at each: `env 'X=1'`, `env X\=1`, `env "PATH=$PATH"`, `env -S '...'`, `nice "-n" 5` and `nohup "--"`
    before `git push origin main`.
  - rc 0 at each: `env "X=1" tmux kill-server`, `env "X=1" pkill tmux`, `env "X=1" git update-ref refs/heads/main
    <sha>`, and `env "MISHMERET_ROLE=mishmeret-operator" git -C ~/work/mishmeret merge --ff-only <sha>`.
- Through the live hook's shim (.claude/hooks/role_guard.py, pin b330abc), with a builder's event: `git push origin
  main` rc 2, [push]; `env "X=1" git push origin main` rc 0. No row reached the live Board.
- THE RECORD (R1): 0 of 18,956 and 0 of 224,650 commands put a quoted or escaped word, `-S` or a lone `-` among a
  wrapper's words before git, tmux, pkill, killall or wezterm (c409-count.py, through the guard's own mask). Its 4
  matches were read: each is `env -i HOME="$HOME" ...`, which PREFIX reads. Never typed.
- IF NEVER FIXED: any role's session can push to the remote with `env "X=1" git push origin main`; the guard lets it
  through, and nothing after it judges a push. And it can move main with `env "MISHMERET_ROLE=<the operator>" git -C
  <main> merge --ff-only <sha>` past the guard; the ref hook takes its role from the environment (not run here). B's
  "only land.py moves main" holds only once this is closed.
- Whether and when to build it is the reviewer's (R1: never typed): Board #64, http://127.0.0.1:8451/ (the open list).

## Checked and sound

- THE SUITE at 3d68631, as the builder's brief runs it: 380 passed, rc 0, in 333.66 s. Its 5 warnings are each
  test_shipped_skills's "re-read the shipped skill".
- THE ROUND'S FIXES of V172's findings:
  - MEDIUM 1: `--rol` and `--ro=` exit 2, in test_board's new rows; h1 and h2 RED.
  - MEDIUM 2: `--verbatim`, with the verdict test's indentation-only case; h3 RED.
  - LOW 1: `+=` refused for the three names; h4 RED. `printf -v` and `read` are named in README's Limits and
    REFERENCE.md.
  - NIT 1: a quoted text passes; h5 RED.
- THE MUTATIONS: 33 rows (b1-b5, c1-c9, d1-d4, e1-e6, f1-f2, g1-g2, h1-h5). 30 are RED under #409's selections, b5
  is RED over its whole file, and d2 and e5 are LOW 2.
- C:
  - The section's table is the design's (#333.6), with each control's function and tests.
    test_the_checks_table_names_functions_and_tests_that_exist passes; g1 and g2 RED.
  - The ini `-k` case in test_land_compares_the_gate_with_mains_test_by_test passes.
  - README's Limits names the forged role, the forged token and the forged record (item 10).

## Rule 45: main (33845cb; mishmeret/ as at d927c82) against 3d68631

The guard-measure skill's extract.py, decide.py and compare.py at 3d68631. Each side is a `git archive` of
mishmeret/. Both records were extracted again at 16:17, and both sides were run together.
- MISHMERET: 18,956 command-cwd-role triples from 111 transcripts.
  - As each command's own role: 48 newly refused, 0 newly let through, 0 faults. All 48 are [land-role] on
    board.py:
    - 34 are pi sessions as mishmeret-architect, 26 sends and 8 asks (V172 counted 33);
    - 12 are the rows of the session with no role sending as mishmeret-operator (V172);
    - 2 are probes, this role's as girsa-builder and the operator's as norm-operator.
  - As a fixed role: mishmeret-builder 523 and mishmeret-operator 371 newly refused, all [land-role]; 0 newly let
    through, 0 faults.
  - No newly refused command is a [role-variable].
- THE FIRST PROJECT: 224,650 triples from 1,376 transcripts. Not finished at 3d68631. The 3d68631 side was stopped at
  17:12, when the round came (#450). Rule 45 on the first project was run on the round instead (below).

Net code: the round, +15 -11 in mishmeret/*.py; B, its round and C together, +172 -24 (`git diff --numstat`).
R5's search:
- MEDIUM 1's fix uses role_guard's own `_split` and `_expand`.
- The table's test walks the trees for `def` lines. No helper lists the defined names: land.py:836's `ast` walk
  is check-conflict's `statements()`, and test_sessions.py:1188's walk finds `claude agents` calls.

# The round (#450) at 191fb9b62c12 (code 7f750f7) - checked once

The range 3d68631..191fb9b: 7f750f7 changes role_guard.py (+36 -9), tests/test_guard.py (+18 -3), README, the plan and
mutations.json; the rest are the builder's state. Every run is on clones at 191fb9b in the scratchpad (c450, c450m,
c450p, c450f), and every guard probe goes through main() under the live config as mishmeret-builder, with its refusals
kept on a scratch Board. The live Board had 3,219 rows before the probes and after them.

VERDICT: NOT YET. Each of V173's findings is fixed as #450 says, and its forms are refused. A new MEDIUM, older than the
round: B's [land-role] does not read board.py's path when it is quoted or held in a variable, and on the record
sessions write it in a variable.

## Fixed, each re-run

- MEDIUM 1: all ten of V173's forms are refused at 191fb9b, `"--role"` through `R=--role; ... $R`. The fine forms
  pass, including a continuation before `--role` and `--role='own'`. `$'--role'` is named in README's Limits.
- LOW 1: `env "T=x"`, `export "T=x"`, `env 'T=x'`, `export T\=x` and `env -u X "T=x"` are refused, and so are the
  `$(env "T=x" ...)` and `bash -c 'export "T=x"'` forms. `echo`, `grep`, `printf` and a heredoc's body pass.
- LOW 2: each of the 55 rows matches its file once at 191fb9b (a script over mutations.json). d2, d3, e5, h4, h5,
  i1, i2 and i3 are RED under `tests/test_guard.py -k land_through_land_py_only_as_itself`, and b5 is RED over the
  whole of tests/test_board.py ("DID NOT RAISE ValueError"). These used the builder's run.py on c450m.
- NIT 1: the comment is back on its own line. NIT 2: README lists both sections, and item 10 says "the paragraph
  under the table".
- The suite at 191fb9b (c450, the brief's command): 380 passed, 5 warnings, rc 0, 544.71 s under load.

## MEDIUM 1 (new, older than the round): [land-role] misses board.py's path when it is quoted or in a variable

BOARD_AS finds `board.py send|ask` in the mask. land.py's rule finds a quoted path because NAMES (role_guard.py:100)
holds `land.py`, so the mask gives a quoted `land.py` back. NAMES does not hold `board.py`. Through main(), as
mishmeret-builder, with the verdict `--verdict 'READY TO LAND' --head <sha>`:
- L1 `python3 ".claude/board/board.py" send --role mishmeret-verifier ...`: rc 0 at 191fb9b and at 3d68631.
- L5 `P=.claude/board/board.py; ... python3 $P send --role mishmeret-verifier ...`: rc 0 at both.
- The control (the path bare) and a quoted `land.py` (L8) are refused, rc 2.

THE CASE ON THE RECORD: in the gated commands of both records (below), `board.py` is followed by `send` or `ask` in
the shell's words, but BOARD_AS does not find it, in 17 commands. Eight of those are text: heredoc bodies, a sed
script, notes. The other 9 are real sends and asks, each with the path in a variable, `B=".claude/board/board.py";
python3 $B ask --role ...`. One is on Mishmeret's record, mishmeret-builder asking as itself on a scratch Board. Eight
are on the first project's: five name the session's own role. The other three are its operator asking as
girsa-builder, girsa-verifier and girsa-ui-steward, each on a scratch Board (`$S/boardtest`).
No literal quoted path is on either record. So sessions write the variable form, and the rule never reads it.

MY MISS: the rule came with B (7e79be6). V172 and V173 probed the option, not the path.

FIX, RUN ON A COPY (c450f): `"board.py"` added to NAMES. L1 and a single-quoted ask as mishmeret-operator are then
refused. A quoted path with the session's own role passes, and so do `echo "board.py send --role ..."` and
`grep -n 'board.py'`. tests/test_guard.py and tests/test_board.py: 117 passed, rc 0. That closes L1 only. L5 needs
the path read from the shell's words after `_expand`, the reading Board #64's piece gives PREFIX. Whether it is
built in this round or in that piece is the builder's call. If it waits, README's Limits names it.

## LOW 1: the new reader reads only a statement's first words

`_sets_agent` stops at the first word that is not an assignment, an option or one of DECLARES. So these pass at
191fb9b (rc 0), each with `"MISHMERET_LANDING=abc"`:
- a statement opened by `(` (R6), `{` (R7), `then` (R8), `!` (R9) or `do` (R15);
- a line continuation before it (R1), which the round turns into a space for board.py's words but not here;
- an option of env that takes an argument: `env -P /usr/bin` (R2), and GNU's `-C dir` (R3);
- a bare name before it: `export A "T=x"` (R4), `declare -x A "T=x"` (R5).

The same forms unquoted are refused by SETS_AGENT, which reads the whole mask (U1, U2). README's new sentence says the
quoted forms are refused except after a wrapper or in a `$'...'` word. None of these is a wrapper. `(` is
BASE_BOUNDARY's, and `{`, `then`, `!` and `do` are KEYWORDS (role_guard.py:85-86). `time env "T=x"` (R10) also passes,
but `time` is in NAMES with the wrappers, so Limits covers it. On the record: 0. Every command `_sets_agent` names is also one
SETS_AGENT finds (the gate below). FIX IN KIND, not run: skip BASE_BOUNDARY's `(` and the KEYWORDS before the first word, make a
continuation a space as BOARD_AS does, let DECLARES' words run to the statement's end, and skip the argument of
env's `-P`, `-S`, `-C`, `-L` and `-U`. Or put it in Board #64's piece, with README's sentence saying what is read.

## LOW 2: three of the new branches have no test that fails without them

This role's own mutations on c450m, under the same selection: j3 (DECLARES cut to `env`) and j4 (env's `-u` name not
skipped) are RED. Three are GREEN:
- j1, `w.startswith("-")` taken out: `env -i "T=x"` and `declare -x "T=x"` are refused at 191fb9b, and no test has
  them.
- j2, the assignment skip taken out: `env A=1 "T=x" python3 x.py` is refused, and no test has it.
- j5, `.replace("\\\n", " ")` taken out of board.py's words: the test's continuation comes before `--role`, which
  reads the same either way. `send --role \<newline> mishmeret-builder` (own role) passes at 191fb9b, and would be
  refused without the replace. No test has it.

## NOTE 1: the verb, a split name and land.py, older than the test audit

The mask hides these from both rules at 191fb9b, and from land.py's at main:
- a quoted verb: `board.py "send"` (L2), `land.py "land"` (K1);
- a name split by quotes: `boa""rd.py` (L3), `se''nd` (L4), `la""nd.py` (K2), `l''and` (K3);
- land.py's path in a variable: `$P` (K4), `"$P"` (K5).

Each is rc 0, the bare form rc 2. They have Board #64's cause: a rule finds its command in the mask, not in the shell's
words. They belong to that piece, with its table of equivalent forms
(notes/reviews/lessons-2026-12-13-14.md, item 1).

## Rule 45 on the round, by a gate

Every guard change from main (33845cb's mishmeret/, as at d927c82) to 191fb9b is SETS_AGENT (now with
MISHMERET_LANDING and `+=`), `_sets_agent` and BOARD_AS. config.py's change is the optional key `land.verdict`. A
decision can differ only where one of them reaches, so r45-gate.py ran 191fb9b's code over every command of both
records. It kept each command that SETS_AGENT or BOARD_AS finds in the mask, or that `_sets_agent` names a variable in,
or whose text holds a role variable's name or `board.py`. It ran `_sets_agent` on every command, the one new code
every command reaches: 0 faults in 18,956 + 224,650 commands. Kept: Mishmeret 4,252, the first project 38,882. Every
command `_sets_agent` names is also SETS_AGENT's (9 on each record).

decide.py and compare.py from 191fb9b's guard-measure, as each command's own role and as a fixed builder and operator:
- MISHMERET, 3d68631 against 191fb9b: 0 newly refused, 0 newly let through, 0 faults, each way. Main against 191fb9b:
  48 (each), 523 (mishmeret-builder) and 371 (mishmeret-operator) newly refused, 0 let through, 0 faults, all
  [land-role] (r45-classify.py). These equal main against 3d68631 over the whole record (above), so the gate dropped
  none.
- THE FIRST PROJECT, main against 191fb9b (its config through decide_girsa.py, the retired "mean" read as 7200):
  As each command's own role: 4 newly refused, 0 let through, 0 faults, all [land-role] asks.
  - Two are tests on a scratch Board, which the rule refuses as it would a live one: girsa-operator as
    girsa-ui-steward (`GIRSA_BOARD_DIR=$S/boardtest`), and girsa-ui-steward as girsa-builder (`$B/dir`).
  - One is false: girsa-operator's Python patch of board.py, fed to `venv/bin/python -` through a heredoc. The guard
    reads that body as commands, so board.py's usage text in a Python string was read as an ask.
  - One is a session with no role asking as girsa-operator, the kind Mishmeret's 12 are.
  As a fixed role: girsa-builder 6,478 and girsa-operator 6,664 newly refused, all [land-role], 0 let through, 0
  faults.
  Built for B's [land-role] (#409, #60 B). The two scratch-Board tests and the patch script are for the builder to
  weigh before the first project's pin moves; none is the round's.

The full replays at 3d68631 on the first project were stopped (17:12), and so were main's (17:14), for this gate. The
CPU rule: three niced workers at a time, at idle 67.6%.

# The round (#471) at 5637260 - checked once

The range 191fb9b..5637260 holds one commit. role_guard.py adds `"board.py"` to NAMES. tests/test_guard.py gains the
quoted path, both refused, and LOW 2's four forms. mutations.json gains k1-k4. README's Limits sentence is
rewritten. The variable path (MEDIUM 1's other half), LOW 1 and NOTE 1 go to Board #64's piece, and README names each.
Every run is on clones at 5637260 (c471, c471m). Every probe goes through main() as mishmeret-builder, with refusals on
a scratch Board. The live Board had 3,298 rows before the probes and after them.

VERDICT: READY TO LAND at 5637260.

- MEDIUM 1's quoted path: `python3 ".claude/board/board.py" send --role mishmeret-verifier` and a single-quoted ask as
  mishmeret-operator are refused at 5637260 (rc 2 [land-role]) and passed at 191fb9b. These pass at 5637260: the
  session's own role with a quoted path, `echo "board.py send --role ..."`, `grep -n 'board.py'`, `cat` of the quoted
  path, and `git log -- ".claude/board/board.py"`.
- README's sentence matches the probes: the variable path, a quoted verb, `export A "T=x"` and `( env "T=x" ... )`
  pass, as it names them. `env -i "T=x"` and `env A=1 "T=x"` are refused.
- LOW 2: the rows are in the test, and the `--role \<newline>` own-role form passes. The 12 rows d2, d3, e5, h4, h5,
  i1-i3 and k1-k4 are all RED under `tests/test_guard.py -q -k land_through_land_py_only_as_itself`, by run.py on
  c471m. All 59 rows match their files once.
- Rule 45: NAMES gives back only a quoted `board.py`, so no command without that text has a new mask. Mishmeret's
  gated 4,252 (a superset), from 191fb9b's decisions to 5637260's: 0 newly refused, 0 let through, 0 faults, as each
  role and as a fixed mishmeret-builder and mishmeret-operator.
- NOT RUN here, in low resource mode (#467, on since 18:10): the whole suite (the builder's 380 passed at 18:08; the
  landing's gate runs it).
- Run once low resource mode was off (#475, 18:30): the first project. Of its gated 38,882, 90 hold a quoted or escaped
  `board.py` word that NAME_WORD gives back (r45-471g.py); Mishmeret's 4,252 hold 42. Those 90, from 191fb9b's
  decisions to 5637260's through decide_girsa.py: 0 newly refused, 0 let through, 0 faults, as each role and as a
  fixed girsa-builder and girsa-operator.

NOTE 1, for Board #64's piece: a quoted path with a variable in it, `python3 "$HOME/work/mishmeret/.claude/board/board.py"
send --role mishmeret-verifier ...`, passes at 5637260. NAME_WORD allows only `[\w.~/-]` inside the quotes. land.py's
same form passes at main. It is the variable path's kind. README's "held in a variable" could say "or with a variable
in it" when that piece lands. On the records: 0 (V175's count of hidden sends found none of this form).

NOTE 2, the builder's question: the first project's false refusal (a Python script fed to `python -` through a
heredoc, whose board.py usage text reads as an ask) does not hold this landing. It fails closed, with its reason. It is
1 of 224,650 commands on that record, and a session can write the script to a file instead. It is B's, and it fits
Board #64's piece, which reads commands as the shell does.
