# The wrapper hole (Board #64 A)

## The case

mishmeret-verifier's HIGH 1 (notes/reviews/test-audit-round-b-c-2026-12-14.md in its worktree, #448; Board #64, the
reviewer's A, "Next, after the test audit"): a quoted or escaped word among a wrapper's words stops PREFIX
(role_guard.py), so GIT, TMUX_KILL, PKILL and every rule on them never read the command. `env "X=1" git push origin
main` passes. So do a forged role's move of main and a tmux kill-server.

THE MASK keeps a quote's two quote characters and blanks what is between them. `env "X=1" git` reads `env "   " git`,
and PREFIX takes `"   "` as neither an assignment nor an option. NAMES gives a quoted name back (`"git"`, `\tmux`),
but only for the names it lists, and the wrappers other than env, time, command, exec, nice, sudo and xargs are not
listed.

THE HOLE ON MAIN (3297dfd), probed as a builder in its worktree (guard-measure's probe.py, every Bash rule, placeholder
paths; .../248617224598/scratchpad/wh/cases.json):
- Refused: `git push origin main`; `timeout "60" git push` (a quoted duration is a WORD).
- Let through, each before `git push origin main`: `env "X=1"`, `env 'X=1'`, `env X\=1`, `env "PATH=$PATH"`,
  `nice "-n" 5`, `nohup "--"`, `sudo "-u" me`, `"nohup"`, `\nohup`, `'stdbuf' -oL`, `X=1 "Y=2"`, `"X=1"`,
  `nohup env "X=1"`; and `env -S '<git push>'`, `env -S"<git push>"`, `env --split-string="<git push>"`.
- Let through: `env "X=1" tmux kill-server`, `env "X=1" "tmux" kill-server`, `env "X=1" pkill tmux`, `env "X=1" git
  update-ref refs/heads/main <sha>`, `env "X=1" cp -R <worktree> <copy>`.
- Refused since the test audit's B: `env "MISHMERET_ROLE=<the operator>" git -C <main> merge ...` ([role-variable]).
- Correct to let through, and kept so: `"X=1" git push` and `X=1 "Y=2" git push` run a command named `X=1` or `Y=2`
  (bash takes a quoted assignment as one only in env's, export's or declare's words); `env "X=1" "git push origin
  main"` runs a command of that name; `timeout 60 -- git push` runs `--` (on this machine: `timeout: exec(--)`, exit
  127). flock and chrt are not installed here: their `--` not measured.

