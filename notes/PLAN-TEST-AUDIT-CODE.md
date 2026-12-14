# The test audit's code findings: a verdict to land, a gate that counts, `--tests` that runs a test, the fast-forward

## The case

The reviewer, in the operator's pane (2026-12-14), relayed as the operator's #348: "audit code fixes now" - before the
timeout manager and the rest of the builder's queue. The audit (2026-12-13, read-only, at a5059ea; the reviewer's
~/Downloads, not committed: it reads a private repository) was validated by mishmeret-operator at 12f5b52
(notes/AUDIT-TEST-METHOD-2026-12-13.md); its lane's part landed (b96e896, 2a82c88: the lane check refuses an added skip
or narrowing line and fewer test functions; the verifier's brief and review skill left the builder's lane - #340). The
code findings went to mishmeret-architect as design questions (#333, #350); its answer #356 (notes/design/
test-audit-code-2026-12-14.md, at 99812b1) is built in below.

PROBED ON MAIN e75143f (the builder, 2026-12-14; scratch aud/):
- `--tests` that runs nothing: `pytest --version` exits 0 ("pytest 9.2.0"), `pytest --collect-only tests` exits 0 (1
  test collected, none run), `-k nomatch` exits 5. land.py refuses only exit 5 (:316), so `--tests=--version` and
  `--tests "--collect-only ..."` pass a code commit unstamped; only the literal `--tests none` writes "No test was
  run" (:288). The audit committed both on a scratch branch at a5059ea.
- The gate reads the exit status alone (run_pytest, :169-187): a conftest marking every test skip exits 0 ("1 skipped"
  here; the audit's full suite: "359 skipped in 1.5 s", exit 0). The audit's other two: a pytest.ini `-k` deselecting
  the failing files (245 passed, 101 deselected, exit 0) and every test body cut to `return` (354 passed, exit 0). The
  gate's pytest has no time limit (the audit's first run stalled in it).
- No verdict is read: VERIFIER appears in land.py only in two messages (:391, :466). A code landing passes with no
  verifier's word.
