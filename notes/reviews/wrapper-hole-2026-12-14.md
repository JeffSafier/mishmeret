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

## Scratch

`<scratchpad>/wh/`: main/ and proto/ (copies), the cases (cases.json, c4.json, sib.json, sib2.json, arch1.json,
wt.json, sib3.json and the mk_ scripts), each run's p-*.out, proto.diff, and the board/ folder the probes kept refusals in. Also `<scratchpad>/gt/`
(two scratch repositories) and find_n2.py and show_n2.py (NOTE 1's record read).
