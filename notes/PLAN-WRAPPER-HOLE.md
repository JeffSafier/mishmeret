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

1. THE MASK GIVES BACK A QUOTED OR ESCAPED WORD'S HEAD where the shell reads an assignment or an option there (a new
   pass at mask()'s end, beside NAMES'): a word holding a quote or a backslash, whose one shlex word is `NAME=...` or
   `-...`, becomes `_=` (an assignment with no name: PREFIX needs none, and SETS_AGENT must not read a text's
   `"CLAUDE_CODE_AGENT=..."` as a setting) or the option's head (`-n`, `--`), padded with spaces to its length. A word
   holding `$(` or a backtick is left as it is (its command stays readable). The prototype gave back the name, and
   rule 45 found 8 false refusals on Mishmeret's record, each an echo or grep of a role variable's text; `_=` is the
   fix.
   COST, NAMED: `"X=1" git push` and `X=1 "Y=2" git push`, which run a command named `X=1` or `Y=2`, are refused. A
   position-blind mask cannot tell them from env's words; they fail closed.
2. NAMES GAINS THE WRAPPERS: WRAP_NAMES, timeout, gtimeout, chrt, flock and script, so `"nohup" git push`, `\nohup`
   and `'stdbuf'` are read as the wrapper the shell runs.
3. ENV'S SPLIT STRING IS A COMMAND: SHELL_C reads `env [options] -S STRING`, `-S"STRING"` and `--split-string[=
   ]STRING`, quoted, as it reads `bash -c`'s argument. Unquoted, `env -S git push` is PREFIX's already (refused).
4. THE MOVED FORMS, read on a statement's words as the shell gives them (`_split`, `_expand`) - Q1:
   a. [land-role] and land.py's rules find board.py or land.py as a word whose expanded value's last part is the
      name, and its verb as the next word, quoted or not. Not read: a variable the command does not set (its value
      is the guard's own environment, as today) and `$'...'`.
   b. `_sets_agent` skips a statement's leading `(`, `{`, `!` and keywords; reads a continuation as a space; takes
      env's argument options (`-u`, `--unset`, `-P`, `-C`, `--chdir`, `-S`); and reads every word after export,
      declare, typeset, local or readonly to the statement's end.
   c. A scratch Board (Q2).
5. The docs: README's Limits sentence shrinks to what stays unread; the reference's guard section names the give-back.

## Asked of mishmeret-architect

- Q1: item 4 in this piece, or a piece of its own after #480 (the hold fix, Board #66 A, next after this one)? Items
  1-3 close the HIGH; item 4 closes LOWs and NOTEs no one typed. My proposal: in this piece, as one reader of a
  statement's words that 4a and 4b share.
- Q2: a send or ask as another role, in a command that points the Board at another folder (`MISHMERET_BOARD_DIR` or
  the project's own variable, set in the same command): let through when that folder's real path is not the live
  Board's, refused when it is or cannot be read (a variable the command does not set)? Or keep it refused (a test of
  the Board runs as its own role, or in the test suite)?
- Q3: item 1's cost (two forms no one runs, refused) against reading a word's position (env's operands alone), which
  needs the word reader of Q1 in every PREFIX rule.

## Measure

- probe.py on each form above, main against the build: every hole form refused, every kept form as written.
- THE PROTOTYPE'S RUN (items 1-3, .../248617224598/scratchpad/wh/proto): probe.py on cases.json, 25 of 27 refused -
  each hole form; let through, as kept: `timeout 60 "--" git push` and `env "X=1" "git push origin main"`. Rule 45,
  guard-measure's decide.py and compare.py, as each command's own role, main 3297dfd against the prototype, the
  extracts of 12-14 12:24: Mishmeret 18,574 judged - 0 newly refused, 0 newly let through, 0 faults; the first
  project 223,365 judged (its config of 12:23) - 0, 0, 0. The prototype's first form (the name given back) had 8
  newly refused on Mishmeret's, all false (item 1).
- The build: each item's rows in tests/test_guard.py, each shown red with its rule taken out (mutation rows); rule 45
  as each role and as a fixed builder and operator on both records.

## Files

- mishmeret/role_guard.py: the give-back, NAMES, SHELL_C, the word reader, `_sets_agent`.
- tests/test_guard.py: the rows. notes/test-audit/mutations.json or the piece's own mutation list: its rows.
- README.md: Limits; the guard's reference.
- notes/PLAN-WRAPPER-HOLE.md (this), notes/LOG.md, notes/STATE-mishmeret-builder.md.
