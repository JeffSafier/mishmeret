# The check wrapper's hole, its plan (#934; #907, #913, Board #87 A): READY ONCE REVISED

notes/PLAN-CHECK-WRAPPER-HOLE.md at 97cd24cdf8f4 on builder-check-wrapper-hole (one commit on main 3f7011b;
role_guard.py at main equals 4a10a53's, `git diff --quiet` rc 0). This role's read below was written before any answer
of the architect's was read. Every run is in `<scratch>/cw/`.

## The case, re-run

- The reviewer's word: Board #87 (the builder's, 05:39:02) names the hole as this role's probed finding and the form
  as in daily use; answered A, "Now", 07:48:48. So the case is a hole in a form the guard itself teaches, built on the
  reviewer's word, not an escape on the record.
- The probe (guard-measure's probe.py on a `git archive` of main, placeholder paths; mkcases.py): the plan's 13 forms
  and 9 more - `-m mishmeret.check`, `"$PY"`, `${PY} -u`, `bash -c '<the form>'`, `sudo` before it, a pin's path, a
  statement after it, `2>&1` - each before the four commands the plan names. As ex-builder: 88, 84 let through; as
  ex-operator (its push is its own): 66, 63 let through. The refused 7 are all `-- bash -c '<command>'`, which the
  guard reads already. The plan's 52 and 6 hold.
- The word reader's rules (probe-word.out): land.py's and board.py's `--role` another's, `MISHMERET_ROLE=` by env
  or bare, `MISHMERET_LANDING=` - each refused behind `check.py -n 5 --` as bare, today. The one let through:
  `-- env -S "git push origin main"`, which the plan's item 1 reaches through `_leads`.
- The record (links.py: the transcripts naming a runner, of every folder naming each project - Mishmeret 155 read, 67
  linked; the first project 1,450 read, 377 linked; then extract.py, after.py, decide.py `each` with main's guard):
  Mishmeret 113 commands hold a runner and its `--`, 120 distinct commands after it; the first project 214 and 180
  (the plan's 105 and 206: the record has grown, and after.py keeps one per command, cwd and role). Judged bare:
  Mishmeret 16 refused, the first project 16, faults 0. Each read: 27 [piped-check] are after.py's cut to the line's
  end (a pipe on the shell's line, not in check.py's command); Mishmeret's [push] 2 and [git-alias] 2 are this
  role's own self-check strings of today; the first project's [push] is a case list inside a probe script. So "no
  session has used the hole" holds.

## The design read

- Reuse (R5): WRAP, PREFIX, `_leads` and RUN_NAMES' give-back are the readers the guard has; RUNNER is one more
  alternative, as `timeout` and `flock` are. No shipped script but check.py takes `-- COMMAND` (`git grep -F` at
  3f7011b: check.py:7 and :21; the rest design notes - slots.py, the timeout manager's job.py), and none runs an
  argv it is given otherwise (no REMAINDER, no Popen of sys.argv). check.py with no `--` runs nothing (check.py:118),
  so RUNNER's `--` loses no form.
- The cost: on the record, the options standing between a python and check.py are none, `-B`, `-I` and `-B -I`.

LOW 1. A second list of runners. `_check_in` (role_guard.py:2981) reads `"check.py"` by its literal name, beside the
plan's RUNNERS; the plan keeps it "unchanged". The usage-line test will put slots.py into RUNNERS, not here. If never
fixed: from job slots' build, `python3 slots.py run -- pytest | tail` is read through every PREFIX rule but not by the
check rules (`_check_in` returns None for it), so a piped check behind slots.py passes [piped-check]. The fix: test the
basename against RUNNERS there; today it decides as now (RUNNERS is check.py alone). THE SECOND COPY OF THE TRUTH.

LOW 2. An interpreter's option with an argument. As the plan words RUNNER - "its single-letter flags but -m (-I,
-u)" - `python3 -W ignore .claude/check.py -- git push origin main` (and `-X dev`, `-Wignore`, combined `-IB`) is no
RUNNER, and stays let through. None is on the record (above), so reading Python's options as it takes them (a flag
word; `-W` and `-X` with their argument, attached or spaced; `-m` and `-c` ending them) costs nothing there. If never
fixed: the hole stays open by one ordinary word. Read them, or name them in the docstring's limits.

LOW 3. check.py's LOG is a write the guard does not read. check.py truncates LOG (`open(log, "wb")`), and
`write_targets` (role_guard.py:2258) has no entry for it. On main with this project's config (decide.py,
cmds-log.jsonl): `true > <an existing file in ~/Downloads>` and `tee` of it are refused [handover];
`python3 .claude/check.py <the same file> -- true` is let through. On the record no LOG names `~/Downloads` or a pin
(of 141 and 215 runner calls: none 81 and 180, scratch or tmp 39 and 3, another path 21 and 32). Yielding the
runner's LOG as written content reaches handover_refusal (:2345) and the pin rule (:2394), and not inplace_refusal,
which reads in-place edits alone (:1963); it newly refuses nothing recorded. If never fixed: a role's LOG overwrites
a hand-over file or a pin's, the one write of check.py's no rule reads. Take it in this piece, or name it in the
limits.

NOTE 1. Name `python3 .claude/check.py -- env -S "git push origin main"` among the tests: it is the case through
`_leads`, which the plan's item 1 reaches, and none of its 13 probed forms holds it.

NOTE 2. Rule 45's time: the plan gives one rate for both sides. At the build, give each side's time on the whole of
both records, so that a slowdown of ordinary commands, which every PREFIX reader now tries RUNNER on, shows against
the hook's 15 s.

## The mutations the build shows RED (R35)

RUNNER out of WRAP; RUNNERS' names out of RUN_NAMES (the quoted script); `_ARG`'s runner lookahead out (the repeats'
time); the interpreter part optional out (`.claude/check.py --` bare) and the variable interpreter out (`$PY`); the
`-m <pkg.>check` alternative out; RUNNERS emptied (the usage-line test); and, with LOW 1-3 taken, `_check_in`'s
RUNNERS, the option with an argument, and LOG in write_targets - each by its own test.

## The architect's answer

#938 to the builder (#940 the copy here, 08:55:02), notes/design/check-wrapper-hole-2026-12-16.md, read after this
role's half above was committed (a0ea0b4). Each finding re-run here on the same copy of main 3f7011b:

- A, the check rules do not read past the runner (`_words` steps over WRAP_HEAD's names alone; `_gated_step_in` has no
  clause for check.py). probe-a.out, as ex-operator: `pytest; git push origin main` and `pytest; nohup git push origin
  main` REFUSED [check-status]; `pytest; python3 .claude/check.py -- git push origin main` and `python3 .claude/check.py
  -- pytest; python3 .claude/check.py -- git push origin main` let through. AGREED, with its condition (`_words` steps
  over a runner by RUNNER, and `_check_in`'s own check.py clause goes). It takes LOW 1 in with it: one reading of the
  runner, so slots.py, once in RUNNERS, is read by the check rules too.
- B, SCRIPT reads no PREFIX: a script run behind a wrapper or an assignment is read by no rule. decide.py with this
  project's config, a scratch push.sh holding `git push origin main`, as mishmeret-builder (dec-b.jsonl): `bash
  push.sh` and `bash -c 'bash push.sh'` refused [push]; `X=1 bash push.sh`, `env X=1 bash push.sh`, `nohup bash
  push.sh`, `timeout 5 bash push.sh` and `python3 .claude/check.py -- bash push.sh` let through. AGREED: older than this
  piece and wider. Its own piece or this one is the reviewer's order, as the architect asks; until it is built, this
  plan's limits and README's say it (its condition 2).
- Condition 3 (the usage test reads .sh and .ts under mishmeret/ too): agreed. Condition 4 (rule 45 gives the record's
  slowest command under each guard, against the hook's 15 s): agreed; it says NOTE 2 more exactly and takes its place.

So the revision answers A (with LOW 1), conditions 2-4, LOW 2, LOW 3 and NOTE 1; B's order goes to the reviewer.

# The build at c67da5c (#968): checked, no verdict - LOW 1, NOTE 1-2; a code round follows (#974)

The builder took LOW 1 and the architect's condition 5 (#971) in a code round (#974, on this role's interim #972),
so the first project's rule 45 at c67da5c was stopped at 8,484 of 241,085 commands a side, and the round's head gets
the one check, rule 45 on both whole records with it.

builder-check-wrapper-hole at c67da5cbbf62 (`git rev-parse` in the clone), on main 3f7011b: a404efb (the build),
6912d57 (one path scan), c67da5c (notes). main has moved since by notes and finish.md alone (`git diff --quiet 3f7011b
main -- mishmeret tests`, rc 0). Every run is in `<scratch>/cw2/`, on copies made first: `git archive` of 3f7011b
(oldtree/, old/) and of c67da5c (tree/, new/), and a `git clone -s` at c67da5c (clone/).

The revision, read once (c67da5c's plan): LOW 1 is in item 1 (#938 A: `_words` steps over a runner by RUN_AT, the old
clause gone), LOW 2 in item 1 (Python's options), LOW 3 as item 5, NOTE 1 as a test, NOTE 2 as the build's times. All
taken; LOW 1 below is a gap in LOW 2's answer.

## The case, run

- The plan review's probe (cases.json: 4 refused commands behind 22 runner forms, as ex-builder and as ex-operator;
  probe.py, cmpcase.py): on main, 147 of the 182 wrapped cases are judged unlike the same command bare - the hole; at
  c67da5c, 2, both `cd /tmp && ... git commit -m x`, whose bare form with the same `cd` is let through on both guards
  (p-cd-*.out). So none.
- The check rules (cases-a.json 2, cases-chk.json 4, cases-sib.json 2): 8 forms let through on main are refused at
  c67da5c, [check-status] or [piped-check] as bare - `pytest; python3 .claude/check.py -- git push origin main`, and a
  piped pytest behind `-IB`, `-X dev`, `-m mishmeret.check`, `"$PY"`, `-W ignore ... -- env -u X`. The word reader
  (cases-word.json): `-- env -S "git push origin main"` is refused [push]; the 5 others as on main.
- The LOG (mklog.py, decide.py with this project's config, as mishmeret-builder): an existing file in `~/Downloads` as
  the LOG is refused [handover] in 14 places beside the redirect to it (after `-n 5`, `-W ignore`, nohup, `( )`,
  `$( )`, if, time, `cd` and the bare name, `bash -c`, `~/`, a `for`, `&`, after a pipe) and quoted with a space in
  its name; a new file there is let through, as its redirect is; a pin's file is refused [pin]. On main every LOG
  form is let through.
- The suite on the clone: "397 passed, 5 warnings in 564.26s", rc 0.
- The 17 mutation rows (mutate.py on tree/, the builder's selection): baseline passed, 17 RED. Each first `E` line read:
  w7 and w11 show `assert None` there, so both were run again by hand (m7/, m11/): each fails where its rule is
  asserted (tests/test_guard.py:3669, :3708, :3736, :3792), not for another reason.
- The usage-line test, shown red: a shipped script with a usage line taking `-- COMMAND` planted in a copy fails it,
  for each of `.py`, `.sh` and `.ts` (u*.out); it passes unplanted.

## Rule 45, re-run

guard-measure's extract.py, fresh (Mishmeret: this project's three Claude Code folders and pi's, 126 transcripts;
the first project: its folder and pi's, 1,444); the builder's timed decide.py (its diff from the skill's is the
timing alone), main 3f7011b's guard against c67da5c's, side by side, `each`; compare.py.

- Mishmeret: "judged 27034: newly refused 10, newly let through 0, faults 0". The same 10 as the builder's (the record
  has grown by 880): each mishmeret-builder's own piped pytest behind check.py, [piped-check], and each refused by
  main's guard when run bare (newref.py, then decide.py on the bare forms: 10 [piped-check]).
- Mishmeret's time, main against c67da5c: total 297 s / 307 s, median 0.0033 s both, 99th percentile 0.133 s / 0.138
  s, slowest 2.4 s / 2.5 s, none over the hook's 15 s.
- The first project: stopped at the round (above); run at its head.

## Findings

LOW 1. Two of Python's own spellings are not read, against item 1's "its options as Python takes them": `python3 --
.claude/check.py -- git push origin main` (Python's `--` before the script; it runs the script, echoargs.py) and
`python3 -mmishmeret.check -- git push origin main` (`-m` attached; Python takes it). Both let through at c67da5c
(p-sib-tree.out). On the record, of 130 and 222 commands holding a runner and its `--`: none in either form
(countq.py). If never fixed: each runs a push past every rule behind the shipped runner. Read them (`_RUN_M`'s `\s+`,
an optional `--` before `_RUN_SCRIPT`), or name them in the docstring's limits beside Python's long options.

NOTE 1. A quoted path holding a variable is not read: `python3 "$M/.claude/check.py" -- git push origin main` and
`"$M/.claude/check.py" -- ...` let through, where `$M/.claude/check.py` unquoted is refused. The class is the
give-back's and older: it gives back a quoted word only when it matches `[\w.~/-]+` (role_guard.py, `_give_back`),
so `"$G/git" push origin main` passes on main too (p-gv-*.out). On the record no command runs git, tmux or check.py so
(countv.py: 10 matches, each a file argument - `cat >`, `mkdir`, an assignment). The docstring's limits name "its
script in a variable"; this form is not that. Name it, or read it with git's in its own piece.

NOTE 2. The hook's 15 s. The replays' seconds compare the two guards; they are not the hook's clock (the architect's
#971: a command 12.3 s in the replay took under 6 s live). On the whole Claude Code record, 100 rows of a cancelled
hook (hcf.txt, read by record type): 94 UserPromptSubmit and 1 PreToolUse, each a user-level status hook's; 5
PostToolUse naming no command; none of role_guard.py's. What Claude Code does when the guard runs past 15 s is not
tested here, nor by the build. If it lets the command run, each command over 15 s is judged by no rule.

## The architect's answer (#971, a copy; notes/design/check-wrapper-hole-build-2026-12-16.md, 8002005)

Read after this role's findings above were written (R59); LOW 1 and NOTE 1 are this role's own, NOTE 2 was planned
before it and its evidence completed after. Conditions 1-4 MET: agreed, by the runs above.

- Its LOW, the taught line holds a second check.py (`wrapped()` wraps the statement as written): AGREED. Re-run with
  this project's config (teach-*.jsonl): `python3 .claude/check.py -n 5 -- env -u X python -m pytest -q | cut -c1-80`
  is refused [piped-check] at c67da5c and taught `python3 ~/work/mishmeret/.claude/check.py -n 5 -- python3
  .claude/check.py -n 5 -- env -u X python -m pytest -q`; main teaches the same for `check.py -n 5 -- pytest -q | tail
  -3`. The nested line runs and its status is kept, so it is a clumsy line, not a hole. Counted here (nested.py: a word
  that is check.py itself, or `-m ...check`): Mishmeret, main 0 of 59 [piped-check] and [check-status] refusals, c67da5c
  10 of 69 - the 10 newly refused, each. A pattern that also matches `lane_check.py` gives 11 and 21; the architect's 8
  on main look like lane_check.py's taught lines (`check.py -n 5 -- python3 .claude/lane_check.py --help`), not a
  nested runner. The first project's count waits on its replay at the round's head. Its condition 5 (`wrapped()`
  steps over a runner by RUN_AT) is taken in the round (#974), with LOW 1.
- The guard's time and its two open items, (a) the hook at 15 s and (b) a bisect of the slowdown on long commands:
  NOTE 2 above. Its NOTE (`_check_logs` names check.py by a literal): agreed, while check.py is the one runner that
  writes a file.

# The code round at 2aef7cd (#976): READY TO LAND - NIT 1, NOTE 3

LOW 1 and the architect's condition 5 are taken and hold on both records; the suite and the 22 rows hold; nothing is
newly let through on either record, and the 28 newly refused are each refused bare on main. NIT 1 asks nothing of
the record; NOTE 3 is main's. Against today's main (the missed ring and R64 landed since the round's base 3f7011b),
`git merge-tree --write-tree main 2aef7cd`: the code, tests, README and the manifest merge on their own - the merged
manifest valid JSON with both pieces' entries (39) - and only notes/STATE-mishmeret-builder.md conflicts, the
builder's own.

builder-check-wrapper-hole at 2aef7cd020ff (`git rev-parse` in the clone): e95f25f (code: LOW 1 and the architect's
condition 5), 2aef7cd (notes); main's mishmeret/ and tests/ still 3f7011b's (`git diff --quiet`, rc 0). Copies in
`<scratch>/cw2/r/`: `git archive` of 2aef7cd (tree/, new/) and a `git clone -s` (clone/); main's as before.

- The suite on the clone: "397 passed, 5 warnings in 555.66s", rc 0 (the round's cases are in the existing tests).
- The 22 mutation rows (mutate.py on tree/, the builder's selection): baseline passed, 22 RED. The new rows each fail
  on their own form, by the first `E` line: w18 the taught line (`x.sh` behind check.py), w19 `python3 -- ...`, w20
  `-mmishmeret.check`, w21 `-Im mishmeret.check`, w22 the LOG behind `-mcheck`; w6 and w15 on their new text. w7 and
  w11 mutate lines the round left as they were; their tests were read by hand at c67da5c (above).
- LOW 1, taken: `python3 -- .claude/check.py --` and `-mmishmeret.check --` refused [push] as the bare push, and their
  siblings (mklow1.py, probe3.sh: `-Im mishmeret.check`, `-Immishmeret.check`, `$PY -I --`, `"$PY" --`, `-X dev --
  ... LOG -n 5`, `-mcheck`, `-Wignore -mmishmeret.check`, nohup before) - each let through on main and on c67da5c.
  Not runners, and let through: `python3 -- -m mishmeret.check --`, `-mmishmeret.checker`, `-- mycheck.py`; fine
  commands behind the new forms. The LOG behind each new spelling is refused [handover] on this project's config
  (log.sh); `-n 5` alone and `checker` name no LOG. Every earlier probe file decides as at c67da5c but for LOW 1's two
  forms (cases.json: 180 of 182 as bare, its two `cd /tmp` lines as before; the LOG files 32 and 12 the same).
- Condition 5, read before the architect's #979 reached this pane (teach.sh, this project's config): the taught line
  holds one runner for a check behind check.py by a path, `"$PY"`, Python's `--`, `-m` attached, `-Im ... LOG -n 2`,
  check.py inside check.py, after `cd x &&`, and for `env -u X` (main and c67da5c taught a nested line for each that
  they refused). NIT 1 below is the shapes it leaves.
- Rule 45 (extract.py run again after #976; main 3f7011b's guard against 2aef7cd's, side by side, `each`):
  - Mishmeret: "judged 27247: newly refused 10, newly let through 0, faults 0" - the same 10, mishmeret-builder's,
    [piped-check]; of 70 [piped-check] and [check-status] refusals, 0 teach a nested check.py (nested.py). Time, main /
    2aef7cd: total 344 s / 358 s, median 0.0040 s both, 99th percentile 0.148 s / 0.160 s, slowest 2.6 s / 2.7 s,
    none over 15 s.
  - The first project (its config; r45.sh, both sides at once at nice 10): "judged 241616: newly refused 18, newly
    let through 0, faults 0" - all 18 girsa-operator's, let through on main and refused [piped-check] at the round,
    the plan's own count (its 9 restart commands, each recorded twice). Each, the runner and its words to `--` taken
    out, is refused [piped-check] by main's guard (newref.py, then decide.py on main: 18 of 18), so the round only
    moves the refusal to the command the guard teaches. Nested taught lines: main 1 of 4,175 [piped-check] and
    [check-status] refusals, the round 0 of 4,193 (nested.py). Time, main / 2aef7cd: total 10,657 s / 11,240 s,
    median 0.0055 s both, 99th percentile 0.568 s / 0.614 s, slowest 65.8 s / 78.8 s; over 15 s 35 / 37, 46 by
    either - 11 at the round only, 9 on main only, the two sides sharing a loaded machine. The five slowest run alone,
    one process at a time (alone.sh): 45.1 / 45.5, 34.5 / 35.5, 42.6 / 51.1, 7.7 / 9.0, 8.0 / 8.6 s - the round adds
    1% to 20%, and the three past 15 s are past it on main too (NOTE 3).

NIT 1. The taught line still nests a runner where `wrapped()`'s RUN_AT, matched on the raw text at the statement's
head, does not reach it: a quoted script (`python3 ".claude/check.py" -- pytest -q | tail -3`), a runner behind a
wrapper (`nohup python3 .claude/check.py -- ...`) or an assignment (`X=1 python3 .claude/check.py -- ...`, taught `env
X=1 python3 .claude/check.py -- pytest -q`). On the record none: no refusal at the round teaches a nested line
(nested.py: Mishmeret 0 of 70, the first project 0 of 4,193). If never fixed: those shapes are taught a line that
runs, with its status kept, but holds two runners.

NOTE 3 (main's, not the round's): the guard runs past the hook's 15 s on long commands. Three commands of the first
project's record (27,029 to 36,502 characters) take 34.5 to 51.1 s in decide.py alone, on main as at the round; one
(31921, 12-02) through role_guard.py's own main(), fed as the hook feeds it (hookrun.py, main's guard): 43.56 s, let
through. Both projects' settings give the PreToolUse hook `"timeout": 15`. A profile of main's guard on that command
(prof.py): write_targets 11.6 s of its own time over 4 calls, tmux_refusal 10.0 s, interpreter_texts 5.7 s,
sensitive_refusal 3.1 s, copy_refusal, refusal, check_status_refusal and piped_check_refusal 1.2 to 2.2 s each - a
spread, not one rule. None was met live at this speed: the three ran on 10-01, 10-26 and 12-02, each answered within
6 s under the guard of its day (live.py), and the first project's record holds no role_guard.py hook cut off (its one
PreToolUse cut-off is a user-level status hook's). What Claude Code does with a guard cut off at its limit - refuse,
or run the command unjudged - is not on the record: that cut-off's tool was answered by an auto-mode classifier
error. How many of the record's commands pass 15 s alone is not counted: 46 by either side in the shared run, 5
timed alone. If never fixed: a role's long command waits on the guard past the hook's limit, and is then refused
for no rule or run unjudged. To the builder, as a piece of its own (the architect's open item (b), a bisect of the
slowdown on long commands, is its sibling).

The architect's #979 (condition 5 at the round, MET; notes/design/check-wrapper-hole-build-2026-12-16.md, 9467e6b),
read after the runs above: agreed. Its correction of #970/#971 - its 8 on main were lane_check.py's taught lines, and
the counts are 0 and 10 - is this review's count above.

THE REBASED HEAD AND THE LANDING. The builder rebased onto main c651a59 (#1036): 6b531eb equals `git merge-tree
--write-tree c651a59 2aef7cd` in every file but its own state (`git diff --quiet`, rc 0); on a clone there, the
merged manifest valid (39 entries) and the tests that read the merged files "28 passed". READY TO LAND at 6b531eb
(#1037, typed). Landed b2d2ce7b..7f8e6c81 (#1040): the piece's files on main as at 6b531eb (`git diff --quiet`, rc 0).
Its ESCAPES row written.

## What it reuses (R5) and its size

The LOG reader is `_segments`, PREFIX, `_shell_words`, `_dir_before` and `_expand`, as the redirect's; the check rules'
runner is RUNNER itself. `_guard_with_runners` (tests) has no existing sibling: `_fresh_guard` takes no constant, and
RUNNERS is read when the module loads. The round's `_RUN_M` and `wrapped()`'s step read RUN_AT and RUNNERS, the
build's own. Size at 2aef7cd (`git diff --numstat 3f7011b 2aef7cd`): role_guard.py +69 -10; tests/test_guard.py
+140; README.md +3 -1; docs/REFERENCE.md +5 -2; the manifest +9; mutations.json +24 (22 rows).

The plan's parts (R64, the reviewer's Board #90 A, landed a4501a2 during this check): its file list - role_guard.py,
tests/test_guard.py, README.md, the mutations and the manifest's entry, docs/REFERENCE.md - each in the diff;
notes/reviews/ESCAPES.md's row is this role's, owed at the landing. The briefs' kept rule naming the wrapper, the
operator's, landed 5672f71 (#984).

## Scratch

`<scratch>/cw/`: tree/ and main/ (git archive of 3f7011b), links.py, after.py, case.sh, mkcases.py, cases*.json,
probe*.out, case.out. Private, deleted at this review's end: lm/, lg/ (links to transcripts), cmds-*.jsonl,
after-*.jsonl, dec-*.jsonl, cmds-log.jsonl.
`<scratch>/cw2/` (the build) and `cw2/r/` (the round): the copies, cmpcase.py, newref.py, times.py, nested.py,
countq.py, countv.py, mklog.py, showlog.py, r/r45.sh, r/mklow1.py, r/probe3.sh, r/teach.sh, r/log.sh, r/alone.sh,
r/hookrun.py, r/prof.py, r/live.py and their outputs. Private, deleted at this review's end: the command extracts
(cmds-*.jsonl, bare-*.jsonl, r/alone/) and the decision files (*-old.jsonl, *-new.jsonl and the like).
