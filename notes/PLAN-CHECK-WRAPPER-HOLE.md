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
   they read it after `nohup`. No rule of its own. THE CHECK RULES TOO (mishmeret-architect's #938 A, which takes the
   review's LOW 1 with it): their reader of a statement's head, `_words`, steps over a runner by RUNNER itself
   (RUN_AT), and `_check_in`'s own clause for check.py goes - one definition of a runner's extent. `pytest; python3
   .claude/check.py -- git push origin main` had passed the check-status rule (0 of Mishmeret's 26,455 commands, the
   architect's count).
5. CHECK.PY'S LOG IS A WRITE (the review's LOW 3). check.py truncates its LOG, and no rule read it: `python3
   .claude/check.py <a file in a hand-over folder> -- true` was let through where `true > <that file>` is refused
   [handover]. write_targets yields it as written content - check.py's first word before its `--` that is not `-n` or
   its N - from each check.py the statement's lead holds (as `_leads` finds env in it; another runner's words are its
   own), so the hand-over rule and the pin rule read it as they read a redirect's target. On the record no LOG names a hand-over folder or a pin (the review's
   count: 141 and 215 runner calls).
2. ONE LIST, WITH A TEST (#913 condition 2). RUNNERS is the list. A test reads every shipped Python file under
   `mishmeret/` for a usage line naming a script that takes `-- COMMAND` (or `-- CMD`), and fails on a script the list
   lacks; its `.sh` and `.ts` files too (#938 condition 3). Today it finds check.py alone; job slots' `slots.py run ... -- CMD` joins the list in that piece's build, and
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
none on the record). And B (#938 condition 2; README's Limits too): a script the guard reads one level into (`bash
push.sh`) is read by no rule but TMUX_SCRIPT behind a wrapper or an assignment - `nohup bash push.sh`, `X=1 bash
push.sh`, and so `check.py -- bash push.sh` - since SCRIPT reads no PREFIX. Its own piece, next after this one (the
reviewer's order, #946).

## The architect's answer (mishmeret-architect's #938; notes/design/check-wrapper-hole-2026-12-16.md, 4c4acfd)

Condition 1 met in shape, not in "every rule": A, the check rules (in this piece, item 1; the verifier agreed, #943,
and it takes LOW 1 with it); B, SCRIPT (named in the limits; its own piece, the reviewer's order #946). Condition 3:
the usage test reads `.sh` and `.ts`. Condition 4 (replacing the review's NOTE 2): rule 45 gives the record's slowest
command under the old guard and the new, against the hook's 15 s.

## The architect's read of the build (mishmeret-architect's #970; notes/design/check-wrapper-hole-build-2026-12-16.md)

Conditions 1-4 met at c67da5c. CONDITION 5, recommended in this piece and taken: THE TAUGHT LINE HOLDS ONE RUNNER. A
check already behind check.py was taught as check.py inside check.py (`wrapped()` wrapped the statement as written),
and this piece newly sends 28 recorded commands to that text. `wrapped()` now steps over each runner at the
statement's head by RUN_AT before it wraps: `check.py -n 8 -- bash x.sh 2>&1 | grep up | cut -c1-80` is taught
`python3 <the shim> -n 5 -- bash x.sh`. A test (three forms, two [piped-check], one [check-status], one check.py in
each taught line) and row w18, RED. On the record (this role's count: a backquoted taught line with `check.py` after
the shim's `-- `, a word of its own): 6912d57 taught it to 10 of Mishmeret's commands and 18 of the first project's;
the same commands judged with condition 5, none, each refused by the same rule, no faults. The architect's two open
items on the guard's time - what Claude Code does past the hook's 15 s, and a bisect of the slowdown on long commands
since the first project's pin of 2026-12-02 (12.3 s there, 44.8 s on main, one process at a time) - are for the
reviewer, not this piece. Its NOTE: `_check_logs` names check.py by a literal beside RUNNERS, right while check.py is
the one runner whose words name a file.

## The code round (e95f25f)

The verifier's interim word on c67da5c (#972: its suite, its 17 rows RED, its rule 45 on Mishmeret, the same 10;
the first project's replay stopped for this round, #974) and LOW 1: two of Python's own spellings were not read -
`python3 -- .claude/check.py -- git push origin main` (Python's `--` before the script) and `python3 -mmishmeret.check
-- git push origin main` (-m attached); none on the record. Taken: an optional `--` before a script after an
interpreter, and -m attached or ending a flag cluster (`-mNAME`, `-Im NAME`, `-ImNAME`: the siblings); check.py's LOG
read behind each (`_check_logs`' filter takes `-mcheck`). In the test's list of runner forms, each refused as the bare
command is; rows w19-w22 (w6 and w15 on their new text). With condition 5 (above): 22 rows, each RED. NOTE 1 (`"$M/
.claude/check.py"`, the give-back's class, older: `"$G/git" push` passes on main too) is not this round's.
RULE 45 AT e95f25f (its decisions against main's from 6912d57's run): "judged 26154: newly refused 10, newly let
through 0, faults 0" and "judged 238868: newly refused 18, newly let through 0, faults 0", the same 28; against
6912d57's, 0 and 0 changed, no faults, on both records. Its times were not compared: it ran two processes, not
beside main's, and the round's patterns are reached only after an interpreter's options (`--`) or at -m. The suite: "397 passed, 5 warnings in 481.58s".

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
(The case: no session has used the hole). The prototype kept `_check_in`'s own clause; #938 A, taken at the build,
changes that (The build).

## The build

BUILT a404efb (items 1-5 and #938 A); then THE ONE PATH SCAN (below), 6912d57. Mutations
(notes/check-wrapper-hole/mutations.json, guard-measure's mutate.py on a snapshot): 17 rows, each RED, the baseline
passed. The suite: "397 passed, 5 warnings in 738.55s".

RULE 45 AT a404efb (main 3f7011b's guard against a404efb's, `decide.py ... each`, the whole of both records):
- Mishmeret: "judged 26154: newly refused 10, newly let through 0, faults 0".
- The first project: "judged 238868: newly refused 18, newly let through 0, faults 0".
All 28 are [piped-check], each a check run piped into `cut`: in Mishmeret this role's own `cd <worktree>; python3
<main>/.claude/check.py -n N -- env -u MISHMERET_CONFIG ... python -m pytest ... | ... | cut ...` (10); in the first
project its operator's `python3 <a pin>/mishmeret/check.py -n 8 -- bash scratch/operator/restart_servers.sh $L 2>&1 |
grep ... | cut ...` (9 commands, each recorded twice, with its cwd and as `cd <tree> && ...`). Each is refused bare by
the old guard, and was let through behind check.py by `_check_in`'s own clause, which read `env -u NAME` as running
NAME and `bash script` as running bash. #938 A reads them as bare, so the cost is the old clause's fault fixed: the
first project's operator meets a refusal on its restart command, and writes its output to a file instead.

THE ONE PATH SCAN. a404efb made the guard slower on the first project's record: per command, old against new, a
median of 0.0039 s and 0.0042 s, the 99th percentile 0.395 s and 0.536 s, the total 7,389 s and 9,482 s; and 31
commands over the hook's 15 s where the old guard had 20 (its slowest, a 36,502-character script, 45.5 s and 73.8 s).
Each rule grew by about a third alike; on one command, each PREFIX reader timed alone was 43% slower, and the same
guard without RUNNER in WRAP was as fast as the old. RUNNER, a separate alternative of WRAP, scanned a word for a path
twice more at every command start (once before `python`, once before the script). The fix writes a runner's head in
two parts: one led by a path (a python, or the script run directly), read in WRAP's own `(?:\S*/)?` scan, and one bare
(a variable, a quoted word, `-m`). `_RUN_HEAD` and RUNNER are built of the same two parts, so they read the same
commands as before (rule 45 below). On that command the readers were then 8% slower
than the old guard's. Mutation rows w1 and w16 take each part out of WRAP, w17 the path out of `_RUN_HEAD`.

RULE 45 AT 6912d57 (main's guard against 6912d57's, the two run side by side again, both records whole):
- Mishmeret: "judged 26154: newly refused 10, newly let through 0, faults 0".
- The first project: "judged 238868: newly refused 18, newly let through 0, faults 0".
The same 28 as at a404efb. Beside a404efb's decisions, line by line, every refusal's text differs only in the guard
copy's own path, but for 4 lines (2 commands, each recorded twice): an in-place edit of a CSV file in the first
project's tree, refused or let through by whether git tracks the file - and main's guard changed the same way between
its two runs, so it is the tree's state, not the build.
Per command, main's guard against 6912d57's:

| | Mishmeret: main | 6912d57 | The first project: main | 6912d57 |
|---|---|---|---|---|
| Total | 504 s | 525 s | 7,399 s | 7,901 s |
| Median | 0.0053 s | 0.0055 s | 0.0038 s | 0.0038 s |
| 99th percentile | 0.232 s | 0.244 s | 0.392 s | 0.431 s |
| Slowest | 5.13 s | 4.61 s | 49.2 s | 65.8 s |
| Over the hook's 15 s | 0 | 0 | 14 | 16 |

THE HOOK'S 15 S (#938 condition 4). The first project's slowest command, a 36,502-character script, is over 15 s
under either guard (49.2 s and 65.8 s); two more cross it under 6912d57 (13.2 s to 18.4 s, 13.2 s to 15.2 s), each a
heredoc of tens of thousands of characters. The over-15 count is noisy: main's guard had 20 in a404efb's run and 14
in this one. What the hook does at its timeout, whether the command then runs or is stopped, this piece did not test.
The cost of a script that long is every PREFIX reader's scan of it, older than this piece; this piece adds 7% to the
total and a third to the slowest command.

## Files

- mishmeret/role_guard.py: RUNNERS, RUNNER in WRAP (in two parts, one path scan: The build), _ARG, RUN_NAMES, RUN_AT in `_words` (`_check_in`'s clause out),
  write_targets' LOG (`_check_logs`); `wrapped()`'s one runner (#970 condition 5); the docstring's limits line.
- tests/test_guard.py: the three cases of #913 condition 3 refused with the bare command's tag, and each probed form
  (the review's 9 more, Python's options, `-- env -S "..."`); the fine forms let through; a quoted script; the check
  rules behind a runner (#938 A); a guard with a second runner (`_guard_with_runners`) read by every rule; a LOG in a
  hand-over folder refused, one in scratch let through, another runner's words no LOG; 40 repeats in time; the
  usage-line test over .py, .sh and .ts.
- README.md: Limits, B.
- notes/check-wrapper-hole/mutations.json: one row per rule, each RED; its entry in
  .claude/skills/mutation-drill/manifest.json (Board #80 A).
- docs/REFERENCE.md: the guard's wrapper lines name the runners and the LOG (README.md has no such line).
- notes/reviews/ESCAPES.md is the verifier's row, at the landing.
