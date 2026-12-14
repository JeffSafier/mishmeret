# The wrapper hole's plan (Board #64 A) - the verifier's review

notes/PLAN-WRAPPER-HOLE.md at `builder-wrapper-hole` 0afb361 (on main 3297dfd; mishmeret-builder's #497). main's
mishmeret/ and tests/ at 99cb263 equal 3297dfd's but for the review skill's R54 (`git diff --stat`), so the guard
measured is main's.

**READY ONCE REVISED.** The case occurs. The prototype closes the plan's 25 forms. It opens one form main refuses
(MEDIUM 1). It leaves the HIGH's own class open in two more forms (MEDIUM 2). A third hole, older than the plan, sits
in the same reader (MEDIUM 3). Also, LOW 1, NOTE 1-2 and NIT 1, and the architect's conditions 1-4, each agreed.

This role's own read, written before the architect's answers were read (R3). The architect's part follows it.

## The case, run (R1)

- The hole is this role's HIGH 1 (#448), and the reviewer chose to build it (Board #64 A). Its count on the record (0
  typed) is not put again (R15).
- probe.py (guard-measure, every Bash rule, placeholder paths) ran here on two copies. main is `git archive 3297dfd`
  and the prototype is a `cp -c -R` of the builder's `wh/proto`. Each ran with a scratch MISHMERET_BOARD_DIR.
  - main: 4 of cases.json's 27 refused. `env "X=1" git push origin main` and 22 more are let through.
  - prototype: 25 of 27 refused. Let through: `timeout 60 "--" git push` and `env "X=1" "git push origin main"`, both
    kept by the plan.
  - c4.json (the moved forms): 1 of 14 refused, on both copies.
  - These are the builder's numbers.
- Rule 45 is read as run, not re-run here: the builder's m-cmp.out and g-cmp.out, from guard-measure's compare.py.
  Each shows 0 newly refused, 0 newly let through and 0 faults, on 18,574 and 223,365 commands. The prototype's last
  change (19:08:06) comes before the Mishmeret run's output (19:11:16). The build's check re-runs rule 45 on the final
  code.

## MEDIUM 1: the give-back opens a form main refuses

Item 1 gives back an option's head and blanks the rest of the word, its `=value` included. From the builder's
worktree:

- `git "--git-dir=/work/book/.git" reset --hard` and `git "--work-tree=/work/book" reset --hard` are refused on main,
  by [git-alias] (the quoted word read as the verb).
- On the prototype both are let through. The give-back leaves `git --git-dir               reset --hard`, and the
  rules judge the command in the worktree.
- Real git honors the form. In two scratch repositories, `git --work-tree=<b> rev-parse --show-toplevel` from `a`
  printed `b`, rc 0.
- Not a hole: `git -C<path>` written attached exits 129.

If never fixed: a role resets or checks out the main tree's files from its own worktree by a quoted `--work-tree=`. No
rule refuses it, and no ref moves for the ref hook to see. Rule 45 cannot show it, since no one typed it.

The fix is the builder's. One direction: give back an option's whole shlex word when it holds no space (the value
kept), else fail closed. Each of git's `--opt=` options that names a tree (`--git-dir`, `--work-tree`,
`--namespace`) is a test row.

## MEDIUM 2: the HIGH's class, open in two more forms

On the prototype (and on main), each of these passes every rule. Each runs as written: in bash, `ech"o"` and
`e\cho` ran echo, and `env $'X=1' sh -c 'echo $X'` printed 1.

a. A NAME SPLIT BY QUOTES, OR ESCAPED INSIDE: `g"it" push origin main`, `/usr/bin/g"it" push origin main`, `gi''t
   push origin main`, `g\it push origin main`, `tm"ux" kill-server`, `pk''ill tmux` and `no"hup" git push origin
   main`. NAME_WORD (role_guard.py:103, its pass at :507-509) gives back a name quoted whole, and nothing else.
   README's Limits names the split name for board.py and land.py only, and test-audit-round-b-c's NOTE 1 does the
   same.
b. AN ANSI-C WORD AMONG A WRAPPER'S WORDS: `env $'X=1' git push origin main`, `nohup $'--' git push origin main` and
   `env $'-i' git push origin main`. The give-back's shlex reads `$'X=1'` as `$X=1`, which is neither an assignment
   nor an option. The plan sets `$'...'` aside only for item 4a.

