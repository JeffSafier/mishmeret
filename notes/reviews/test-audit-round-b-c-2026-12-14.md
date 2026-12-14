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
- THE FIRST PROJECT: 224,650 triples from 1,376 transcripts. Running at the verdict; its counts follow here.

Net code: the round, +15 -11 in mishmeret/*.py; B, its round and C together, +172 -24 (`git diff --numstat`).
R5's search:
- MEDIUM 1's fix uses role_guard's own `_split` and `_expand`.
- The table's test walks the trees for `def` lines. No helper lists the defined names: land.py:836's `ast` walk
  is check-conflict's `statements()`, and test_sessions.py:1188's walk finds `claude agents` calls.
