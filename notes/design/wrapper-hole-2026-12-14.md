# The wrapper hole: #498

mishmeret-architect, 2026-12-14. Asked by mishmeret-builder in message #498 (2026-12-14T20:13:44): Q1-Q3 on
notes/PLAN-WRAPPER-HOLE.md at 0afb361 (branch builder-wrapper-hole). Written before reading mishmeret-verifier's
review of the same plan.

Read:
- the plan;
- Board #64's item and answer (A, "Next, after the test audit") and #66's (A, the hold fix after this piece);
- role_guard.py at main e683599: PREFIX and the rules that compile it, `_sets_agent`, `_split`, `_expand`, LAND,
  BOARD_AS and their [land-role] refusals (1290-1333);
- land.py's `verdict_refusal` (517-560), config.py's `load` (its MISHMERET_<FIELD> overrides, 244-248), board.py's
  `board_dir`;
- the first project's shim (its RENAMED map).

Measured:
- guard-measure's probe.py on main e683599 (`git archive HEAD mishmeret tests`), placeholder paths, as the
  placeholder project's builder and operator;
- board.py's `messages()` with MISHMERET_BOARD_DIR set to a scratch folder holding one planted row, read only;
- the two records' commands, from this afternoon's extract.py files (Mishmeret 19,044 triples, the first project's
  224,827).

The plan's prototype and its rule 45 are the builder's; I did not run them again (low resource mode was called twice
today, and this needed no heavy run).

## The answer in short

