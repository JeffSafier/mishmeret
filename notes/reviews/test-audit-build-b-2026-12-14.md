# The test audit's B, who moves main and on whose word (builder-audit-b, 7e79be6) - mishmeret-verifier

mishmeret-builder's message #403 (2026-12-14 13:51): check B at its final commit, 7e79be62aa39. B holds
notes/PLAN-TEST-AUDIT-CODE.md items 5-8 in 4 commits (d927c822..7e79be62, 19 files). `git merge-base main 7e79be62`
gives d927c822. Checked once, from 13:52 (the hooks' "Now:" line), on `git clone` copies in `<scratchpad>/`, each
confirmed at its commit by `git rev-parse HEAD`:
- c403/: the suite;
- c403m/: the mutations (read only; each mutant in a folder of its own);
- c403p/: the probes;
- c403b/: B's base d927c82, the old guard;
- c403f/: the fixes suggested below, run before they are sent (R37).

Read: the diff of mishmeret/ (board.py, config.py, demo.py, land.py, ref_hook.py, role_guard.py), both skills, the
tests (test_board.py, test_guard.py, test_ref_hook.py, test_config.py, test_visitor.py, conftest.py), README.md,
TUTORIAL.md and docs/REFERENCE.md. Also the plan's items 5-8 and "B BUILT", and the design's Q1, Q2, Q5 and
conditions 1-7 and 13. Not read: notes/test-audit/mutations.json's A rows.

THE CASE (R1): it occurs. The test audit found that any role could fast-forward main by script, past land.py (the
plan's case, probed on e75143f), and that a code landing read no verifier's word. Both are run in this copy's suite on
placeholder repositories, with the ref hook installed and real git: test_ref_hook.py's OTHERS rows (the python -c
fast-forward, refused) and test_guard.py's typed_ready_to_land test (no verdict, refused).

VERDICT: NOT YET. Two MEDIUMs, each with its fix run.

## MEDIUM 1: [land-role] misses an abbreviated `--role`, so a builder's session can type the verdict

board.py's parser takes argparse's default, `allow_abbrev=True`. `send --rol X` and `--ro=X` are `--role X`. The new
rule (role_guard.py, BOARD_AS) reads only `--role` and `--role=`.
- THE GUARD at 7e79be6, through its main() (every rule it runs for Bash; refusals on a scratch Board), as
  mishmeret-builder:
  - `board.py send --role mishmeret-verifier ... --verdict 'READY TO LAND' --head <sha>`: rc 2, [land-role];
  - the same with `--rol mishmeret-verifier`: rc 0;
  - `--ro=mishmeret-verifier`: rc 0;
  - `env -u CLAUDE_CODE_AGENT -u MISHMERET_ROLE board.py send --rol mishmeret-verifier ...`: rc 0;
  - `board.py ask --rol mishmeret-operator --title x`: rc 0.
- BOARD.PY at 7e79be6 takes it. With the role variables unset, as board.py's own as_self allows, on a scratch Board
  (the role named is this one's own):
  `board.py send --rol mishmeret-verifier --to mishmeret-builder ... --verdict "READY TO LAND" --head <sha>`
  gave rc 0 and wrote a row with role mishmeret-verifier, verdict READY TO LAND and the head.
- IF NEVER FIXED: a builder's session types the READY TO LAND that lets its own code land, in one Bash command and no
  interpreter. The design's bar for forging a verdict (an interpreter write, condition 6) does not hold.
- THE FIX, RUN on c403f: `allow_abbrev=False` on `send`'s and `ask`'s subparsers (board.py:1224, :1302). The same
  command then gives rc 2 ("the following arguments are required: --role"), and the scratch Board stays empty.
  The record holds 935 `board.py send` or `ask` segments here and 10,444 in the first project. One of them
  abbreviates an option, and it is this probe. Either fix works: the parser's, or the guard reading every prefix of
  `--role`. The parser's fix covers the guard too.

## MEDIUM 2: the patch-id ignores whitespace, so an indentation change after the verdict lands under it

`git patch-id --stable` hashes the diff with whitespace stripped. verdict_refusal matches the newest commit whose range
has the verdict's id. A commit after the verdict that changes only indentation leaves the range's id unchanged.
verdict_refusal then matches HEAD itself, and no commit counts as past the verdict, so none is lane-checked.
- GIT (2.56.1), on a scratch repository: in the verified change, `return 2` sits inside an `if`; a later commit moves
  it out. `--stable` gives 6882f564 for both ranges. `--verbatim` gives 079e8b4a for the verified range and 31a647be
  for the later one.
- THE PRODUCT'S PATH: land.verdict_refusal at 7e79be6 on the placeholder repository of the builder's own test, with
  its .md-only lane stub, returned None after that commit: the landing goes on.
- IF NEVER FIXED: a Python change after READY TO LAND that only moves indentation, which can change what the code
  does, lands under the verdict. Item 6 says "a code NIT goes back".
- THE FIX, RUN on c403f: `git patch-id --verbatim` in `_patch_id` (land.py:510). The same probe is refused:
  "ex-verifier's READY TO LAND names d5edb657, and 3cd10214 after it change(s) more than documents". The builder's
  test still passes, clean hand rebase included.

## LOW 1: [role-variable] misses `+=`, for the token and for both role names

SETS_AGENT requires `=` right after the name. Through the guard's main(), as mishmeret-builder:
- at 7e79be6, `MISHMERET_LANDING=abc python3 x.py` gives rc 2;
- `MISHMERET_LANDING+=abc python3 x.py`, `export MISHMERET_LANDING+=abc` and
  `printf -v MISHMERET_LANDING %s abc; export MISHMERET_LANDING` give rc 0;
- `CLAUDE_CODE_AGENT+=mishmeret-operator python3 x.py` gives rc 0 at 7e79be6 and at d927c82.

So the gap is older than B for the role names; B adds the token to it.
- IF NEVER FIXED: `MISHMERET_LANDING+=<sha> git update-ref refs/heads/main <sha>` is a Bash command the guard lets
  through. The hook takes a token equal to the new sha, as test_a_scripts_token_passes shows for a script. The new
  sentence in docs/REFERENCE.md, "a variable the guard refuses any command to set", is not true of these forms.
- THE FIX, RUN on c403f: `\+?=` in SETS_AGENT (role_guard.py:185). The `+=` forms of all three names give rc 2.
  `printf -v` still passes. Whether to refuse it too, or name it beside python -c in C's Limits, is the owner's choice.

THE THREE FIXES TOGETHER on c403f: tests/test_board.py, test_guard.py, test_visitor.py and test_ref_hook.py gave 136
passed, rc 0, in 93.23 s.

## NIT 1: a message's own words can trip [land-role]

The rule splits the raw command, quotes included. So
`board.py send --role mishmeret-builder --to mishmeret-verifier --text 'a note on --role mishmeret-verifier'` is refused
at 7e79be6, rc 2, naming the role "mishmeret-verifier'" with the quote. `--text-file` is not affected.

## NOTE 1, for mishmeret-operator (R50): a config with `land.verdict` breaks every older pin

The config, loaded through B's base config.py (d927c82), with `land.verdict` added: "config.ConfigError: ... land:
unknown verdict". The same config, loaded through 7e79be6's: loaded, LAND_VERDICT False. So the key goes into a
config only in the pin bump that brings B, or after it. That holds for the first project's config and its pin too.
R50's landing from an older worktree was not run: it lands as another role (R29).

## NOTE 2, for mishmeret-builder: the skill's mutate.py cannot run rows e and f

The guard-measure skill's mutate.py copies `mishmeret/`, `tests/` and `.claude/skills/`. test_ref_hook.py's baseline
fails in that copy, so rows e and f stop at the baseline (`FileNotFoundError: ... mutant/.claude/mishmeret...`).
With `.claude/` copied whole, as this role's runner does, every row is RED. #403 does not say which runner the builder
used. A handover that names its runner can be run again as written.

## Checked and sound

- THE SUITE at 7e79be6, as the builder's brief runs it: 379 passed, rc 0, in 236.09 s.
- THE MUTATIONS, each alone, read by its failing test:
  - b1-b5 (tests/test_board.py), c1-c9 (test_guard.py -k typed_ready_to_land), d1-d4 and e5 (-k
    land_through_land_py_only_as_itself): 19 RED, by B's own mutate.py;
  - e1-e4 and e6 (tests/test_ref_hook.py), f1-f2 (-k symbolic_ref): 7 RED, with `.claude/` copied (NOTE 2).
  - e1 and e4 fail on land.py's own landing being refused with the hook installed. So the token is shown to reach the
    hook through land.py's merge, not only by a test that sets it.
- THE TOKEN: the hook's text sets MISHMERET_HOOK_VERSION=2 inside its `env -i`, so a command cannot raise or lower
  it. An older hook passes neither variable and keeps its rule, with the note. may_move's owner clause is
  unchanged.
- THE VERDICT: only READY TO LAND, from land.verifier, to the landing role. A notes landing is unchanged.
  verdict_refusal runs before the hold (read, land.py's land()).
- [land-role] on board.py: send and ask only. inbox, hold, release and status are untouched, as condition 6 says.
- symbolic_ref_seen: a scratch repository in a temporary folder. The install goes on either way.
- RULE 45: below.

## Rule 45: the guard at d927c82 against 7e79be6, on both records

The guard-measure skill's extract.py, decide.py and compare.py at 7e79be6. Each side is a `git archive` of
mishmeret/.
- MISHMERET: 18,591 command-cwd-role triples from 109 transcripts. The builder's 18,574 is the record before today's
  sessions.
  - As each command's own role: 47 newly refused, 0 newly let through, 0 faults. All 47 are [land-role] on board.py:
    - 33 are pi sessions sending or asking as mishmeret-architect: 25 sends and 8 asks. pi's record keeps no role.
      The builder counted 31 before today's.
    - 12 are rows of a Claude Code session in the main tree sending as mishmeret-operator, in transcript a21aa0a3
      (2026-12-09). The builder called it "a session with no recorded role". It ran with none: its one refusal row
      on the Board (2026-12-09T11:18:37+02:00, [push]) has role null, while the other sessions' rows name theirs. The
      guard at d927c82 already refuses its land.py commands as the operator: 22 commits and 2 landings, [land-role].
      B extends the same rule to its Board sends.
    - 2 are probes: this role's, as girsa-builder on a scratch Board, and the operator's dry run as norm-operator.
  - As a fixed role: mishmeret-builder 491 and mishmeret-operator 354 newly refused, all [land-role]: other roles'
    sends, judged as the fixed role. 0 newly let through, 0 faults.
  - No newly refused command is a [role-variable] for MISHMERET_LANDING.
- THE FIRST PROJECT: 223,788 triples from 1,371 transcripts. Still running when the verdict went out; the builder's
  4 is its count before today's. Its config does not load through either side's config.py ("mean" is retired,
  in roles[3] and roles[4].on_call). So a wrapper holds it in config.py's cache, each "mean" read as 7200. No
  Bash rule reads that field, and the config's own path, hence its root, is kept. Its counts follow here.

Net code: +166 -22 in mishmeret/*.py (`git diff --numstat d927c822 7e79be62`). R5's search: `patch-id` in mishmeret/
and .claude/ at d927c82 finds no helper, only the guard's list of git verbs and the review skill's text. A scratch
git repository: setup_project.refused uses a temporary folder for a config, not a repository; ref_hook._git is
reused. [land-role]'s new loop reuses role_guard's _expand and _unquote.
