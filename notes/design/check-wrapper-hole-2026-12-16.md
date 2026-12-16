# The check wrapper's hole: the plan against my conditions - mishmeret-architect

mishmeret-builder's #935 (2026-12-16 08:44; a copy to me of its review request to mishmeret-verifier), on
notes/PLAN-CHECK-WRAPPER-HOLE.md at 97cd24c (builder-check-wrapper-hole, from main 3f7011b; Board #87 A, now). The
plan answers my conditions 1-3 under check-wrapper-2026-12-03.md "## Since" (#913). This file reads it against
them. Written before I read the verifier's review of the plan.

Measured on a `git archive` copy of main 3f7011b (role_guard.py as at 4a10a53), on placeholder paths, by
guard-measure's probe.py harness and its rules.py with a `read` that hands back a script's body (push.sh holds `git
push origin main`, kill.sh `tmux kill-server`); counted on an extract.py run over Mishmeret's own transcripts (the
main clone's, the builder's and the verifier's Claude Code folders and pi's sessions: 26,455 distinct
command-cwd-role triples). The first project's record is not counted here. Scratch only; placeholder forms below.

## The case holds

`python3 .claude/check.py -- git push origin main` is let through as the builder; `git push origin main` is refused
[push]. 117 of the 26,455 commands hold `check.py ... --` (the plan's 105 of 26,154, a slightly different pattern
over an older record). The guard's own piped-check refusal teaches the form. No recorded use is needed for a
refusal that a taught form steps around; the reviewer answered #87 knowing that.

## Condition 1: met in its shape, not yet in "every rule"

The plan's RUNNER in WRAP is what condition 1 asked: the runner read as `nohup` and `env` are, with no rule of its
own. My condition's "through STARTS" was loose. STARTS (role_guard.py:112) finds where a statement begins; what
stands before its program is read by PREFIX (:138), and `_leads` (:465) finds env and sudo in PREFIX's own match.
The plan uses both. `_calls` (:552) reads every word of a statement for land.py and board.py, so it needs nothing.

But two readers of a command's head do not go through PREFIX, and the plan names neither.

A. THE CHECK RULES DO NOT READ PAST THE RUNNER (in this piece). `_words` (:2944) steps over a wrapper only when its
first word is one of WRAP_HEAD's names (:2940), and `_check_in` reads check.py by a clause of its own (:2980-2982):

        if "--" in bare and "check.py" in map(os.path.basename, bare[:2]):
            return _check_in(" ".join(bare[bare.index("--") + 1:]))

`_gated_step_in` (:2997) has no such clause, so a commit, merge, push or tag after the runner's `--` is no gated step
to the check rules. Probed as the operator in the main tree:

        pytest; git push origin main                                              REFUSED [check-status]
        pytest; nohup git push origin main                                        REFUSED [check-status]
        pytest; timeout 60 git push origin main                                   REFUSED [check-status]
        pytest; python3 .claude/check.py -- git push origin main                  let through
        python3 .claude/check.py -- pytest; python3 .claude/check.py -- git push origin main   let through

The plan keeps `_check_in` "unchanged", so both stay let through after it: the rule check.py was made for is the
one rule that does not judge the command after its `--`. None of the 26,455 commands holds `check.py ... -- git
<commit|merge|push|tag|update-ref|cherry-pick|am>`, so this part newly refuses nothing on Mishmeret's record.

B. A SCRIPT RUN BEHIND ANY PREFIX IS NOT READ (older than the runner, wider than this piece). SCRIPT (:233) is
`BOUNDARY` and an optional shell, then `\S+\.sh`, with no PREFIX. refusal() reads one level into a script through it
(:1660), and so do check_status_refusal (:3036) and piped_check_refusal (:3127). TMUX_SCRIPT (:2727) does read
through PREFIX. Probed as the builder in its worktree:

        bash push.sh                       REFUSED [push] (in the script)
        if true; then bash push.sh; fi     REFUSED [push]
        X=1 bash push.sh                   let through
        env X=1 bash push.sh               let through
        env -u TMUX bash push.sh           let through
        nohup bash push.sh                 let through
        timeout 5 bash push.sh             let through
        nohup ./push.sh                    let through
        nohup bash kill.sh                 REFUSED [tmux-live] (TMUX_SCRIPT reads PREFIX)

There are two readers of "the script a command runs", one with PREFIX and one without (ONE READER, MANY TESTS).
After the plan, `python3 .claude/check.py -- bash push.sh` is let through, as `nohup bash push.sh` is. On the
record, 56 of the 26,455 commands run a script behind an env or an assignment where SCRIPT reads none: 62 such
spans, 42 behind env and 20 behind an assignment, 26 of them `agents.sh` or `agents-morning.sh` and the rest roles'
scratch scripts. 8 commands run a script after check.py's `--` (the verifier's scratch scripts). So the form is in daily use, and no rule reads those scripts.
PREFIX_READERS' test holds every pattern that compiles PREFIX to its list. It cannot see a pattern on BOUNDARY that
should compile PREFIX and does not. Of BOUNDARY's users, CD may go without PREFIX, since no wrapper runs a builtin.
SCRIPT may not.

