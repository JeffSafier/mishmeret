# The missed ring, its plan and build together (#1007; #995, the reviewer's order #996): NOT YET - MEDIUM 1, NOTE 1

NOT YET for MEDIUM 1 alone: the piece's own case is still missed in 12 of 73 idle compactions on the record, and the
fix is a few lines and a test. The suite, the mutation and every mid-turn cut hold. NOTE 1 does not block. A code
round comes back to this role once.

notes/PLAN-MISSED-RING.md and the build at 46e600440ae5 on builder-missed-ring (two commits on main e0dbac9: 4bdf0ca
the build, 46e6004 the plan). One check of both, on the reviewer's order that the build follow the short plan at once.
This role's read below was written before any answer of the architect's was read. Every run is in `<scratch>/mr/`:
`base/` and `branch/` (`git archive` of mishmeret/ at e0dbac9 and 46e6004), `clone/` (the suite), `mtree/` (the
mutation).

## The case, run (R1)

- The plan's case: the first project's girsa-builder, session 60842d53, its idle compaction at 07:41:59Z on 12-16
  (the boundary's own timestamp). cuts.py cuts that transcript where the session stood after the compaction - up to
  the first assistant record or prompt after the boundary - and judge.py calls each module's own turn_ended on it
  (role_usage imported from the copy, only its transcript() lookup pointed at the cut). Main: not ended. The build:
  ended. So the case occurs as the plan says, and the build reads it right.
- The wider sweep the builder left to this role: every compaction in every project's transcripts
  (`rg -l '"compact_boundary"' ~/.claude/projects -g '*.jsonl'`: 171 files). cuts.py: 394 compactions, 383 with a
  prompt or an assistant record after them (11 with neither, not judged). Each cut's last 1 MB.
  - 307 inside a turn (an assistant record or a tool's result came next): main and the build both read not ended.
    None of them reads ended at the build, nor at a 1 MB tail (below).
  - 74 automatic compactions with a prompt next: main reads all 74 not ended; the build reads 61 ended and 13 not.
  - 2 manual (`/compact`), a prompt next: not ended on both (NOTE 1).

## MEDIUM 1 - the case still missed in 12 of 73 idle compactions: the files after the summary pass the 256 KB tail

turn_ended walks its transcript's last 256 KB (`tail=256 * 1024`). After a compaction Claude Code writes the summary,
then attaches again the files the session had read. In 12 of the 73 automatic compactions with a prompt next and
nothing of the user's between (the 74 less cut 184, NOTE 1), what came after the boundary was 261,576 to 484,944
bytes (dist.py: bytes from the cut's end back to the boundary). The walk meets only attachments, finds no deciding
record, and returns False - the busy reading the piece removes.

- They are idle compactions, not compactions a prompt set off: all 12 carry the idle notice (`compacted_while_away`),
  and 11 sat 94 s to 47,368 s before their next prompt (gap.py; the 12th, 12.8 s).
- They are current: Claude Code 2.1.335 to 2.1.348 (2.1.348 is the case's); from 12-07 to 12-16 09:43:25Z, six of
  them on 12-16; nine in the first project, three in Mishmeret (when.py).
- Why the plan's prototype did not see it: it cut each transcript "just after its summary" (the plan's words) -
  before the attached files, so a 256 KB tail always reached the summary. A cut at the next prompt holds them.
- The test's three transcripts are a few short records each (tests/test_board.py at 46e6004): none holds more than
  the tail after its summary (R49).

What is seen if it is never fixed: after about one idle compaction in six, a session with a background task still
reads busy, and the watch rings nothing into it until something else starts a turn.

A fix, run before it is sent (R37) - the owner's to choose: a longer tail. role_usage.py's other tail readers but
synthetic_after read 4 MB (last_call, said_closing, last_words, last_work_end: `tail=4 * 1024 * 1024`) (R5, R39).
The build's turn_ended at a 1 MB tail over all 383 cuts (each cut is at most 1 MB, so 4 MB reads the same): the 12
read ended; no cut inside a turn reads ended; 3 are still wrong - cuts 5, 184 and 378, NOTE 1's, which main reads
the same.
It cannot turn a right answer wrong: the walk stops at the newest deciding record, so a longer tail changes only an
answer the short tail gave by running out. Its cost (timing.py, median of 20 calls on five transcripts of 1 to 62
MB): 0.5 to 2.0 ms at 256 KB, 4.8 to 22.4 ms at 4 MB; read again at 4 MB only when the short walk ran out, it costs
that only then. With it, a test whose summary is followed by more than the tail.

## NOTE 1 - a manual compaction or a local command after a turn reads as a turn (main as well)

Cuts 5 and 378 (`/compact` typed) and 184 (an automatic compaction, then a command run in the pane) end in a `user`
record with `isMeta` (`<local-command-caveat>`), which the walk reads as a turn: not ended, on main and at the build.
3 of the 76 cuts with a prompt next; not counted beyond the compactions (a local command typed with no compaction is
the same shape, not looked for). Out of this piece. What is seen: a session with a background task reads busy after
the reviewer's own `/compact` or `!` command, until its next turn. To the builder, to judge as a piece of its own.

## The build (R2)

- The suite, as the builder's brief runs it, on `clone/` at 46e6004 (`git rev-parse`): "394 passed, 5 warnings in
  922.98s", rc 0.
- Mutation r1 (notes/missed-ring/mutations.json), guard-measure's mutate.py on `mtree/`, alone, with the manifest's
  selection (`tests/test_board.py -k idle_once_its_turn_ended`): "BASELINE passed", then "RED r1 ... E
  AssertionError: assert (True and True and False)" - the idle-compacted transcript read not ended, the rule's own
  assertion.
- turn_ended's three callers at 46e6004, as the plan names them (`grep -rn turn_ended` over mishmeret/ and .claude/):
  board.py:893 (in rings), board_server.py:660 (the corner), agents-lib.sh:102. synthetic_after, the module's other 256 KB reader, looks
  only for an assistant record, which a compaction does not write: not touched by this.

## What it reuses (R5) and its size (R54)

The pass-over reads the flag `_prompt` already passes over (role_usage.py, `rec.get("isCompactSummary")`): the
module's own way, no second one. The tail is MEDIUM 1's. Size (`git diff --numstat e0dbac9 46e6004`):
role_usage.py +6 -1, of which 2 lines are code and the rest its docstring; tests/test_board.py +15 -4; the drill's
manifest +8 (one entry); notes/missed-ring/mutations.json +3; the plan +50.

# The code round at 18f965a (#1014; sent NOT YET as #1009): READY TO LAND - NIT 1

MEDIUM 1 is fixed on both sweeps, nothing inside a turn reads ended, the suite and both rows hold. NIT 1 is notes
only. No answer of the architect's on this piece had reached this role when this was written (inbox at 18:21).

18f965a9a3e8 on builder-missed-ring, one commit on 46e6004 (`git merge-base --is-ancestor` rc 0). Copies: `round/`
(`git archive` of mishmeret/), `clone2/` (the suite), `mtree2/` (the mutations).

- MEDIUM 1, taken: turn_ended reads 4 MB when the 256 KB walk runs out (no turn's end and no turn found), and not
  again when the file is no larger than the short tail. It changes only a walk that ran out; the second walk stops
  where the first would have.
- This role's sweep, judge.py with the round's module over the same 383 cuts: the 12 read ended (61 + 12 of the 74
  automatic with a prompt next); the 307 inside a turn, none ended; wrong only 5, 184 and 378 (NOTE 1), as on main.
- The builder's sweep re-run (R2), a copy of its sweep.py, over the 172 transcripts that hold a compaction today:
  at the round "{'idle ended': 69, 'idle not': 0, 'mid-turn ended': 81, 'mid-turn not': 234}", its own figures; on
  main (e0dbac9) "{'idle ended': 0, 'idle not': 69, 'mid-turn ended': 0, 'mid-turn not': 315}". Its 81 "mid-turn
  ended" are its plan's "after an ended turn without the idle notice" (its before.txt: a turn_duration before the
  boundary in 81, a prompt or a command's record next) - no turn in progress, so ended is right.
- The cost, the round's default call, median of 20 on the same five transcripts: 0.4 to 0.5 ms where the short walk
  decides; 6.8 and 8.8 ms on cuts 177 and 215, where it ran out - both now read ended.
- The test: two transcripts whose four 100,000-byte attachments alone pass the short tail (the test asserts it) -
  after an idle compaction, ended; inside a turn, not ended (tests/test_board.py at 18f965a). The fixtures now hold
  the shape MEDIUM 1 found (R49).
- The suite on `clone2/` at 18f965a (`git rev-parse`): "394 passed, 5 warnings in 846.76s", rc 0. Rows r1 and r2
  (notes/missed-ring/mutations.json at 18f965a), mutate.py on `mtree2/`, alone, the manifest's selection: "BASELINE
  passed"; "RED r1 ... assert (True and True and False)" (the short idle transcript); "RED r2 ... assert (False)"
  (the long idle transcript, read not ended without the longer read).

The plan's parts (R64, on the reviewer's Board #90 A): its file list - role_usage.py, tests/test_board.py,
notes/missed-ring/mutations.json and the manifest's entry - each in the build (`git diff --numstat e0dbac9 18f965a`);
design item 2 ("nothing else changes") holds - the diff touches no caller. It hands no part to another role
(`idleCompaction: false` is named as a stopgap until it lands, not asked of anyone). NOTE 1 stays in the builder's
state, by its #1014.

NIT 1 (notes, the plan at 18f965a): :46 says "past turn_duration's 256 KB tail" - turn_ended's; and "## Files"
(:62, :65) still lists the test's three transcripts and one row, not the round's two more and r2. role_usage.py:171's
"as the module's other tail readers do" is true of four of the five (synthetic_after reads 256 KB). Seen if never fixed:
a reader of the plan looks for a tail on a record type. Notes-only: no return.

## Scratch

`<scratch>/mr/`: shapes.py, cuts.py, judge.py, dist.py, when.py, gap.py, timing.py, bsweep.py (the builder's
sweep.py, copied) and their outputs; cuts/ and btmp/ hold transcript extracts and are deleted at the review's end.