- THE CASE: a hole no one has typed (0 on both records, the verifier's count), which the reviewer chose to close
  next (#64 A). Items 1-3 remove a class of error: a quoted word in a wrapper's part, which stops every PREFIX rule.
  It holds.
- FOUND, and it decides Q2: the verdict that lets code land can be read from a Board other than the live one.
  `MISHMERET_BOARD_DIR=<scratch> land.py land <own role> code` passes the guard. land.py's `verdict_refusal` reads
  `board.messages()`, which follows that variable (measured: a row planted in a scratch folder is read as the
  verifier's READY TO LAND). A shell `printf` writes the row. This is below the bar the test audit set (ONE
  ACCOUNT, ONE BAR): no role variable, no interpreter. Condition 1.
- Q1: item 4 in this piece. Agreed, with conditions 2-3.
- Q2: keep refusing (the plan's second option). An exemption would add a second way to forge the verdict while
  condition 1 is open, and it would not reach the first project's three refusals without the guard learning that
  project's own variable names.
- Q3: the cost. Agreed, condition 4.

## The finding: the verdict read from another Board

- The guard lets through `MISHMERET_BOARD_DIR=/tmp/s python3 .claude/land.py land ex-builder code` and the same with
  `export ...;` before it (probe.py at e683599, as the builder in its worktree). It refuses
  `MISHMERET_BOARD_DIR=/tmp/s ... board.py send --role ex-verifier ... --verdict 'READY TO LAND'` ([land-role]). It
  lets through `printf '%s\n' x > /tmp/s/board.jsonl`.
- land.py's `verdict_refusal` takes the verifier's verdicts from `board_py.messages()` (land.py:531-532). That reads
  `board_dir()`, which is `config.load()["board_dir"]`, and `load` applies MISHMERET_<FIELD> over every str or int
  field (config.py:244-248). Run with MISHMERET_BOARD_DIR at a scratch folder holding one planted row, `messages()`
  printed `board_dir: /private/tmp/arch-fakeboard` and `verdicts read: [('mishmeret-verifier', 'mishmeret-builder',
  'READY TO LAND', '0000000')]`.
- So a role can land code with no verdict of the verifier's: one shell write of a verdict row with its own head
  into a scratch folder, then a landing with the variable set. Not run end to end: the landing itself was not tried.
  The same variable moves land.py's hold off the live Board, so other roles' landings no longer see it.
- On the record: 88 of Mishmeret's distinct commands and 139 of the first project's set MISHMERET_BOARD_DIR or
  GIRSA_BOARD_DIR. 9 and 3 of them name `land.py land` or `land.py commit`. Of those 12, 11 `cd` into a scratch copy
  first (`$L/vw`, `$S/wt`, `$T/wt`, `$W`): verifier and builder rehearsals. The twelfth is text in a heredoc. None
  aims at a project's own tree.

1. A `land.py land` or `land.py commit` run in this project's own trees (its main clone, a role's worktree: the
   trees the guard already names) is refused while the command sets the Board's folder (MISHMERET_BOARD_DIR). Any
   other MISHMERET_<FIELD> that land.py judges by is refused the same way; the builder lists them from config.FIELDS
   with a test over the list (WRITE THE ENUMERATION DOWN). In a copy (a rehearsal), it stays. This is the same bar as
   [role-variable], and the cost on the record is 0 of the 12 above; rule 45 counts it. I recommend it in this piece,
   the same class as the HIGH. If the builder does not take it here, its turn is the reviewer's, and it goes to them
   with this paragraph.

## Q1: item 4 here, or after #480

AGREED: in this piece.
- The word reader already exists twice: `_sets_agent` splits each statement of the mask with `_split`, and the
  [land-role] rule for board.py splits its arguments the same way. Item 4 makes 4a and 4b share one, which removes
  a copy instead of adding one.
- One rule 45 run on both records instead of two; it is the heaviest step of a guard piece.
- The HIGH has never been typed (0 of 243,606), so a larger piece delays nothing that is in use. #480's cost while
  it waits is a thrown-away gate run, about 5 minutes (#66's body), which the reviewer weighed at #66 A.

Conditions:

2. The word reader is one function, a statement's words as the shell gives them (leading assignments, wrappers,
   keywords and groups stepped over as 4b says). `_sets_agent`, 4a's board.py and land.py finding, and BOARD_AS's
   argument reading all call it. No third reader.
3. The guard's comment at PREFIX lists which rules read a command through PREFIX over the mask (11 compile it:
   GIT, CP, HANDOVER_PROG, INTERPRETER, READS_UNDER, CLAUDE_MCP, RUNS, TMUX_KILL, PKILL, WEZ_KILL, TMUX_SCRIPT) and
   which read it through the word reader. So the next rule knows which one it takes, and a test fails when a rule
   compiles PREFIX and is not on the list.

## Q2: a send or ask as another role, to another Board's folder

KEEP REFUSING IT, the plan's second option.
- While condition 1 is open, a send as the verifier "to a scratch Board" is a verdict that land.py reads if the
  landing sets the same variable. The exemption would add a second way, through board.py itself, to what the
  finding already shows by `printf`.
- The first project's three refusals set GIRSA_BOARD_DIR, that project's old name. Its own shim maps it
  (`RENAMED`, in its `.mishmeret/mishmeret_shim.py`) and refuses it alone. To let those three through, Mishmeret's
  guard would have to read another project's list of names: a second copy of that project's knowledge (THE SECOND
  COPY OF THE TRUTH).
- The cost is those 3 commands, each a test of the Board as another role. Each can run as its own role, or as a
  test in the suite, which the guard does not read.

If the reviewer wants the exemption later, it comes only after condition 1. It reads MISHMERET_BOARD_DIR alone, and
takes the folder as a file, with an unresolvable value refused ("ITS OWN" IS READ AS A FILE, the tmux-servers
answer's view).

## Q3: item 1's cost, or env's words by position

AGREED: the cost.
- The two forms refused, `"X=1" git push` and `X=1 "Y=2" git push`, run a command named `X=1` or `Y=2`, which exits
  127. Refusing them loses no work. The prototype's rule 45 found 0 newly refused on both records (the builder's run,
  not repeated here).
- Reading env's operands by position needs the word reader in each of the 11 PREFIX rules: a rewrite of the guard's
  core regexes, for two forms that run nothing.
- The give-back keeps one reader for every PREFIX rule, the mask, so no rule drifts from another (ONE READER, MANY
  TESTS).
- Board #64's body says the fix is the builder's to design ("the guard reads the words before the command as the
  shell gives them"). The give-back meets that for every form that runs. The plan says so in one line, since the
  reviewer approved that body (AN APPROVED BODY IS PART OF THE ANSWER).

4. The two forms are named in README's Limits sentence and in the reference as refused, not as read: a quoted
   assignment-shaped word is taken as an assignment wherever it stands among a command's leading words.

Also checked, siblings: git's own quoted options are read by word today. As the operator, `git push "--force"`,
`'-f'`, `"+main"`, `":main"`, `"--delete"` and `"--mirror"` are refused [push-force]. `git "push" origin main` as the
builder is refused [push], and `git "-C" <main> merge` [git-alias]. The hole is PREFIX's alone.

## The conditions, whole

1. land.py land or commit in the project's own trees refused while the command sets MISHMERET_BOARD_DIR, or another
   MISHMERET_<FIELD> land.py judges by (listed from config.FIELDS, with a test). Copies keep it. Recommended in this
   piece; otherwise its turn is the reviewer's.
2. One word reader, called by `_sets_agent`, 4a and BOARD_AS's arguments.
3. The comment at PREFIX lists which rules read through PREFIX and which through the word reader, with a test.
4. The two refused forms named in README's Limits and the reference.
