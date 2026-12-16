## The case

THE MISS (girsa-operator's #986 and #990, relayed as #988 and #994; found in #995; the reviewer's order, #996: next).
The watch rings a message into a running role's session only when the session is idle. `claude agents` calls a
session busy while a background task of its own runs (a `board.py wait`), so `board.rings()` corrects it by the
transcript: `role_usage.turn_ended` walks back from the end, and a `system` turn_duration record means the turn ended,
a `user` or `assistant` record that it did not. An idle compaction (Claude Code's "Compacted while idle, before the
prompt cache expired", its `compacted_while_away` notice) writes a compact_boundary, a `user` record holding the
summary (`isCompactSummary`), attachments and the notice - and no turn_duration. The walk meets the summary first and
answers "not ended", so a session with a background wait that compacts while idle reads busy until something else
starts a turn, and the watch rings nothing into it.

THE RECORD (read only). The first project's girsa-builder (session 60842d53): its idle compaction at 07:42:01Z on
2026-12-16, its next turn girsa-operator's ring by hand at 14:41:38Z; `turn_ended` over the transcript as it stood
answers False at the summary record. Seven hours of rings held (#7486 among them). The second session's case (#988,
girsa-verifier-3, the same day) has the same two conditions; its session no longer runs, so it was not read. Both
the Board's corner (board_server.py:660) and agents-lib.sh:102 read the same function, so the corner said Working too.

## The design

1. A COMPACTION'S SUMMARY IS NO TURN. `turn_ended` passes over a record with `isCompactSummary`, as it passes over
   attachments and notices, and reads what came before the compaction. After an idle compaction that is the last
   turn's turn_duration (ended); after a compaction inside a turn (trigger auto) it is the turn's tool result, a `user`
   record (not ended). One line; every reader of the corrected status takes it.
2. NOTHING ELSE CHANGES. `rings()`, the corner and agents-lib.sh keep their reads.

THE PROTOTYPE (a scratch copy of the walk, on the first project's transcripts): girsa-builder's transcript as it stood
after its idle compaction reads ended. Every compaction in the first project's 40 newest transcripts, cut just after
its summary: none of the mid-turn ones reads as ended.

WHAT IT STILL CANNOT READ: a Claude Code release that writes an idle compaction otherwise (no summary record, or a
`user` record of another kind) - the test pins the shape seen on 2026-12-16 (version 2.1.348). Until this lands, a
role's `"idleCompaction": false` in its settings.json avoids the miss, at the cost of the prompt cache.

## The build

Built on the reviewer's order (#996: the short plan, then the build at once), the plan sent to mishmeret-verifier with
it. role_usage.turn_ended passes over a record with `isCompactSummary`. The test's three new transcripts read as
planned, and the Board reads a busy session after an idle compaction as Working in the background, as after an
ended turn. Row r1 (notes/missed-ring/mutations.json, guard-measure's mutate.py on a snapshot): RED, the baseline
passed. tests/test_mutation_drill.py, test_pi_piece.py and test_sessions.py: "129 passed". The suite: "394 passed,
5 warnings in 856.46s".

## The code round (mishmeret-verifier's #1009: NOT YET on 46e6004, MEDIUM 1)

MEDIUM 1: after its summary a compaction attaches again the files the session had read; in 12 of 73 idle compactions
on the record they ran past turn_ended's 256 KB tail (261,576 to 484,944 bytes), so the walk met only attachments
and answered "not ended". The prototype had cut just after the summary, before them. Taken: a walk that runs out
reads 4 MB, as the module's other tail readers do (the verifier's timing: 5 to 22 ms at 4 MB, against 0.5 to 2 ms at
256 KB - paid only when the short walk runs out). The test gains a transcript whose attachments alone pass the short
tail, after an idle compaction (ended) and inside a turn (not ended); row r2 (the longer read taken out), RED, with r1.
THE SWEEP at the round (every compaction in every project's transcripts, `rg -l '"compact_boundary"'`: 172 files;
each transcript cut where the session stood, up to the first answer or prompt after the boundary, cuts with a
command's meta record between left out as NOTE 1's): 69 idle compactions, all read ended; 234 compactions inside a
turn (a tool's result or a prompt before the boundary), none reads ended; 81 compactions after an ended turn without
the idle notice (a new prompt or a command next), all read ended - the session stood between turns. NOTE 1 (a typed
`/compact` or `!` command leaves a meta `user` record read as a turn; main too) is not this piece's.
The suite at the round: "394 passed, 5 warnings in 928.17s".

## Files

- mishmeret/role_usage.py: turn_ended passes over a compaction's summary, and a walk that runs out reads 4 MB; its
  docstring.
- tests/test_board.py: test_the_board_shows_a_role_idle_once_its_turn_ended gains five placeholder transcripts - an
  idle compaction after an ended turn (ended; the corner idle), a compaction inside a turn (not ended), a prompt
  after an idle compaction (not ended), and the round's two whose attachments pass the short tail (after an idle
  compaction, ended; inside a turn, not ended).
- notes/missed-ring/mutations.json: r1, the pass-over taken out, and r2, the longer read taken out, each RED; its
  entry in .claude/skills/mutation-drill/manifest.json (Board #80 A).