- The fast-forward: `may_move(builder, operator, "main", forward=True)` is True (role_guard.py :864: "a fast-forward -
  what a landing does - is any role's"); backwards False. The guard refuses `git -C <main> merge --ff-only x`
  [through-land] and lets `python3 -c "import subprocess; subprocess.run(['git','-C',<main>,'merge','--ff-only','x'])"`
  through - its own stated limit (:28-30: another interpreter is not read). The audit ran it end to end with the ref
  hook installed: a skip-all conftest and a broken change reached main.
- Docstrings: role_guard.py :13 says a role "lands with `git merge --ff-only`", which the guard refuses (THROUGH_LAND);
  land.py :3-20 names `tools/land.py`, girsa-operator and girsa-builder, and `./venv/bin/python`.
- The ref hook's cover of `git symbolic-ref` on main depends on git's version (the audit: unjudged on git 2.43; measured
  here on 2.56.1); nothing checks git's version.

ON THE RECORD: every code landing of this project ran land.py (the log and the Board's holds); the case is a hole, not
an incident. No escape is recorded here (no escapes file - finding 5).

## What changes (on mishmeret-architect's answer #356: notes/design/test-audit-code-2026-12-14.md, conditions 1-16)

Three landings, each checked by the verifier at its final commit: A (items 1-4, the gate) first, then B (items 5-8,
who moves main and on whose word), then C (items 9-10, the docs). A is the smaller, and B's tests run under A's gate.
Revised on V162 (#370: MEDIUM 1-2, LOW 1, NOTE 1-5, NIT 1); items 3 and 6 go back to the verifier once before A.

A. THE GATE
1. ONE RECORD OF WHAT RAN (condition 8). mishmeret/pytest_record/pytest_record.py, a pytest plugin in a folder of its
   own, that folder alone put first on PYTHONPATH (V162 LOW 1: all of mishmeret/ there would shadow a project's own
   board, check, land), loaded by land.py with `-p pytest_record` for `--tests` and every gate. It writes each
   collected id's outcome (passed, failed, skipped, xfailed, xpassed, error) and each deselected id to the file
   MISHMERET_PYTEST_RECORD names, at the session's end. No file at exit 0 means refused: `--version`, `--help`. FOUND
   AT THE BUILD: a `-p no:pytest_record` in `--tests` or an ini's addopts does not turn it off - land.py's own `-p`
   comes after them, and pytest holds the later one (tests/test_check.py pins it).
2. `--tests` PASSES A TEST (finding 4): at least one id passed, read from the record. BUILT AHEAD at 70871f1 on
   pytest's summary line (condition 16's docstrings with it); rebuilt on the record, its tests kept.
3. THE GATE COMPARES WITH MAIN (finding 3; conditions 9-11), by id, no tolerance, no `-o addopts=`. Refused unless
   `--because` carries the reviewer's words when (a) the branch passes fewer tests than main, or (b) an id that passed
   on main is skipped, xfailed or deselected on the branch. MAIN'S GATE RUNS AT EVERY CODE LANDING, beside the
   branch's, in parallel, on a frozen copy of main's tip (the rebase's onto); no record is kept (V162 MEDIUM 1). A
   record keyed by `main^{tree}` would have hit at 0 of the last 7 code landings (the verifier's count, 72ce0ec to
   838c7a5: a notes commit on main before each), so it would be code that never hits. MEASURED (the builder,
   2026-12-14, `git clone -s` copies of main 91bc518 and this branch at a2cba5a, the whole suite, one run each): main
   alone 452 s; main and the branch together 423 s and 425 s, all 370 passed. The suite waits more than it computes,
   so the pair costs no wall time here; the solo run's being slower is the machine's load (other sessions ran),
   which a single sample does not separate. Condition 10's record is dropped for this; the architect is told.
4. THE TIME LIMIT (condition 12): check.run_to_log gains `timeout`. The command runs in its own process group; on
   expiry the group is killed and survivors are checked. The gate's value is the config's `land.gate_timeout`, with
   a default of 1,800 s: about 7 times this suite here (V162 NOTE 3). READ AT THE BUILD: the first project's green
   landing gates in its Claude Code transcripts, 2,113 distinct durations - median 204 s, 95th percentile 300 s, the
   longest 1,099 s, 3 over 600 s - so 1,800 s is above every one. R50's run for the new key is due at the build.

A BUILT on builder-audit-fixes (items 1-4): mishmeret/pytest_record/, land.py's run_pytest, compared() and
_gate_beside_main, check.run_to_log's timeout, config's `land.gate_timeout`; tests in tests/test_check.py and
tests/test_guard.py (test_land_compares_the_gate_with_mains_test_by_test: the swap and the audit's skip-all conftest,
real pytest); mutations a1-a13 (notes/test-audit/mutations.json), each RED.

B. WHO MOVES MAIN, AND ON WHOSE WORD
5. THE TOKEN (finding 1; conditions 1-4). land.py sets MISHMERET_LANDING=<the head> on its one merge's git process
   alone. The hook text `--install` writes passes it through `env -i`, and carries a version. may_move lets a
   non-operator move main only as a fast-forward to exactly that sha, where the version says the variable reaches
   it; an old installed hook keeps today's rule and says to reinstall. SETS_AGENT names MISHMERET_LANDING. The
   shipped pin skill gains the reinstall at the pin move that brings this rule. The first project's `tools/land.py`
   runs Mishmeret's land.py from its pin (V162 NOTE 5), so it sets the token too; girsa-operator times its pin move.
6. THE TYPED VERDICT (finding 2; conditions 5, 7). `board.py send` gains `--verdict WORD --head SHA`, the word from a
   closed set in board.py, fields of the same message row. A code landing reads board.messages() for a READY TO LAND
   from `land.verifier` to the landing role whose head matches the branch's head before the rebase: by sha, else by
   the range's `git patch-id --stable`. A COMMIT PAST THE VERIFIED HEAD (V162 MEDIUM 2: the fresh-clone lockout,
   VERIFIED at 95bf5fa, landed with a state commit and a code NIT after it): the verdict matches the newest commit C
   of the branch it can (by sha, else the patch-id of merge-base..C); every commit after C must pass the lane check's
   doc-only test, else a verdict on the new head is needed. So a state or log commit passes, and a code NIT goes back.
   None: refused, naming the verifier's command and the first commit past the verdict. A notes landing is unchanged.
   Every code landing needs it, the operator's included; a main-tree code commit and the verifier's own code landing
   take `--because`. The verifier's brief and the review skill name the words: not my lane (Q6 below).
7. [land-role] REACHES board.py's `send` and `ask` (condition 6), by the same function: a `--role` not the session's
   own, read from the hook input, is refused. The architect measured its cost: 10 of 685 rows here, 6 of 10,033 there,
   all probes or patch text. Rule 45 is rerun at the build.
8. GIT'S BEHAVIOR (condition 13): `--install` runs `git symbolic-ref` on a scratch repository with a recording hook
   and says plainly when the hook did not see it; the install goes on.

B BUILT on builder-audit-b (items 5-8): board.py's `--verdict`/`--head` (VERDICTS, LANDS); land.verdict_refusal
(matched by the range's patch-id alone - the verdict's own head has it too, so a sha match first was a rule no test
could see), `land.verdict` on when absent; land.py's token on its merge; ref_hook.VERSION 2 and the hook text passing
MISHMERET_LANDING and the version; SETS_AGENT naming the token; [land-role] on board.py's send and ask;
ref_hook.symbolic_ref_seen at the install; the pin skill's step 7. Tests in tests/test_board.py, tests/test_guard.py
and tests/test_ref_hook.py; mutations b1-b5, c1-c9, d1-d4, e1-e6 and f1-f2 (notes/test-audit/mutations.json), each
RED. A builder's bare `update-ref` fast-forward of main, until now in test_ref_hook.py's let-through rows, is the
audit's attack and is now a refused row. The token set by a script passes, pinned by a test (the named cost, for C's
Limits). THE BUILD'S RUN OF RULE 45 (items 5 and 7; main at 697a42a against the branch; the guard-measure scripts):
   - Mishmeret, 18,574 commands. As each command's own role: 45 newly refused, 0 newly let through, 0 faults - all
     [land-role] on board.py. 31 are pi sessions sending as mishmeret-architect, judged as no role because pi's record
     keeps none; pi_guard.ts gives the role, so they pass in a real session. 12 rows (6 commands, each on the record
     twice) are a Claude Code session with no recorded role sending as mishmeret-operator: refused by intent, and the
     rule's cost - a session with no role no longer sends as a role. 2 are probes in copies (the verifier as
     girsa-builder on a scratch Board, the operator's dry run as norm-operator). As a fixed role: 489 (the builder)
     and 348 (the operator), other roles' sends judged as that role's.
   - The first project, 223,365 commands. As each command's own role: 4 newly refused, 0 newly let through, 0 faults.
     3 are probes on a scratch Board (GIRSA_BOARD_DIR set to scratch: girsa-operator asking as girsa-ui-steward twice,
     girsa-ui-steward as girsa-builder); 1 is a Claude Code session with no recorded role asking as girsa-operator,
     the cost above. As a fixed role: 6,384 (girsa-builder), 6,571 (girsa-operator).
   - The token's [role-variable]: no newly refused command names MISHMERET_LANDING on either record.

B's ROUND (V172, NOT YET at 7e79be6; notes/reviews/test-audit-build-b-2026-12-14.md):
   - MEDIUM 1, `--rol X` read by argparse as `--role X` past [land-role]: board.py's send and ask take no abbreviation
     (allow_abbrev=False); test_board's verdict test runs `--rol`, `--ro=` and an ask's `--rol`, each exit 2.
   - MEDIUM 2, `patch-id --stable` blind to indentation: `--verbatim`; the verdict test commits an indentation-only
     change straight after the verdict, refused.
   - LOW 1, `+=`: SETS_AGENT reads `\+?=`, for all three names (the gap was older than B for the role's two).
     `printf -v` and `read` are not read: named in REFERENCE.md and C's Limits, the verifier's other choice.
   - NIT 1, a quoted text's `--role` read as an option: the option found in the mask, its value read from the
     command, a quoted word whole.
   - NOTE 2: the mutations run by run.py in the session's scratch, guard-measure's mutate.py with `.claude/` copied
     whole (and docs/ for g1-g2); the skill's own COPIED is an open item.
   - Mutations h1-h5: RED.

C. THE DOCS
9. "How a change is checked" in docs/REFERENCE.md (condition 15): the architect's threat table, with a test that every
   function and test it names exists. The audit's attacks (a skip-all conftest, a `-k` in an ini file, `--tests
   --version`, the python -c fast-forward) become tests on placeholder repositories, run by every gate.
10. README's Limits names the token's forgery beside the forged role (condition 4), and the forged record (V162 NOTE
    1: a conftest hookwrapper on pytest_runtest_makereport turns a failing test to "passed" in-process). Item 9's
    paragraph under its table names it too; what catches it is the lane check's diff and the verifier's read.

C BUILT on builder-audit-c, from B's tip 7e79be6: "How a change is checked" in docs/REFERENCE.md, the architect's
table with each control's function and tests, checked by test_the_checks_table_names_functions_and_tests_that_exist
(tests/test_readme_counts.py; mutations g1-g2 RED, run with docs/ copied); README's Limits names the forged role and
token and the forged record. Of the audit's four attacks, three were tests already (the skip-all conftest, `--tests
--version`, the python -c fast-forward); the fourth, a `-k` in an ini file, is added to
test_land_compares_the_gate_with_mains_test_by_test.

THE ROUND ON #442 (NOT YET at 3d68631; ~/work/mishmeret-verifier/notes/reviews/test-audit-round-b-c-2026-12-14.md):
   - MEDIUM 1, a quoted or escaped `--role` (`"--role"`, `--ro\le`, `$R`) past [land-role]: board.py's segment read
     as the shell gives its words (`_split`, `_expand`, a line continuation made a space) - the verifier's fix, taken
     whole. Not read: `$'--role'` (shlex reads no ANSI-C quotes), named in README's Limits.
   - LOW 1, a quoted or escaped assignment (`env "X=1"`, `export X\=1`) past [role-variable]: `_sets_agent` reads a
     statement's leading words as the shell gives them - assignments, and env's, export's and their kin's - so a
     quoted `NAME=` an echo or grep holds passes, and a line the mask blanked whole (a heredoc's body) is skipped. One
     pattern, ROLE_SET, builds SETS_AGENT and SETS_WORD. Not read, in README's Limits: after a wrapper (`nohup env
     ...`, Board #64's HIGH) or in a `$'...'` word.
   - LOW 2, rows that mutate nothing: d3, e5 and h5 rewritten onto the round's lines (d2's matches again); i1-i3
     added. Each run by run.py (guard-measure's mutate.py, `.claude/` copied whole) on a clone with the round's files:
     d2, d3, e5, h4, h5, i1, i2, i3 under `tests/test_guard.py -k land_through_land_py_only_as_itself`, every one
     RED; b5 under the whole of `tests/test_board.py`, RED.
   - RULE 45, the round's two readers alone (old at 3d68631 against new, each command as its own role; the full
     replay not run - the CPU rule): on the extracts of 12-14 12:24. Mishmeret's 18,574 commands: the first new
     reader refused one, a heredoc's Python line (`env=dict(env0, CLAUDE_CODE_AGENT=...)`), which the blank-line skip
     (i3) now passes; then 0 changed in either rule. The first project's 223,365 (its config of 12:23): 0 changed.

THE ROUND ON #453 (NOT YET at 191fb9b; the same review, section "The round (#450)"):
   - MEDIUM 1, board.py's path quoted or in a variable past [land-role]: "board.py" joins NAMES, so the mask gives a
     quoted path back (the verifier's fix, run on its copy). The variable path needs the path read from the shell's
     words after `_expand` - Board #64's reading, so it goes to that piece, the next; README's Limits names it.
   - LOW 1, `_sets_agent` reads a statement's first words only (a group, a keyword, a continuation, env's own option
     arguments, a word after a declare's name): to Board #64's piece, which reads a statement's words as the shell
     does; README's sentence now says exactly what is read, each form named checked to pass.
   - LOW 2, three branches untested: rows `env -i "T=x"`, `declare -x "T=x"`, `env A=1 "T=x"` and `--role \<newline>
     own`. Mutations k1 (the NAMES entry), k2-k4 (j1, j2, j5) added; d2-k4 RED under the same selection.
   - NOTE 1 (a quoted verb, a split name, land.py's path in a variable): to Board #64's piece.
   - RULE 45, gated to the commands holding board.py (NAMES changes the mask every rule reads), the whole guard as
     each command's own role, 191fb9b against the round: Mishmeret 3,934 - 0 changed, 0 faults; the first project
     38,325 - 0 changed, 0 faults (the extracts of 12-14 12:24; .../248617224598/scratchpad/r45/decide.py).
   - NIT 1, BOARD_AS's comment line restored. NIT 2: README's reference list gains "The project's secrets and its
     gated scripts" and "How a change is checked"; item 10 says the paragraph under the table, as the docs do.

## Asked and answered

Q1-Q5 went to mishmeret-architect (#350, at fbf7ba8). Its answer #356 is built in above: Q1 the token (item 5); Q2 the
typed Board verdict and [land-role] (items 6-7); Q3 main's record by tree, and the time limit here (items 3-4); Q4 the
same machine with no tolerance (item 3); Q5 git's behavior probed (item 8).

- Q6, FOR THE REVIEWER, THROUGH THE OPERATOR: the verdict's words go in the verifier's brief and the review skill
  (condition 5), which left my lane on #340. The closed set I proposed: READY TO BUILD, READY TO LAND, FINDINGS; the
  verifier's view (V162 NOTE 2): the brief's own words (READY, READY ONCE REVISED, NOT READY, VERIFIED, NOT YET) with
  READY TO LAND. Only READY TO LAND lets a head land either way. ANSWERED, Board #60 B (#386): five words - a plan
  READY, READY ONCE REVISED, NOT READY; a build READY TO LAND (for VERIFIED), NOT YET. The operator writes the
  brief and skill to the chosen set once board.py's exists. B's refusal would stop every code landing until the
  verifier sends typed verdicts, so it waits on the config's `land.verdict` (default on), and the pin
  move that brings it is the operator's to time; girsa-operator's for the first project, whose tools/land.py runs
  Mishmeret's land.py (V162 NOTE 5), so the token, the reinstall and `--verdict` reach it with its pin.
- 70871f1 (items 1 and 5 built ahead) and 589c0fd (#359's placeholder names) ride with A, checked at A's final commit
  (V162 NOTE 4).
- Not mine, named here: notes/reviews/ESCAPES.md and the shipped R7's default (condition 14) are the verifier's and the
  operator's lanes. Its first rows are this piece's findings, as each lands.

## Not in this piece

- A test body cut to `return` or a weakened assert: counts cannot see it; the verifier's mutations and the lane check's
  diff are the check (the audit's improvement 5-6: mutation choice, coverage - the architect's).
- The first project's particulars (its 5-file gate, its editable `tools/land.py`): girsa-operator's, through the
  reviewer (the operator's table, row 3).

## Files

- A: mishmeret/pytest_record.py (new), mishmeret/land.py, mishmeret/check.py, mishmeret/config.py (gate_timeout)
- B: mishmeret/land.py, mishmeret/ref_hook.py, mishmeret/role_guard.py (may_move, SETS_AGENT, [land-role]),
  mishmeret/board.py (--verdict, --head), mishmeret/skills/mishmeret-push-and-pin/SKILL.md (the reinstall)
- tests/test_guard.py, tests/test_check.py, placeholder repositories; notes/test-audit/mutations.json
- C: docs/REFERENCE.md ("How a change is checked"; the new refusals), README.md (Limits), a docs test
- notes/PLAN-TEST-AUDIT-CODE.md, notes/LOG.md, notes/STATE-mishmeret-builder.md