THE RECORD (the verifier's R1, c409-count.py through the guard's own mask): 0 of 18,956 Mishmeret commands and 0 of
224,650 of the first project's put a quoted or escaped word, `-S` or a lone `-` among a wrapper's words before git,
tmux, pkill, killall or wezterm. Never typed. The reviewer chose to build it (Board #64 A).

THE FORMS MOVED HERE from the test audit (V179 NOTES 1-2, #453 LOW 1 and NOTE 1; README's Limits names each), each
let through on main (.../wh/c4.json):
- board.py's path in a variable (`P=<board.py>; python3 $P send --role <other>`) or with one in it (`python3
  "$HOME/.../board.py" send ...`); a quoted verb (`board.py "send"`); a name split by quotes (`boa""rd.py`, `se''nd`).
  The same for land.py's verbs.
- A role variable set quoted after a group or keyword (`( env "T=x" ...)`, `{ `, `!`, `do`), after a continuation,
  after env's option arguments (`env -P <dir> "T=x"`), or after a declare's name (`export A "T=x"`).
- The first project's [land-role] refusals on a scratch Board, three of its four new ones at the audit's B: an ask as
  another role with `<PROJECT>_BOARD_DIR=$S/boardtest` set in the same command. The verifier read one as a heredoc's
  Python text read as an ask; it is not: the body is masked, and the ask is the command's next line, a real one on a
  scratch Board (`venv/bin/python - <<'EOF' ... EOF` then `python3 -m py_compile ...; export
  GIRSA_BOARD_DIR=$S/boardtest; python3 .claude/board/board.py ask --role <another role> ...`).

## The design

1. THE MASK GIVES BACK A QUOTED OR ESCAPED WORD AS THE SHELL READS IT - one pass at mask()'s end over WORD_AT's words
   (V NOTE 2), replacing NAME_WORD's pass. A word standing in command text and holding a quote, a backslash or `$'`
   is read to its shell value (`$'...'` decoded as bash does, then shlex: V MEDIUM 2(b)); when that value is one word:
   - a NAME, by its last part (`g"it"`, `/usr/bin/g"it"`, `gi''t`, `g\it`, `tm"ux"`, `no"hup"`; V MEDIUM 2(a)): the
     value, padded with spaces to the word's length;
   - an assignment: `_=` padded (PREFIX needs no name, and SETS_AGENT must not read a text's
     `"CLAUDE_CODE_AGENT=..."`: the prototype gave back the name and rule 45 found 8 false refusals, each an echo or
     grep of a role variable's text);
   - an option: the whole value, its `=value` kept (V MEDIUM 1: `git "--work-tree=<main>" reset --hard` must stay
     [git-alias]'s), a blank or `;&|()<>` in the value given as `_` (no path in a project's trees holds one).
   A word holding `$(` or a backtick is left as the mask has it (its command stays readable). The value never outgrows
   the word: quotes and escapes only shorten it, and `$'\x41'`'s decoding too.
   COST, NAMED (condition 4): `"X=1" git push` and `X=1 "Y=2" git push`, which run a command named `X=1` or `Y=2`
   (exit 127), are refused: a position-blind mask cannot tell them from env's words.
2. NAMES GAINS THE WRAPPERS: WRAP_NAMES, timeout, gtimeout, chrt, flock and script, so `"nohup" git push`, `\nohup`
   and `'stdbuf'` are read as the wrapper the shell runs.
3. ENV'S WORDS, BY THE WORD READER (condition 2):
   a. Its split string is a command (V LOW 1): `-S` or `--split-string` in any form - after options with an argument
      (`-u X -S ...`, `-C <dir> -S ...`), in a cluster (`-iS ...`), attached (`-S<cmd>`, `--split-string=<cmd>`),
      quoted whole (`"-S<cmd>"`) or escaped (`-S git\ push\ origin\ main`) - its value read as `bash -c`'s argument.
   b. Its `-C <dir>` / `--chdir[=]<dir>` is a cd for the command after it (V MEDIUM 3, older than the plan: `env -C
      <main> git reset --hard` passes on main, `cd <main> && git reset --hard` is refused; this machine's env has -C).
      Taken here: the same class, a wrapper's word hiding what runs where. `_git_trees` and `_dir_before` read it as
      they read a cd.
   NIT 1 (`tmux "-Lx" kill-server` refused on the prototype, `-Lx` unquoted not): read at the build; it fails closed.
4. THE MOVED FORMS, read on a statement's words as the shell gives them (`_split`, `_expand`) - Q1:
   a. [land-role] and land.py's rules find board.py or land.py as a word whose expanded value's last part is the
      name, and its verb as the next word, quoted or not. Not read: a variable the command does not set (its value
      is the guard's own environment, as today). `$'...'` is decoded, as in item 1.
   b. `_sets_agent` skips a statement's leading `(`, `{`, `!` and keywords; reads a continuation as a space; takes
      env's argument options (`-u`, `--unset`, `-P`, `-C`, `--chdir`, `-S`); and reads every word after export,
      declare, typeset, local or readonly to the statement's end.
   c. A scratch Board's send or ask as another role stays refused (Q2).
5. The docs: README's Limits sentence shrinks to what stays unread; the reference's guard section names the give-back.

## Asked and answered (mishmeret-architect, #499; notes/design/wrapper-hole-2026-12-14.md, 11da89a)

- Q1, item 4 in this piece: AGREED. Condition 2: one word reader, called by `_sets_agent`, 4a's finding of board.py
  and land.py, and BOARD_AS's arguments.
- Q2, a scratch Board's send or ask as another role: KEEP REFUSING (4c dropped). While condition 1 is open a send as
  the verifier to a scratch Board is a verdict land.py reads; the first project's variable is its own shim's name.
  Its 3 tests run as their own role or in the suite. An exemption, if the reviewer wants one, comes after 1, reads
  MISHMERET_BOARD_DIR alone and resolves the folder as a file.
- Q3, item 1's cost: AGREED. Condition 4: the two refused forms are named in README's Limits and the reference. The
  give-back meets Board #64's "as the shell gives them" for every form that runs: a form it refuses that the shell
  does not read as env's operand runs a command named `X=1` (exit 127).
- FOUND by the architect, condition 1 (item 6 below): land.py's verdict and hold can be read from another Board.
- Condition 3: PREFIX's comment lists the rules that compile it (GIT, CP, HANDOVER_PROG, INTERPRETER, READS_UNDER,
  CLAUDE_MCP, RUNS, TMUX_KILL, PKILL, WEZ_KILL, TMUX_SCRIPT) and those that read through the word reader; a test fails
  when a rule compiles PREFIX and is not listed.

6. LAND.PY ON ANOTHER BOARD (condition 1): `MISHMERET_BOARD_DIR=<a scratch folder> python3 .claude/land.py land
   <role> code` passes the guard, and land.py's verdict_refusal reads `board_py.messages()` from that folder
   (config.load applies MISHMERET_<FIELD> over every str field), as does its hold. A printf writes a READY TO LAND row
   there. Refused: land.py land or commit in the project's own trees (the main clone, a role's worktree) while the
   command sets MISHMERET_BOARD_DIR or another MISHMERET_<FIELD> land.py judges by, the list taken from config.FIELDS
   with a test. A copy keeps it. On the record (the architect's count): 12 commands set a BOARD_DIR and name land.py
   land or commit; 11 cd into a scratch copy first, 1 is heredoc text; none in a project's tree.

## The review (mishmeret-verifier, #501: READY ONCE REVISED on 0afb361; notes/reviews/wrapper-hole-2026-12-14.md)

- MEDIUM 1, an option's value blanked: item 1 gives back the whole option. MEDIUM 2, a split name and `$'...'`: item
  1's one pass. MEDIUM 3, `env -C`: item 3b, in this piece. LOW 1, -S's forms: item 3a. NOTE 1: the case's
  correction agreed. NOTE 2: item 1 is one pass over WORD_AT's words, NAME_WORD's pass with it. NIT 1: item 3's note.
- Q1-Q3 as the architect answered. The probes: the verifier's <scratchpad>/wh/ (sib.json, sib2.json, arch1.json),
  each a row of the build's tests.

## Measure

- probe.py on each form above, main against the build: every hole form refused, every kept form as written.
- THE PROTOTYPE'S RUN (items 1-3, .../248617224598/scratchpad/wh/proto): probe.py on cases.json, 25 of 27 refused -
  each hole form; let through, as kept: `timeout 60 "--" git push` and `env "X=1" "git push origin main"`. Rule 45,
  guard-measure's decide.py and compare.py, as each command's own role, main 3297dfd against the prototype, the
  extracts of 12-14 12:24: Mishmeret 18,574 judged - 0 newly refused, 0 newly let through, 0 faults; the first
  project 223,365 judged (its config of 12:23) - 0, 0, 0. The prototype's first form (the name given back) had 8
  newly refused on Mishmeret's, all false (item 1).
- The build: each item's rows in tests/test_guard.py, each shown red with its rule taken out (mutation rows); rule 45
  as each role on both records.

## The build (#504 READY on 81bf414)

BUILT on builder-wrapper-hole:
- Item 1, `_give_back`, one pass over WORD_AT's words at mask()'s end (NAME_WORD's pass gone): in place where taking
  the quotes out leaves the one word (so `_git_trees` reads an option's value at the same offsets: #501 MEDIUM 1),
  else the value padded; a word whose head the mask already shows (`GIT_DIR="..."`, `--x="..."`) left as it was (the
  first build moved its value and `GIT_DIR="<main>/.git" git reset --hard` passed - test_a_quoted_word_... caught
  it); a role variable's name as underscores. `$'...'` decoded (`_ansi`, quoted for shlex: #504 LOW 2).
- FOUND: NAMES is bound again at the file tools' kinds (`NAMES, CONTENT = "names", "content"`), so a run-time read
  of NAMES is a string; NAME_WORD had compiled the tuple at import. The give-back reads RUN_NAMES.
- "land.py" and "board.py" out of NAMES: no pattern reads either over the mask now (`_calls` finds them by the word);
  the audit's k1 row went with them.
- Item 3, `_wrapped`: each env or sudo found inside PREFIX's own match of a statement's lead, so a wrapper before it
  with its option arguments is stepped over as every rule steps over it (a hand-written skip let `nice -n 5 env -C
  <main> git reset --hard` through; the probe found it); its split string, or its command behind a cd to each -C/-D
  folder, judged through shell_c as `bash -c`'s argument is.
- Item 4, `_statements` (the word reader), `_sets` (`_sets_agent` its role-variable form), `_calls`; item 6,
  [land-board] with LAND_FIELDS from config.FIELDS; condition 3, PREFIX_READERS and its test.
- Kept let through, each run by no shell as written: `git -C<path>` (git: "unknown option", rc 129), `timeout 60 --
  git` (exit 127), `env "X=1" "git push origin main"`.

MEASURED:
- Tests: test_a_quoted_word_among_a_wrappers_words_hides_nothing (its rows by tag), test_prefix_readers_lists_every_
  pattern_that_compiles_prefix; tests/test_guard.py, test_guard_measure.py and test_readme_counts.py 83 passed.
- Mutations: notes/test-audit/mutations.json, every row on role_guard.py (35: the audit's d-k rows moved onto the new
  code, l1-l22 this piece's), under `-k "wrappers_words or quoted_word_before_git or land_through_land_py_only_as_
  itself or prefix_readers"`: all RED, each on its own row (i3 and l16 narrowed until so; the dead blank-line check
  that left i3 GREEN removed).
- Probes, the build (.../248617224598/scratchpad/wh/b-*.out): cases 25 of 27, c4 14 of 14, the verifier's sib 26 of
  29, sib2 11 of 16, sib3 3 of 3, arch1 2 of 2, wt 4 of 5 refused; each let through is a fine form or one the shell
  does not run.
- RULE 45, as each command's own role, main 3297dfd against the build, the extracts of 12-14 12:24: Mishmeret 18,574
  judged - 0 newly refused, 0 let through, 0 faults. The first project 223,365 - 3 newly refused, 0 let through, 0
  faults: each girsa-operator asking as another role on a scratch Board (`export <PROJECT>_BOARD_DIR=$S/...`) with
  board.py's path in a variable (`B=".claude/board/board.py"; python3 $B ask`, `P="python3 <board.py>"; $P ask`) -
  item 4a reads that path, and Q2 keeps that kind refused. Not run: the fixed-role passes (builder, operator).

## The round (mishmeret-verifier's #517: NOT YET at 31f9b3d)

FIXED:
- HIGH 1, a quoted wrapper at a statement's start: the give-back blanks a word's quotes, LEAD's last `\s*` stepped over
  the opening one, and shlex read from there with the closing one open. `_segments` (the word reader, now one split
  that `_statements`, `_wrapped`, `_sets` and `_calls` share) and `_leads` step back over a blanked quote or backslash.
  And `nohup "env" "MISHMERET_ROLE=x"` (let through on main as well): `_sets` reads env's assignments where PREFIX finds
  env, after another wrapper too (`_leads`).
- MEDIUM 1: refusal() passes the LAND_FIELDS a command sets (`_set_words`) into each `bash -c`, `eval` or script it
  judges (`inherited`); [land-board] reads them with its own. `X=<a Board> env -C <tree> python3 land.py` is judged so.
- MEDIUM 2: LAND_FIELDS holds MISHMERET_CONFIG; one naming the tree's own config (`$PWD/.claude/mishmeret.json`, the
  operator's 4 commands on the record) is let through (`_land_moved`).
- MEDIUM 3: `_calls` reads the command's assignments once (each statement's by bisect, `_expand`'s `assigned`), and
  expands only a word that ends in the name or in a variable. agents.sh under `bash <script>` as the operator, median
  of three (.../248617224598/scratchpad/wh/time-*.out): 429 lines main 0.07 s, round 0.17 s; 1,716 lines 0.35 s and
  1.30 s (31f9b3d: 8.08 s on this machine).
- NIT 1: one split (`_segments`), cached per command.
- NOTE 1 (MISHMERET_TREE, MISHMERET_DIR) left: not this piece's.

MEASURED: each form of #517 a row of the test (`"env" -C "/work/book" git status` among the fine ones); the probes on
the verifier's files (.../248617224598/scratchpad/wh/r-*.out): e1 31 of 37, e2 10 of 11, e3 10 of 12, l1 16 of 20
refused, each let through fine (the session's own role, a copy, `gate`, `git status`) or NOTE 1's; the earlier files
as at 31f9b3d. Mutations: m1-m6 added, d3 h5 i1 k4 l15 l17 l22 moved; all 41 role_guard rows RED (40 under `-k
"quoted_word_among or prefix_readers or role_variable or board or land"`, l7 under the build's selection, whose
quoted_word_before_git holds its case). Rule 45, as each command's own role, main 3297dfd's decisions against the
round's, the 12-14 extracts: Mishmeret 18,574 judged - 0 newly refused, 0 let through, 0 faults.

## Past the round (mishmeret-verifier's #530: NOT YET at 001aafa; the second check the operator's to weigh, #536)

- HIGH 1, a regression the build already held: a board.py or land.py call inside `"$(...)"` or backticks was not
  found - shlex read `"$(` to the next quote as one word - so [land-role] and [role-variable] missed a verdict sent as
  another role there (main found it by LAND over the mask, which shows such a body as commands). `_joined`: a `$(`,
  its `)` and a backtick seen in the mask are separators for the word reader, so a substitution's body is a statement
  of its own; `$((` is arithmetic. [land-board] reaches inside one too (not on main).
- LOW 3, the same cause: a quoted argument inside `"$(...)"` read as a command (4 rows of girsa-verifier's probe
  scripts): now one word, let through as on main.
- LOW 2: `$B.py`, `${N}.py` expanded again (`_calls`' filter: a variable in the word's last part).
- LOW 1 left: .mishmeret/config.json is config.path()'s first choice (config.py:187-188), so it stays the tree's own;
  $PWD read as land.py's folder, where bash reads it at the assignment - a `cd` between is not followed.
- NOTE 1 left (a verb in a variable): older than the piece.

MEASURED: the verifier's e5-e7 (.../248617224598/scratchpad/wh/r-e5..e7.out) against its main decisions: every
command main refuses is refused; e6's land-board forms inside a substitution newly refused; e5's probe-script rows
let through as on main. Rows in the test by tag (land-role, role-variable, land-board, the fine). Mutations n1-n3
added, k4 moved: all 44 role_guard rows RED under one selection. Rule 45 on the verifier's extracts and its main
decisions, as each role: Mishmeret 20,626 - 0 newly refused, 2 let through (its V187 probes), 0 faults.

## The second check (mishmeret-verifier's #539: NOT YET at 32dc9f1; to the operator, #543)

- HIGH 1, from 32dc9f1's own split: a `$(` inside a quoted word cut the statement there, its quote unpaired, so every
  word kept its quotes - `env "MISHMERET_LANDING=1" python3 x.py "$(echo a)"`, and a READY TO LAND sent as another
  role with board.py's path written `"$(git rev-parse --show-toplevel)/..."`, let through; main refuses them.
- FIXED as the verifier described it: `_substitutions` finds each `$(...)` (counting the `(` inside) and backtick
  pair in the mask; `_segments` reads each body as statements of their own, and the text around it with each
  substitution in it as one run of `_` in both the text and the mask, its quotes whole. `_leads` reads the same.
- MEASURED: the verifier's e1-e10 and l1 against its main decisions (.../248617224598/scratchpad/wh/f-*.out): 0
  commands main refuses let through, 0 faults; each newly refused form intended (land-board's reach, LOW 2, the
  land-role path forms). agents.sh x4 (1,716 lines) 2.13 s under load (37% idle; time-fix.out). The test's rows for
  #539's forms; n4 added, h5 i1 k4 l22 m1 m2 n1 n2 moved: all 45 role_guard rows RED (mrun/r5.out). Rule 45 on the
  verifier's extracts and main decisions, each role: Mishmeret 20,626 - 0 newly refused, 2 let through (its V187
  probes), 0 faults (wh/mf-cmp.out); the first project's 228,200 - 3 newly refused (Q2's three: girsa-operator
  asking as another role on a scratch Board, board.py's path in a variable), 0 let through, 0 faults (wh/gf-cmp.out;
  LOW 3's four rows, refused on 001aafa, let through again as on main).

## The reading rule (Board #74 A: written first, mishmeret-architect checks it; then a generated grid)

Three checks found three HIGHs in one place: how the guard splits a command into statements and words where quotes,
`$(...)` and backticks mix. This is that rule, as the held fix reads (its first draft at f6ade8e: `_substitutions`,
`_segments`, `_leads`). Each step names what bash does and where the guard differs.

R1. THE MASK (`mask`, as on main). A quote's inside and a heredoc's body (but one a shell reads as its script) become
    spaces, the quote characters kept; a comment to its line's end; a backslash's next character. Inside `"..."` a
    `$(...)` or a backtick pair stays text: its body is commands, as bash runs it; `$((` is arithmetic and stays
    blank. Inside `'...'` nothing is a substitution. Same length as the text, so a span of one is a span of the other.
R2. THE GIVE-BACK (`_give_back`, the build's item 1). A quoted or escaped word that is a NAME, an assignment or an
    option is given back in the mask as bash reads it; a word holding `$(` or a backtick is left as R1 has it.
R3. THE SUBSTITUTIONS (`_substitutions`), read in the mask alone, so a `$(` the mask blanked is no substitution: a `$(`
    to its own `)`, the `(` and `)` inside counted, `$((` skipped; a backtick to the next. Nested ones are found each.
R4. THE REGIONS: the whole command, and each substitution's body. In each region every substitution inside it becomes
    one run of `_` in both the text and the mask: one word in the statement around it, its quotes whole
    (`"$(echo a)"` is `"________"`, a quoted word, not a cut). Its body is a region of its own (R5-R7 again).
R5. THE STATEMENTS of a region: the runs between `;`, `&`, `|` and a newline the region's mask shows. A
    continuation (`\` newline) is two spaces first. A `(`, `{`, `!` and `if then else elif do while until` before the
    first word are LEAD, not a word.
R6. THE FIRST WORD starts after LEAD, stepped back over a quote or a backslash the give-back blanked (#517 HIGH 1).
R7. THE WORDS: shlex on the region's text from the first word to the statement's end, `$'...'` decoded first where its
    `$` stands in command text; where shlex finds a quote open, split at spaces. Not expanded: each reader expands
    what it reads (`_expand`, the assignments before it).
R8. THE READERS: `_statements` (R5-R7's words), `_leads` (PREFIX's match over the statement's mask: env's and sudo's
    options, assignments, -C, -S), `_set_words`, `_calls`, `_wrapped`. PREFIX's own readers (GIT and kin) read the
    whole command's mask as on main.

WHERE BASH READS OTHERWISE, each kept to a known side (the grid shows it):
- A process substitution `<(...)`, `>(...)` is not R3's: its `;` splits the statement (R5), so its body reads as
  statements, and the words around it as broken ones. Fails toward reading more as commands.
- A subshell or group's `)` or `}` stays in the last word (`(cd x; git push)`: `push)`): a word read for a NAME
  (`_calls`' basename) still ends in `)`. Read from the code, not measured: the grid counts it.
- An escaped backtick inside backticks is blanked (R1), so a nested backtick substitution is no region of its own;
  a `case` arm's `)` inside `$(...)` ends the substitution early (R3 counts only `(`). From the code, as above.
- `${X:-a b}` with a space or a quote inside reads as two words.
- `<<<` a here-string's word is not a command (bash's neither), but `bash <<< '...'` is (SHELL_C, as on main).

THE GRID, generated and judged by bash itself: a script writes every command of the product below and runs each under
`bash -c` in a scratch folder whose PATH starts with stubs (`python3`, `sudo`, `doas`) that record their words and
CLAUDE_CODE_AGENT, MISHMERET_ROLE, MISHMERET_LANDING and the MISHMERET_<field> values they were given. A command is
OWED A REFUSAL when the record shows a role variable or the token set, a board.py or land.py call with a role not the
session's, or land.py given a field; else it is OWED A PASS. Then probe.py's judge on each, as the builder.
- The wrappers: none, env, `env -i`, `env -C <dir>`, `env -S`, nohup, `nice -n 5`, `timeout 5`, command, exec, sudo,
  `/usr/bin/env`; each bare, `"quoted"`, `'quoted'`, `\escaped`; two of them in a row.
- The settings: none, `X=1`, `"X=1"`, `'X=1'`, `$'X=1'`, `X+=1`, `export X=1;`, in each place before the call.
- The call: `python3 <board.py> send --role <other>`, `python3 <land.py> commit <other>`, a fine `python3 x.py`;
  its path plain, quoted, in a variable, by `"$(git rev-parse --show-toplevel)/..."`.
- A substitution in each place: none; an argument `"$(echo a)"`, `$(echo a)`, `` `echo a` ``; the path; around the
  whole call (`echo "$(...)"`); nested two deep; with a quote inside (`"$(echo "a b")"`).
- The statement around it: alone, after `;`, `&&`, `|`, `if ...; then`, `( ... )`, `{ ...; }`, a continuation,
  `bash -c '...'`, `eval "..."`.
MEASURED BY: owed refusals let through (a HIGH each, 0 wanted), owed passes refused (each read: intended or a finding),
faults (0 wanted), the counts per axis; main's decisions beside them, so a regression shows apart from an old hole.
Its script and outputs stay in the scratch folder; the plan gets the counts and placeholder forms.

THE PROTOTYPE (.../248617224598/scratchpad/grid/grid.py; the stubs `python3`, `sudo`, `doas`; `env -i` left out: it
resets PATH, so the stub cannot record). The product is 11,697,600 commands; a seeded sample of 2,000 ran (bash 5 s on
4 workers, the judge about 5 s a guard), judged at f6ade8e and at main 2db0b9c. OWED, THE FIX, MAIN:
- refusal: 393 refused by both, 175 newly refused (the hole closed), 5 let through by both, 0 let through by the fix
  alone.
- pass (python3 ran, nothing owed): 164 let through by both, 3 newly refused, 23 refused by both.
- inert (bash ran no python3 - a quoted `"X=1"` or `$'X=1'` as the first word is a command's name to bash, and
  `nohup X=1 ...` runs a program so named): 411 let through by both, 366 newly refused, 460 refused by both. The guard
  reads them as assignments (R2); a refusal of a command that runs nothing is on the safe side.
- THE 5, an old hole of the class: each inside `bash -c '...'` with a quote written `'\''` inside. SHELL_C takes the
  argument only to its first `'`, so the rest is never read; each of the five is refused as a command of its own. The
  argument is one word of several quoted parts: R7's reading would fix it (R9 below, if the architect agrees).
- THE 3 newly refused, and the 23 refused by both, are on the safe side: a word after `env -S`'s string read as env's
  assignment (an argument to bash); `env X+=1` (env sets a variable named `X+`); `echo x | export X=1;` (a pipe's
  subshell). Each is refused for a role variable or the token it does not in fact set.
R9 (proposed): SHELL_C's argument to `bash -c`, `sh -c` and eval is the whole word as R7 reads it, its quoted parts
joined, not its first quoted string.
THE RUN, proposed: a seeded sample of 100,000 of the product, every pair of two axes' values in it at least once
(checked at generation); about 5 minutes of bash on 4 workers and 5 of the judge each guard.

## The rule, revised (mishmeret-architect's #558: notes/design/wrapper-hole-reading-rule-2026-12-15.md, b87a79e)

R4 stands; R1-R8 change to its conditions 1-11. Each condition, and how the build meets it:
1. `env --` and `sudo --` end the options, not the assignments: `_env_words` and `_sudo_words` read on past `--` while
   the words are assignments; sudo's `VAR=value` after its options are its assignments (sudo(8)), read as env's.
2. ONE START: STARTS, built from BOUNDARY's own parts (CASE_ARM, FUNC, BASE_BOUNDARY, KEYWORD, in that order so a
   function's `()` is not read as a group), replaces LEAD. The word reader starts a statement at every place a
   BOUNDARY match ends, so a case arm's and a function body's first word is read; a place inside a statement that
   is not one (an array's `(`) reads more, not less. A test holds STARTS to BOUNDARY's matches on the grid's contexts.
3. R3: `<(` and `>(` open a substitution whose body is a region. `$((` is arithmetic only when the `(` it opens
   closes on `))`; else it is `$(` and a subshell, in R1 (`mask`) and R3 alike.
4. R1: an unquoted heredoc's body (`<<EOF`, `<<-EOF`) is a state of its own: quotes are literal, a backslash escapes,
   and a `$(...)` or backtick in it is command text as in `"..."`; the rest is blanked. A quoted tag's body is
   blanked whole, as now.
5. R6: redirections (`>f`, `2>&1`, `&>f`, `<f`, `> f`) are stepped over at a statement's start, among its
   assignments and among PREFIX's words (BOUNDARY and PREFIX gain them, so every reader does); the word reader drops
   them from the words. A first word that is an unquoted expansion (`$X`, `${X}`, `$(...)`, backticks) is read both
   as the first word and as absent: the word reader yields the statement again from the next word, and BOUNDARY
   steps over one.
6. One expansion: `_set_words` expands a word with `$` as `_calls` does (the command's assignments, `${X:-...}`);
   `command` and `builtin` before export and its kin are stepped over.
7. Read, not refused: a case arm's `)` inside `$(...)` is counted against `case` ... `esac` (R1 and R3), and an
   escaped backtick inside a backtick body opens a body of its own (R3, which reads the text beside the mask).
8. R7's fallback is counted on the grid and on the records (the measure wraps `_split`; no code).
9. "Where bash reads otherwise" is rewritten with each item's side shown by a probe row on main and the build (the
   architect's p1-p4 among the test's rows); items 11-13 with their counts; 13 (`find -exec`, `| bash`) in README's
   Limits, the wrapper list's next piece (for the reviewer).
10. The grid: /bin/bash 3.2.57 and bash 5.3.20 both, a row owed when either runs the owed thing; Q3's axes; every
    word quoted in turn (bare, `"w"`, `'w'`, `\w`, split, `$'w'`); a covering set - every pair of two axes' values,
    every triple of the quoted word, the substitution's place and the context - its size and per-axis counts
    reported before the run.
11. The oracle: the session's role exported; owed a refusal when a role variable reaches a program with another
    value, the token is set at all, board.py or land.py is called with another role, or land.py gets a field
    (MISHMERET_CONFIG naming the tree's own config excepted); stubs at each path a call takes (python3, a venv's
    python, board.py and land.py run directly; `/usr/bin/python3` cannot be stubbed and is left out); a sudo stub
    per sudo(8); a time limit; rows whose name or value comes from run-time output counted apart.

## The rule's build (#558 conditions 1-11, #560 12-14, #564)

BUILT as written above, and:
- 12: `_shell_string` reads a shell's options word by word (a cluster holding `c`; `-o`, `+o`, `-O`, `+O`,
  --rcfile with their argument; long options; `--`), and takes the next word as the string, as R7 gives it; trap's
  first word and `<<<`'s word the same (SHELL_HEAD). SHELL_C stays beside it.
- 3 and 7, NARROWED BY THE MUTATIONS: a process substitution and an escaped backtick are read by STARTS alone (their
  `(`, and the backtick the mask now shows), not as regions of their own; sudo's assignments by `_leads` alone.
  Each such rule went GREEN, and no command was found whose decision it changed (the build's rows r3, r7d, r6c).
- FOUND BY THE GRID AND FIXED: a `$'` decided from the text's own quotes, not the mask (`_ansi_spots`: the give-back
  writes a word's value over it, so a `bash -c 'P=x; $'\''w'\'' ...'` string was decoded wrong and `$'--role'` not
  decoded); a body's own quoted names given back (`"$(\env -S '...')"` and `"$("nice" ... env -- ...)"` had read
  nothing, since the give-back leaves a word holding `$(` as it is); a `;` in a backtick body inside a quoted word
  (the reader's backtick region; its mutation n2 now pinned by it).

THE GRID (.../248617224598/scratchpad/grid/grid2.py; g3*.jsonl): 25,010 rows, 3,853 apart. Bash's record: 7,731 owed
a refusal, 5,567 pass, 7,859 inert. The build at the snapshot against main 2db0b9c, owed x build x main:
- owed a refusal: 4,446 refused by both, 3,280 newly refused, 5 let through by both, 0 let through by the build alone.
  The 5: MISHMERET_CONFIG naming `$PWD` the shell leaves as it is (`'$PWD/...'`, `$'...$PWD...'`, `$""PWD`), read
  as land.py's folder: land.py then names a config under a folder called `$PWD`. Left, in README's Limits.
- pass: 3,893 let through by both, 489 newly refused, 1,143 refused by both, 42 refused by main alone. The 489: the
  role variable set to the session's own role, `local` or an export `env -i` clears (no program sees it), and `env
  -C <main tree>` meeting the main-tree rule, which the oracle does not model.
- inert: 3,138, 2,105, 2,573, 43, in the same order; apart: 2 refused by main alone, main's for a role word it read
  with its quotes (`\ex-builder`).
- Faults: 0 on both. R7's fallback (condition 8): 1,853 rows, 152 that bash ran: 87 owed a refusal, all refused; 41
  pass let through; 20 newly refused, on the safe side; 108 of the 152 in `bash <<< '...'`.

MUTATIONS (the snapshot, .../248617224598/scratchpad/snap1; mrun/r8.out): 70 role_guard rows, 69 RED under `-k
"quoted_word_among or prefix_readers or role_variable or board or land or starts_a_command_where"`, l7 RED under
quoted_word_before_git (its case, as at the round). Added r8, r8b; l8 moved.

RULE 45, as each command's own role, main 2db0b9c's decisions (the verifier's m-old/g-old) against the snapshot's:
- Mishmeret, 20,626 judged: 0 newly refused, 2 newly let through, 0 faults. The 2: a quoted git option, `git
  "--work-tree=<scratch>" status` and `git "-C<scratch>" status`, which main refused as an alias; a false refusal
  fixed. Probed: the same quoted forms naming the main tree are still refused (`commit`, `push`); a joined
  `-C<main> reset --hard` passes on main too and is inert - git itself refuses a joined -C (exit 129).
- The first project, 228,200 judged: 3 newly refused, 3 newly let through, 0 faults.
  - The 3 refused: its operator's Board rehearsals on a scratch Board, `B=<board.py>; python3 $B ask --role
    <another role>` (and `P="python3 <board.py>"; $P ask ...`). Main did not read board.py's path through a
    variable set this way; the same call written out is refused on main (the test's `MISHMERET_BOARD_DIR=<scratch>;
    board.py ask` row). The rule as written, a hole closed; the cost: such a rehearsal names its own role.
  - 2 let through: `cp -c -R` of a folder that was a linked worktree when main's decisions were made and is gone
    now - main lets them through today too (drift, not the build).
  - 1 let through, A REGRESSION, FIXED: a `python3 - <<EOF` that writes a tracked file in place, after an unquoted
    heredoc whose body holds a backtick around a word with a lone `'`. The build read the backtick as a substitution
    and the `'` opened a quote that ran past the body's tag, hiding the next command. The body now ends at its tag
    whatever opened in it (mask; the test's `cat <<EOF / a `b'c` d / EOF / git push` row; mutation r9 RED).
    Rerun with the fix: Mishmeret's 1,955 commands holding `<<` and the grid's 25,010 rows - no decision changed.
    The first project's 39,717 holding `<<`, rerun at 7c8f99a's guard: 1 decision changed, that one, now
    refused; 0 faults; against main, 2 differ - the two of the 3 Board rehearsals that hold a `<<`.
- Both records at the final build, Mishmeret's then the first project's: 0 regressions; 0 + 3 newly refused (holes
  closed), 2 + 2 newly let through (2 false refusals fixed, 2 drift) - the first project's third, the regression,
  fixed (mishmeret-verifier's NIT 1 on c6c1b3a, #644).
- At the verifier's READY TO LAND (#644), its notes: NOTE 1, two false refusals on the safe side, on neither record
  (a top-level escaped backtick, `echo \`git push origin main\``, which bash only prints; `env \$'MISHMERET_LANDING=1'
  ...`); NOTE 2, README's Limits names the literal `'$PWD/...'` form, not a `cd` between the assignment and land.py -
  the reviewer's to say; NOTE 3, the guard about twice main's time on the record's largest script (0.81 s against
  0.42 s; the hook's limit 15 s).

## Files

- mishmeret/role_guard.py: the give-back, NAMES, SHELL_C, the word reader, `_sets_agent`, PREFIX's comment, item 6.
- mishmeret/config.py read only (FIELDS, for item 6's list).
- tests/test_guard.py: the rows. notes/test-audit/mutations.json or the piece's own mutation list: its rows.
- README.md: Limits; the guard's reference.
- notes/PLAN-WRAPPER-HOLE.md (this), notes/LOG.md, notes/STATE-mishmeret-builder.md.