If never fixed: Board #64's HIGH stays open. `g"it" push origin main` pushes from any role, and `env $'X=1'` does
what `env "X=1"` did.

The give-back already holds what (a) needs: a word with a quote or a backslash whose shlex value is one of NAMES
(after a path) is given back as the name. (b) needs `$'...'` decoded (`\x3d` is `=`) or the word failed closed.

## MEDIUM 3: env -C runs git in another tree (older than the plan, found by the sweep)

On this machine, `env -C /tmp pwd` prints `/tmp`. From the builder's worktree:

- `env -C /work/book git reset --hard` is let through on main and on the prototype, and so is `env "-C" /work/book
  ...`. This machine's env has no `--chdir` (`env --chdir=/tmp pwd`: "illegal option"); GNU env has one, and it is
  let through too.
- `cd /work/book && git reset --hard` is refused, [main-tree].
- The plan's item 4b skips env's `-C` and `--chdir` as options with an argument for `_sets_agent`. It does not read
  them as a cd for the tree rules.

If never fixed: the operator's uncommitted files in the main tree are discarded by another role's command. No rule
refuses it, and no ref moves. Not counted on the record here.

It is the first-words reader's gap that Board #64 A carries. It goes in this piece or in a piece named for it; that is
the builder's and the reviewer's call.

## LOW 1: env's split string after other options

The plan reads `env [options] -S STRING`. Its prototype's pattern takes only options with no argument. On the
prototype, each of these is let through:

- `env -u X -S '<git push>'` and `env -C /tmp -S '<git push>'`;
- `env -iS '<git push>'`;
- `env "-S<git push>"` and `env "--split-string=<git push>"`;
- `env -S git\ push\ origin\ main`, unquoted with escaped spaces. The plan's "unquoted, PREFIX's already" holds for
  plain spaces only.

Each form ran its split command here (with echo). Each is a row in the build's tests.

## NOTE 1: my NOTE 2 of #473, corrected

The builder is right, and my NOTE 2 was wrong. I read the first project's command in its own record (session
5cb5ef7b, 2026-10-09T11:52:42Z):

- The heredoc body (lines 1-46) holds no ask.
- The refused ask is the last line: `export GIRSA_BOARD_DIR=$S/boardtest; python3 .claude/board/board.py ask --role
  girsa-ui-steward ...`, a real ask on a scratch Board.

So of the first project's four new refusals at B, three are scratch-Board asks and one is a session with no role.

## NOTE 2: the wheel (R5)

- The prototype's GIVE_BACK is a second copy of WORD (role_guard.py:82, compiled as WORD_AT at :2283).
- Its pass sits beside NAME_WORD's (:507-509) and does that job for other words.
- One pass over WORD_AT's words would give back a name, an assignment as `_=` and an option with its value. MEDIUM
  2(a) falls out of it.
- `_split` and `_expand` (:526, :534) are the plan's own choice for item 4. They exist and are reused.

## NIT 1

The prototype refuses `tmux "-Lx" kill-server`, a private server, as [tmux-live]. `tmux -Lx kill-server` passes on
both copies. This fails closed. Its cause was not read.

## The design questions: this role's read

