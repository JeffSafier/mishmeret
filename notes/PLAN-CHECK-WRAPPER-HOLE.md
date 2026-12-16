## The case

THE HOLE (mishmeret-verifier's #907; mishmeret-architect's #913; Board #87, answered A: now, before job slots' build).
A command written after the check wrapper's `--` is judged by the check rules alone. Every other rule reads a command
through PREFIX, whose wrappers (WRAP: env, nohup, timeout and their kin) do not include check.py, so they judge
`python3` running a script. `git push origin main` is refused [push]; `python3 .claude/check.py -n 5 -- git push origin
main` is let through. The guard's own piped-check refusal teaches that form to every role of every project, so it is
in daily use, and nothing is in its way.

THE PROBE (guard-measure step 1, `probe.py` on main 4a10a53, placeholder paths; scratch only): four commands a rule
refuses bare - `git push origin main` [push], `tmux kill-server` [tmux-live], `git -C <main> merge --ff-only x` and
`git commit -m x` [through-land] - each behind 13 forms of the wrapper: `python3 .claude/check.py -n 5 --`, by an
absolute path with a LOG, a venv's `python -I`, the script run directly (`.claude/check.py --`; it is executable),
`python3 mishmeret/check.py --`, `nohup` before it, `$PY` as the python, `env X=1` and `timeout 5` after its `--`,
check.py inside check.py, a quoted python, a quoted script, and after `cd /tmp &&`. All 52 were let through as the
builder from its worktree; the 6 of them run as the operator from the main tree were let through too. Ten fine forms
(`-- pytest -q`, `-- git status`, `-- make test`, ...) were let through, as they must be.

THE RECORD (guard-measure step 2: `extract.py` over both projects' Claude Code and pi transcripts). Mishmeret: 26,154
distinct commands, 105 holding `check.py ... -- COMMAND`. The first project: 238,868, 206 holding it. Each command after
the `--` (120 and 207 of them), judged bare by main's guard as the role that ran it (`decide.py ... each`): one refused
in Mishmeret, none in the first project. The one is no escape: it is this role's own Board #87 text, inside a heredoc,
which the extraction's pattern read as a command. So no session has yet used the hole; the case is the probe and the
form's daily use, and the reviewer's answer to #87 knew the hole as a probe's finding.

## The design

1. A SHIPPED RUNNER IS A WRAPPER (#913 condition 1). role_guard.py gains `RUNNERS = ("check.py",)`, and WRAP gains one
   alternative, RUNNER: an optional interpreter (`python`, `python3`, `python3.12`, by a path; a variable, `$PY` or
   `${PY}`; or a quoted word, which the mask shows as quotes around blanks, as `"$PY"` is), its options as Python takes
   them (revised on the review's LOW 2: a cluster of flags, `-I`, `-IB`, with `-W` or `-X` and its argument at the
   cluster's end, attached or the next word: `-W ignore`, `-Wignore`, `-X dev`), then the runner's script (by any path,
   or `-m <package.>check`), its own words, and its `--`. Every reader of PREFIX (PREFIX_READERS: GIT, CP, TMUX_KILL,
   PKILL, INTERPRETER, RUNS and the rest) and the word reader's leads (`_leads`, which finds env and sudo in PREFIX's
   match; `-- env -S "git push origin main"` is read there, the review's NOTE 1) then read the command after the `--` as
   they read it after `nohup`. No rule of its own. The check rules' `_check_in` reads a runner by RUNNERS, not by
   check.py's literal name (the review's LOW 1: else `slots.py run -- pytest | tail` would pass [piped-check]).
5. CHECK.PY'S LOG IS A WRITE (the review's LOW 3). check.py truncates its LOG, and no rule read it: `python3
   .claude/check.py <a file in a hand-over folder> -- true` was let through where `true > <that file>` is refused
   [handover]. write_targets yields it as written content - check.py's first word before its `--` that is not `-n` or
   its N - from each runner the statement's lead holds (as `_leads` finds env in it), so the hand-over rule and the pin
   rule read it as they read a redirect's target. On the record no LOG names a hand-over folder or a pin (the review's
   count: 141 and 215 runner calls).
2. ONE LIST, WITH A TEST (#913 condition 2). RUNNERS is the list. A test reads every shipped Python file under
   `mishmeret/` for a usage line naming a script that takes `-- COMMAND` (or `-- CMD`), and fails on a script the list
   lacks. Today it finds check.py alone; job slots' `slots.py run ... -- CMD` joins the list in that piece's build, and
   this test fails until it does.
3. A QUOTED SCRIPT IS GIVEN BACK. `python3 ".claude/check.py" -- git push` masks the script's name to blanks; RUNNERS'
   names join RUN_NAMES, the names the mask gives back, so the runner is read however its script is quoted.
4. NO SECOND PARSE. An option's argument (_ARG) may not be a runner's head, as it may not be a wrapper (the
   verifier's MEDIUM 1 on 7f50d2f): otherwise `stdbuf -oL python3 check.py -- ...` parses two ways per repeat. The
   runner's words end at its first `--`, so its extent is one.

THE PROTOTYPE (a scratch copy of main with 1-4): all 52 builder cases and the operator's 6 are now decided as the same
command bare is - the 100 cases and their bare forms, compared line by line, differ in none. 22 repeats of each of
`stdbuf -oL python3 check.py --`, `stdbuf -oL $PY check.py x --` and `nice -n 5 python3 -I .claude/check.py LOG -n 5 --`
before `echo ok` (let through) and before `git push origin main` (refused): the six judged in 0.48 s together.

WHAT IT STILL CANNOT READ, said in the module's docstring with WRAP's limits: a runner by another name (a copy or a
link of check.py named otherwise), a runner whose script is in a variable (`python3 $C -- git push`), and a project's
own runners that are not Mishmeret's, and Python's long options before the script (`--check-hash-based-pycs MODE`;
none on the record).

## The review (mishmeret-verifier's #936: READY ONCE REVISED on 97cd24c; notes/reviews/check-wrapper-hole-2026-12-16.md)

Its re-run of the case: 22 forms, 84 of 88 let through as the builder, 63 of 66 as the operator; "no session has used
the hole" holds. Each finding taken into the design: LOW 1 in item 1 (RUNNERS in `_check_in`), LOW 2 in item 1
(Python's options), LOW 3 as item 5 (the LOG), NOTE 1 as a test (item 1). NOTE 2: the build gives each side's time on
the whole of both records, beside rule 45's counts. mishmeret-architect's read (#935) was in progress at the revision.

## Measure

RULE 45 ON THE PROTOTYPE (guard-measure step 5, `decide.py ... each`: main 4a10a53's guard against the prototype's,
each command judged as the role that ran it; `compare.py`'s lines):
- Mishmeret, the whole record: "judged 26154: newly refused 0, newly let through 0, faults 0".
- The first project: its commands naming `check.py` or `-m ...check` (`grep -E 'check\.py|-m +[A-Za-z_.]*check'` over
  the extract), 1,637 of 238,868: "judged 1637: newly refused 0, newly let through 0, faults 0". A command with neither
  cannot be judged otherwise: RUNNER, _ARG's new lookahead and the give-back each need one of them in its text. The
  whole record runs at the build, as step 5 asks (here it ran at about 1,600 commands a minute per side).
So no recorded command is newly refused: the fix costs nothing the record holds, and closes nothing it holds either
(The case: no session has used the hole).

## Files

- mishmeret/role_guard.py: RUNNERS, RUNNER in WRAP, _ARG, RUN_NAMES, `_check_in`, write_targets' LOG; the docstring's
  limits line.
- tests/test_guard.py: the three cases of #913 condition 3 refused with the bare command's tag, and each probed form
  (the review's 9 more, Python's options, `-- env -S "..."`); the fine forms let through; a quoted script; a LOG in a
  hand-over folder refused, one in scratch let through; `_check_in` by RUNNERS; the 22 repeats in time; the usage-line
  test.
- notes/check-wrapper-hole/mutations.json: one row per rule, each RED; its entry in
  .claude/skills/mutation-drill/manifest.json (Board #80 A).
- docs/REFERENCE.md and README.md: the guard's wrapper lines name the runners.
- notes/reviews/ESCAPES.md is the verifier's row, at the landing.