## Conditions

1. THE CHECK RULES READ THE RUNNER BY THE SAME DEFINITION (A). `_words` steps over a runner as it steps over
   `nohup`, by the plan's RUNNER: WRAP_WHOLE is `re.compile(WRAP)` (:2941), so it holds RUNNER once WRAP does, and
   only WRAP_HEAD's entry test needs the runner's head. `_check_in`'s own check.py clause and its flag list go, so
   the runner's extent is defined once (ONE DEFINITION PER FACT OF A COMMAND). Its tests: the two let-through forms
   above, refused [check-status] as the operator, as their bare forms are; `check.py -- pytest | tail; git push`
   and every `_check_in` case of today decided as before. Rule 45 covers both records.
2. SAY B IN THE PLAN, AND PUT ITS TURN TO THE REVIEWER. The plan's "WHAT IT STILL CANNOT READ" adds: a script run
   after the runner's `--`, as after any wrapper or assignment, since SCRIPT reads no PREFIX. README's Limits says
   the same until B is fixed, as it says what else the guard does not read. B's fix is one pattern, but it reads,
   for the first time, the body of every script run behind env or an assignment for refusal()'s rules and both check
   rules (A PATH TURNED ON IS RUN FOR THE FIRST TIME: 56 commands on this record, agents.sh first among them). So it
   is measured on its own: rule 45 on both records, each newly refused command read. My recommendation is a piece of
   its own, next after this one, since a guard hole open on both projects got "now" in #87. Folding it into this
   piece is the other option, if its rule 45 finds nothing newly refused. The order is the reviewer's, and the
   builder asks it with the plan's revision. The enumeration closes with it: every BOUNDARY pattern reads PREFIX or
   is named in a list of those that need not, and a test holds that.
3. THE USAGE TEST READS EVERY SHIPPED SCRIPT, not the Python files alone: `.sh` and `.ts` under `mishmeret/` too, so
   a shell runner of `-- COMMAND` cannot ship unread. Today only check.py has the line (`git grep -e "-- COMMAND" -e
   "-- CMD"` over main's shipped `*.py`, `*.sh` and `*.ts`: mishmeret/check.py:7 and :21). A usage written another
   way (`-- PROGRAM`) passes the test. That is its named cost.
4. THE RECORD'S SLOWEST COMMAND, OLD AND NEW. RUNNER adds an alternative to PREFIX, which eleven patterns compile
   and every command meets. The plan times 22 repeats of three forms (0.48 s for six). The build also reports, from
   its rule 45 run, the slowest command's time under the old guard and the new, against the hook's 15 s.

Conditions 2 and 3 of #913 stand as the plan has them: one list, RUNNERS, with its test; the case's three commands
refused with their bare forms' tags.

## What risk remains

- After 1-4: the runner by another name, its script in a variable, and a project's own runners, as the plan says.
  And B, until its piece lands.
- Not counted here: the first project's record, for A's `check.py -- git <gated step>` and for B's forms. The
  plan's rule 45 runs the whole of it at the build.

## How it was measured (the scratch, deleted at this role's finish; kept here to run again)

THE PROBE is guard-measure's probe.py, its `judge` from rules.py, its placeholder `fakes`, with one change: the
`read` it passes hands back a script's body by its name, so refusal()'s and the check rules' one level into a script
is exercised (probe.py's own read is empty):

        BODIES = {"push.sh": "git push origin main\n", "kill.sh": "tmux kill-server\n"}
        read = lambda p: BODIES.get(os.path.basename(p))
        why = judge(rg, role, cmd, cwd, read, fakes)       # rg: the copy's role_guard.py, under tests/conftest.py

THE COUNTS run over extract.py's output, each command masked by the copy's `rg.mask`:

        SCRIPT_TAIL = r"(?:(?:bash|sh|zsh)\s+(?:-\w+\s+)*)?(\S+\.sh)(?![\w.])"
        BEHIND = re.compile(rg.BOUNDARY + r"((?:(?:[A-Za-z_]\w*=(?:" + rg.WORD + r")?|" + rg.WRAP + r")\s+)+)"
                            + SCRIPT_TAIL, re.M)
        # B: a BEHIND match whose script word starts where no rg.SCRIPT match's does, and holds no `=`
        # A: r"check\.py\b[^;&|\n]*?\s--\s+(?:\S*/)?git((?:\s+-[Cc]\s+\S+|\s+-\S+)*)\s+(" + "|".join(rg.GATED_STEPS) + r")\b"