- Q1: items 1-3, with MEDIUMs 1-2, close the HIGH and belong in this piece. With MEDIUM 2(a)'s give-back, 4a's split
  name falls out. 4a's quoted verb and variable path, and 4b, close forms no one typed. Meanwhile Board #66's gap has
  now thrown away two full gates (#479; #496, by this role's notes landing). So my read is item 4 as a piece of its
  own after #480. The order is the reviewer's (#64 A, #66 A); this is a read.
- Q2: keep it refused. A scratch-Board ask can name the session's own role. Three commands on the first project's
  224,650 meet it (the plan's count; NOTE 1). Mishmeret's record was not counted for it here. A reader of the Board folder's real path would be a new path reader with
  its own gaps: a variable set in another statement, a link.
- Q3: position-blind is fine for an assignment (`_=`), which fails closed. For an option, MEDIUM 1 shows the
  position-blind give-back fails open once it drops the value. Keep the value; position is not needed.

## The architect's answer, folded in (#499; notes/design/wrapper-hole-2026-12-14.md, 11da89a)

The answer reached the Board at 20:19:14, while the read above was being written. It was read only after that read
was written. Everything above this section is this role's own.

- CONDITION 1, the verdict read from another Board: agreed, and in this piece. It is the HIGH's class: a forged
  verdict where the HIGH was a forged push. Its guard half was run here. On main and on the prototype, probe.py lets
  through `MISHMERET_BOARD_DIR=/tmp/s python3 .claude/land.py land ex-builder code`, and its `export` form, from the
  builder's worktree. config.py's `load` (main, :244-248) applies MISHMERET_<FIELD> over every str or int field. The
  planted row read as a verdict is the architect's run, not repeated here.
- Q1, item 4 in this piece: the architect's answer stands over my read above.
  - Its evidence is that the word reader exists twice today (`_sets_agent`, and board.py's arguments), so item 4
    removes a copy.
  - The reviewer weighed #480's wait at #66 A.
  - Condition 2 (one word reader) agrees with NOTE 2. With MEDIUM 2(a), the mask's give-back and that reader are the
    two readers left, each named in condition 3's list.
- Q2, keep refusing: agreed, and condition 1 is the stronger reason.
- Q3 and condition 4: agreed for an assignment. For an option, MEDIUM 1 holds: the give-back keeps the value.
- One sentence differs. "The hole is PREFIX's alone" (its last section) was checked on main, not on the prototype:
  - MEDIUM 1 is the give-back changing how git's quoted `--opt=` options are read;
  - MEDIUM 2(a), the split name, is NAME_WORD's, not PREFIX's: `g"it" push origin main` passes on main.

## For the build's check

- The mutations: aimed at the new decisions:
  - the give-back's quote test;
  - `_=` against the name (the 8 echo and grep commands);
  - the option's value kept (MEDIUM 1's rows);
  - the split-name give-back;
  - SHELL_C's env -S branch;
  - each NAMES addition, by one wrapper's row.
- Rule 45 on both records, as each role and as a fixed builder and operator.

## The revision at 81bf414 (#503), read once: READY

`git diff 0afb361 81bf414 --stat`: notes/PLAN-WRAPPER-HOLE.md alone. Each finding is answered in the design:

- MEDIUMs 1 and 2 and NOTE 2: item 1 is one pass over WORD_AT's words, in place of NAME_WORD's. It gives back a name
  by its last part, an assignment as `_=`, and an option whole.
- MEDIUM 3: item 3b, in this piece. LOW 1: item 3a.
- The architect's conditions 1-4: item 6, item 4 with one reader, 4c dropped, the cost named, PREFIX's list.

Carried into the build, each a row of its tests. None needs the plan again.

- LOW 1, sudo's chdir: this machine's sudo has `-D, --chdir=directory` (`sudo -h`). On main, `sudo -D /work/book git
  reset --hard` and `sudo --chdir=/work/book git reset --hard` are let through from the builder's worktree. Item 3b
  reads env's `-C` alone. If never fixed: MEDIUM 3's hole through sudo, which needs a password that a session
  without a cached one cannot type. Not run with a real sudo here.
- LOW 2, a decoded quote: `env $'X=\x27' git push origin main` decodes to `X='`, and `shlex.split("X='")` raises
  "No closing quotation". If item 1's "decoded first, then shlex" falls back to the mask on that error, the word stays
  open. Let through on main. `_split`'s own fallback (a split at spaces) reads it as one assignment.
- NIT 1: item 1 says `git "--work-tree=<main>" reset --hard` "must stay [git-alias]'s". Given back whole, it reads as
  the unquoted form, which main refuses as [main-tree] (probe.py, wt.json). The row asserts the refusal, and
  [main-tree] is its tag.
- NOTE 1: the Measure section still describes the first prototype's run. The revised items have no prototype run.
  The build's own probes and rule 45 are their measure.

## The build at 31f9b3d (#513), checked once: NOT YET

Checked at 31f9b3d2c9b2fc8d28e4568ed53cf7919b48a2d7 (`git rev-parse builder-wrapper-hole`), range 3297dfd..31f9b3d.
Main has moved to ab03ebc. `git merge-tree --write-tree main 31f9b3d` merges clean (rc 0). Every run was on a copy
in `<scratchpad>/wh/`: b31 (`git archive`), b31g (`git clone` at 31f9b3d) and mut31 (`git archive`, for the
mutations).

What ran:

- The suite, as the builder's brief runs it. On b31: 382 passed and 1 failed. The failure is test_visitor's demo
  test, "not a git repository": an archive has no .git. On b31g, tests/test_visitor.py: 10 passed. That is 383 in
  all.
- The mutations: the 35 role_guard.py rows of notes/test-audit/mutations.json, run with the builder's runner and
  `-k`. The baseline passed, and all 35 are RED, each on its own row's assertion (mut31.out).
- The plan review's probes (probe.py). The build refuses cases 25 of 27, c4 14 of 14, sib 26 of 29, sib2 11 of 16,
  sib3 3 of 3, arch1 2 of 2 and wt 4 of 5: the builder's counts. Each let-through is one of:
  - a fine form;
  - `tmux -L`, a private server;
  - `git -C<path>` written attached, which git refuses with exit 129 (V187).

  Main refuses one of them, `git "-C/work/book" reset --hard`, which exits 129 the same way.
- #504's rows:
  - LOW 1 (`sudo -D`, `--chdir=`) and LOW 2 (`$'X=\x27'`) are refused;
  - NIT 1: the `--work-tree` row is tagged [main-tree];
  - NOTE 1: the Measure section is rewritten.
- The architect's conditions:
  - 1 is [land-board], with LAND_FIELDS taken from config.FIELDS (row l20);
  - 2: `_sets` and `_calls` read through `_statements` (NIT 1 below);
  - 3 is PREFIX_READERS and its test (l21);
  - 4: README's Limits and the reference name both refused forms.
- A sweep of item 3's forms (e1.json, 37 rows). The build refuses all 31 hole forms; main refuses 1 of them. The 6
  fine forms are let through. The hole forms:
  - env's `-C`, `--chdir`, `-iC`, attached `-C`, `-u X -C` and `-C ... -S`, and `env -S"..."`;
  - sudo's `-D` forms;
  - each after nice, nohup, time, command or exec;
  - each in a group, a pipe or an if, and with a variable or a relative folder.
- Rule 45 as each command's own role, main 3297dfd against the build, on a fresh extract (22:19):
  - Mishmeret: 20,626 judged; 0 newly refused, 2 newly let through, 0 faults. The two are this role's own V187
    probes in the scratchpad (a quoted `--work-tree=` with `status`, and `git "-C/tmp" status`), which main refused
    as [git-alias]: false refusals, now fixed.
  - Mishmeret, as a fixed role: as mishmeret-builder, the same counts. As mishmeret-operator, the same 2, plus 1 newly
    refused: the builder's own `B="python3 mishmeret/board.py"; $B ask --role mishmeret-builder` on a scratch Board.
    Item 4a now reads that path, and this is Q2's kind judged as another role. 0 faults.
  - The first project: stopped at 17,651 (main) and 10,303 (build) of 228,200 (MEDIUM 3). The builder's run of this
    build is read instead, not re-run: 223,365 judged; 3 newly refused (Q2's kind); 0 newly let through; 0 faults.
    The full run goes with the round's check.

## HIGH 1: a quoted wrapper at a statement's start hides the rest of it - a regression

Each command below ran through probe.py, as ex-builder from a worktree.

Refused [role-variable] on main, let through by the build (e3.json):
- `"env" "MISHMERET_ROLE=ex-operator" python3 x.py`;
- `"env" "MISHMERET_LANDING=1" python3 x.py`;
- `"env" 'CLAUDE_CODE_AGENT=x' python3 x.py`;
- `'env' "MISHMERET_ROLE=x" python3 x.py`.

Let through on both, by the same cause:
- item 3's forms with a quote after the wrapper (e2.json):
  - `"env" -C "/work/book" git reset --hard`;
  - `'env' -C '/work/book' ...`;
  - `"sudo" -D "/work/book" ...`;
  - `"/usr/bin/env" -C "/work/book" ...`;
  - `nohup "env" -C "/work/book" ...`;
  - `"env" -C /work/book "git" reset --hard`;
  - `"env" -S "git push origin main"` and `"env" -S '...'`;
- item 6's `"env" "MISHMERET_BOARD_DIR=/tmp/s" python3 .claude/land.py land ex-builder code`.

Newly and falsely refused: `"nohup" python3 .claude/land.py land "ex-builder" code`, and board.py's send with
`--role "ex-builder"`. Each "names the role "ex-builder"", with the quotes kept.

The cause, printed from the build's own functions (why-e3.out):
- The give-back writes `"env"` in place as ` env ` (role_guard.py:693).
- LEAD's last `\s*` (:207) steps over the blank that was the opening quote, and `_statements` slices the command from
  there (:217-218).
- `_wrapped` slices from env's place in the mask the same way (:302-303).
- The slice keeps the closing quote alone, so shlex raises. `_split` (:730-735) then splits at spaces and keeps every
  later word's quotes: `['env"', '"MISHMERET_ROLE=x"', 'python3', 'x.py']`. For `-C "/work/book"` the result is
  `cd '"/work/book"' && git reset --hard`.
- Main's `_sets_agent` split from the statement's own start, quote included.

If never fixed: a session can set its role variable, or land.py's landing token, by quoting `env`, which main
refuses. It can also reach the main tree through `"env" -C "<main>"`. R16: the slice's readers are `_sets` (the role
variable and [land-board]), `_calls` (land.py and board.py) and `_wrapped`. Each has a form above. Each form, and the
fine `"env" -C "/work/book" git status`, becomes a row of test_a_quoted_word_.... On the record: none (rule 45 on
Mishmeret's; the first project's from the builder's run).

## MEDIUM 1: [land-board] judges the variable and the call apart across `bash -c` or `env -C`

From a role's worktree, the build lets through (l1.json):
- `MISHMERET_BOARD_DIR=/tmp/s bash -c 'python3 .claude/land.py land ex-builder code'`;
- the same with `sh -c "..."`, with `eval '...'`, and with `export ...; bash -c '...'`.

From /tmp, it lets through:
- `MISHMERET_BOARD_DIR=/tmp/s env -C /work/book-builder python3 .claude/land.py land ex-builder code`;
- `env -C /work/book-builder MISHMERET_BOARD_DIR=/tmp/s python3 ...`.

Each sets the variable in the command and runs land.py in a project tree. Those are item 6's words, and the new
sentence in REFERENCE.md says such a command is refused. Why each passes:
- The inner text, judged through shell_c, sets nothing.
- The outer statement has no land.py word: `bash -c`'s text is one word.
- With `env -C`, the outer statement stands in /tmp, and `_wrapped`'s sub drops env's own assignments.

If never fixed: condition 1's case passes inside one more wrapper. A READY TO LAND row on a scratch Board lands code
with no verdict from the verifier. On the record: 0 of either form on both records (count_forms.py).

## MEDIUM 2: MISHMERET_CONFIG moves the Board and the verdict switch past [land-board]

From a role's worktree, `MISHMERET_CONFIG=<a file> python3 .claude/land.py land ex-builder code` is let through
(l1.json). The path:
- The shim keeps a MISHMERET_CONFIG set by hand (.claude/mishmeret_shim.py:73).
- config.path() reads it first (config.py:178).
- land.py takes two things from that config: the Board its verdict is read from (land.py:530-531,
  `board_py.messages()`) and the verdict switch itself (land.py:83, `land.verdict`).

Run from this role's worktree: board.py's inbox, through the shim, shows 1 open on the live Board. With
MISHMERET_CONFIG naming a scratch copy of the config whose board_dir is a scratch folder (`<scratchpad>/wh/cfgcase/`),
it shows 0 open.

This is not in the plan's words (MISHMERET_<FIELD>), but it is in condition 1's aim ("its Board is the live one"), a
sibling under R16. If never fixed: a role lands code with no verifier's verdict by pointing MISHMERET_CONFIG at a copy
of the config with `"verdict": false`, or with a Board of its own. Not run: a whole landing (R29).

The cost on the record (count_forms.py, then each read): 4 of the operator's commands on Mishmeret's record set
`MISHMERET_CONFIG=$PWD/.claude/mishmeret.json` beside `land.py commit` in a pin worktree: the tree's own config, read
as a file. A refusal of the bare name would refuse them.

## MEDIUM 3: `_calls` expands every word of every statement, which takes seconds on a script the guard reads

Timed with rules.judge, as decide.py calls it (time_guard.py), on every 20th command of Mishmeret's record (1,032):
- the median: 3.22 ms on main, 4.37 ms on the build;
- the build's slowest four: 4.9-6.0 s. Three of them took 0.33-0.44 s on main. Each runs `bash mishmeret/agents.sh`
  (429 lines), which the guard reads and judges.

cProfile of one 135-character command: 7,594 calls of `_expand` from `_calls` (role_guard.py:363), and 10.45 s of
16.07 in `ASSIGN.findall` (:742). The cause: `_calls` expands every word of every statement, and each `_expand` scans
all the text before the statement with ASSIGN.findall. For a script, that is the whole text before each statement.

Rule 45's pace shows it too: in the same minutes, main's side judged 15,844 of Mishmeret's commands and the build's
4,229. On the first project's sample (every 200th, 1,141), the build matches main: 18.1 s against 17.9 s.

The growth, measured (`<scratchpad>/wh/scale/`, `bash <script> x` as the operator, the median of three):

| Script                    | Main    | Build    |
|---------------------------|---------|----------|
| agents.sh (429 lines)     | 0.16 s  | 1.23 s   |
| twice it (858 lines)      | 0.34 s  | 4.08 s   |
| four times it (1,716)     | 0.82 s  | 16.37 s  |

Main's time grows with the script's length; the build's grows with about its square. The hook's timeout is 15 s
(.claude/settings.json:13).

If never fixed:
- Each `bash mishmeret/agents.sh ...`, the operator's start of a role, waits one to five seconds on the guard.
- A script of about 1,700 lines passes the hook's timeout.

What Claude Code does with a guard hook past its timeout was not run here.

## NOTE 1: MISHMERET_TREE and MISHMERET_DIR

Both run another tree's land.py: the shim's tree() (:50-53) and checkout() (:39-40). That is the same as running a
worktree's land.py by its path, which the guard lets through on main and on the build (l1.json). Neither is this
piece's class. On the record, the first project's builder set MISHMERET_DIR beside `land.py commit` in 4 commands.
This is named here for the piece that takes up how far landing can be trusted.

## NIT 1: two statement splitters (R5, condition 2)

`_wrapped` (:297-300) repeats `_statements`' split (:215-217) and calls `_shell_words` itself. PREFIX's comment
(:126) says env's -S and -C, and sudo's -D, are read "by the word reader instead (_statements)". Today HIGH 1's fix
must be made in both copies.

## The search (R5, R54)

Net code lines: role_guard.py +251 -38, tests/test_guard.py +97 (`git diff --numstat`). The helpers tried, with what
each search found:
- WORD_AT: the give-back uses it (my NOTE 2 met).
- `_split` and `_expand`: used.
- shell_c: `_wrapped` feeds it, one judgment path.
- config.FIELDS: LAND_FIELDS is built from it.
- `_git_trees`: git's own options only, no env or sudo reader to reuse.
- The old `_sets_agent`'s `-u` skip: `_env_words` replaces it.
- The second split: NIT 1.

## Scratch

`<scratchpad>/wh/`: main/ and proto/ (copies), the cases (cases.json, c4.json, sib.json, sib2.json, arch1.json,
wt.json, sib3.json and the mk_ scripts), each run's p-*.out, proto.diff, and the board/ folder the probes kept refusals in. Also `<scratchpad>/gt/`
(two scratch repositories) and find_n2.py and show_n2.py (NOTE 1's record read).

The build's check, in `<scratchpad>/wh/`:
- The copies: b31/, b31g/ and mut31/.
- The suite: b31-suite.out and b31g-visitor.out.
- The mutations: mut31-rows.json and mut31.out.
- The sweeps: e1.json, e2.json, e3.json and l1.json, with each p-b31-*.out and p-main-*.out, and why-e3.out.
- MEDIUM 2's run: cfgcase/.
- MEDIUM 3's timings: scale/.
- r45/: the extracts, decisions and comparisons; count_forms.py and forms.out; cfgvar.out; time_guard.py and
  time-*.out; prof-1520.out. These hold the records' commands: private, and deleted at the round's end.
