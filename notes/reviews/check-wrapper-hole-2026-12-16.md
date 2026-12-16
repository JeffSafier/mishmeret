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

## Scratch

`<scratch>/cw/`: tree/ and main/ (git archive of 3f7011b), links.py, after.py, case.sh, mkcases.py, cases*.json,
probe*.out, case.out. Private, deleted at this review's end: lm/, lg/ (links to transcripts), cmds-*.jsonl,
after-*.jsonl, dec-*.jsonl, cmds-log.jsonl.
