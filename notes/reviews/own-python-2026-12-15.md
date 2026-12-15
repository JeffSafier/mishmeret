# Mishmeret's own Python for its gate (operator-own-python, 422d3a6) - mishmeret-verifier

mishmeret-operator's message #591 (2026-12-15 15:43): a check before a landing. Branch operator-own-python, head
422d3a65073065f5b621054fe1aa82ca165499e7 (`git rev-parse`), two commits on 12b9d5f (`git merge-base`):
- c51f9bc (code): the config's `"python": ".venv/bin/python"`, `.gitignore` `.venv/`, README (Getting started; "Next"),
  the builder's and the operator's briefs;
- 422d3a6 (notes): the monthly audit (Board #79 A) in the operator's and the architect's briefs.

Checked once, on `git clone -s` copies at 422d3a6 in `<scratchpad>/c591/` (`git rev-parse HEAD` in each): clone/ (the
suite), old/ (the Board page tests on the old gate Python). Read: both commits' whole diff; at the pin c952da3,
land.py's project_python, run_pytest, _frozen_gate and land()'s order, config.py's load, expand, main_clone and SHELL,
agents-lib.sh's PY, agents.sh's start lines, finish_hook.py's `--next`, the shim's config, and the watch's plist. Not
read: the rest of the pin.

THE CASE (R1): it occurs. Main's config names no `python` (`grep -n python .claude/mishmeret.json`: none), so
land.py's gate runs `sys.executable` (project_python, land.py:174-176), and the briefs start land.py with the first
project's venv. This role's own commits today ran so (V196, `~/work/sefer-digitization-pipeline/venv/bin/python
.claude/land.py commit`). The audit's finding 2 (notes/design/audit-2026-12-15.md:52-67).

THE SUITE at 422d3a6 on the new venv, as the builder's brief now runs it (`env -u MISHMERET_CONFIG -u MISHMERET_AS -u
CLAUDE_PROJECT_DIR ~/work/mishmeret/.venv/bin/python -m pytest tests/ -q -rs -p no:cacheprovider` in clone/): **373
passed, 8 skipped**, rc 0, in 601.97 s. All 8 skips are `could not import 'playwright.sync_api'`.

VERDICT: NOT YET. One MEDIUM.

## MEDIUM 1: the new venv drops the Board page's 8 tests from every gate, and the compare cannot see it

The venv holds pytest alone (`pip list`: pytest 9.2.0, iniconfig, packaging, pluggy, Pygments, pip). tests/test_board.py
takes playwright by `pytest.importorskip("playwright.sync_api")` in six tests (`:636`, `:707`, `:804`, `:841`, `:895`,
`:2187`), 8 ids with their parameters.
- On the new venv: the 8 skip (the suite above).
- On the old gate Python, the first project's venv (pytest 9.2.0, playwright 1.65.2), in old/, `-k` the six names:
  **8 passed**, rc 0, in 25.51 s.
- WHY THE GATE CANNOT SEE IT: land.py runs main's gate beside the branch's with the same project_python(). From this
  landing on, both sides skip the 8, so `compared()` finds no id lost.
- IF NEVER FIXED: no landing runs the Board page's tests again (the corners, the pills, the old-corner amber, the copy
  on selection). A page regression lands green. The audit's finding 3, sent to the builder (#592), changes the
  server's whole-record reads.
- THE FIX (not run here: it installs into the main clone's venv, the operator's): playwright in the venv at the old
  Python's version, `.venv/bin/python -m pip install playwright==1.65.2`; README's sentence says "pytest and
  playwright". Browser builds are already in the user's playwright cache (`ls ~/Library/Caches/ms-playwright`:
  chromium-1234 and -1255, among others). Whether 1.65.2 finds its build there is to be seen by running the 8.

## LOW 1: a branch made before this landing, run by `python3` as the briefs now say, gates on a Python with no pytest

land.py reads the config once, at import (`_CFG = config.load()`, land.py:62; config.load reads a file "once per
process and path"). A branch made before this commit has no `python` in its worktree's config, so project_python()
returns `sys.executable`; and `land` loads the config before its rebase, so its gate does too.
- Probed: the pin's `land.project_python()` under this role's worktree config (main's, no `python`) and `python3`:
  `/opt/homebrew/opt/python@3.15/bin/python3.15`; `python3 -m pytest --version`: rc 1, "No module named pytest".
- IF NEVER SAID: the builder (builder-wrapper-hole, made before this) follows its new brief, and its next code
  commit's `--tests`, or its landing's gate, is refused for a missing pytest, not for its code.
- THE FIX, words only: the message that announces the landing says to rebase onto main before the first `python3
  .claude/land.py` code commit or landing; or to run that one with `MISHMERET_PYTHON=~/work/mishmeret/.venv/bin/python`
  (config.load applies `MISHMERET_<FIELD>` to a str field), or with the old Python.

## NOTE 1: the field's two readers take two bases

project_python() reads `python` from the main clone; config.SHELL from the config's root (question 1). Every path on
the record runs from the main clone, so they agree today. If it is ever needed, config.SHELL can expand `python` from
`main_clone(root())` as land.py does: Mishmeret's code, the builder's lane.

## NOTE 2: three readers still say "a Python with pytest, as the builder's brief names it"

The builder's brief now names `python3` and the main clone's venv. notes/BRIEF-mishmeret-verifier.md:43,
notes/BRIEF-mishmeret-architect.md:41 and .claude/commands/finish.md:33 still say "a Python with pytest"
(`git grep -n` at 422d3a6). Not wrong, since a notes commit runs no test, but each now points at a sentence the
builder's brief no longer holds. notes/STATE-mishmeret-architect.md:25 still names the first project's venv: the
architect's own file, one of the audit's three.

## NIT 1

notes/BRIEF-mishmeret-builder.md: the new suite line is 152 characters wide (the file had 2 lines over 120, now 3).

## Checked and sound

- The config loads under the pin's config.py (`config.py --shell` under clone/'s config: rc 0).
- `.venv/` is ignored; the venv's base is Homebrew's python@3.15 3.15.2 (`pyvenv.cfg`), the Python the watch ran as
  `python3` (its plist's PATH under `env -i`: `/opt/homebrew/bin/python3`, 3.15.2).
- README's "Next" loses a piece that landed (5586679, 12-09, as the audit says).
- 422d3a6: the monthly audit's two lines are notes only; not compared with the architect's #589.
- R5: no second way to choose a Python. The config's existing `python` field and project_python() are used.
- Net code lines: 0 in mishmeret/; the config +1.
- When the fix lands, the audit's finding 2 is an escape (R61), and this role adds its row to notes/reviews/ESCAPES.md.

## The operator's three questions

(1) Who runs `$PY` from a worktree or a copy. `MM_PYTHON` is the config's `python` expanded from the config's root
(config.SHELL, `expand`), not the main clone. Probed: `config.py --shell` under the clone's config gives
`MM_PYTHON=<scratchpad>/c591/clone/.venv/bin/python`, a path that is not there. Every reader on the record runs it
from the main clone:
- the watch: its plist runs `~/work/mishmeret/agents.sh --watch`;
- each role agents.sh starts: its start line is `cd '$DIR' && ... claude` (agents.sh:51, :131, :138), `DIR="$MM_ROOT"`,
  so the session's project folder is the main clone, and the shim sets the main clone's config. So finish_hook.py's
  `agents.sh --next` (:98) gets the main clone's too;
- the Board's Start (board_server.py:989) runs under the server, started from the main clone.
Not covered: `bash agents.sh` typed by hand in a worktree, and a session started by hand in a worktree, whose finish
runs `--next` from there. Each then fails at its first `"$PY"` (no such file); before, `PY` was `python3`.

(2) The frozen gate. project_python() takes `config.main_clone(config.root())` in the land.py process (land.py:177);
_frozen_gate copies the main tree and runs run_gate in the copy with that process's Python. So the copy's gate runs
the main clone's `.venv/bin/python`. The copy also holds `.venv/` (`cp -c -R` of the whole tree); pytest's
`norecursedirs` default (`.*`) keeps it out of collection.

(3) Other readers of `python` at the pin (`grep -rn` over mishmeret/ and .claude/, tests left out): config.py:47 (the
field), :94 (OPTIONAL), :453 (SHELL), land.py:170-180 (project_python), agents-lib.sh:23 (PY). No other.

# The round (#595) at ad215eec22e3 - checked once

One commit on 422d3a6 (`git log`), notes and docs only: README, the four briefs, .claude/commands/finish.md. The
MEDIUM's fix is in the main clone's untracked venv. Checked on a `git clone -s` copy, `<scratchpad>/c595/`, at ad215ee
(`git rev-parse HEAD`).

VERDICT: READY TO LAND at ad215ee.

- MEDIUM 1, closed. The venv holds playwright 1.65.2 and greenlet 3.5.6 beside pytest 9.2.0 (`pip list`). THE SUITE at
  ad215ee on it, as the builder's brief runs it, with `-rs`: **381 passed**, 0 skipped, rc 0, in 537.64 s (422d3a6's
  run: 373 passed, 8 skipped). README's line installs both and `playwright install chromium`.
- NOTE 2, closed: the verifier's and the architect's briefs and finish.md say `python3 .claude/land.py commit` with
  the gate on the config's `python`. The architect's state is its own (told, the operator says).
- LOW 1: words in the landing's notice to every role, as #595 says; not seen here until it is sent.
- NIT 1: the builder's brief is wrapped. finish.md's new line is 149 characters wide (`git diff -U0` of the round,
  `awk length`), though #595 says it was wrapped. It does not hold the landing.
- Run in low resource mode (#598, 16:13): the suite was started at 16:05, before it, and was let finish.
