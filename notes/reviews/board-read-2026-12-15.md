# The Board's record read once, then by its new bytes (#737, #741): READY at b7539a3

notes/PLAN-BOARD-READ.md, the audit's Should fix 3, on builder-board-read: baed00b (#737), then b7539a3 (#741),
which takes the architect's answer (#739/#740; notes/design/board-read-2026-12-15.md, conditions 1-4). Reviewed at
b7539a322560cac97e4948892f3d63ee8264f2f0. My read was written down (scratch) before I read #740; the conditions are
folded in after it, below.

## The case, re-run on the record

- The code: every `/api/board` request runs `board_view()`, which reads and parses the whole record
  (`board.read_events()`), builds the view, then hashes it for the 204 (board_server.py:823-824, :937-944). The page
  polls every 5 s (`setInterval(() => refresh(false), 5000)`, :509), with no check for a hidden tab.
- The records: Girsa's 14,919,006 bytes, 27,380 rows; Mishmeret's 1,965,060 bytes, 4,401 rows (read in place, line
  counts). The plan's copy was 14,908,100 bytes and 27,361 rows; the record has grown since.
- The running servers (`ps`): Girsa's page (port 8450) 157.65 s of CPU in 55:31, about 4.7% of a core; in the minute
  23:25:41-23:26:41, 0.54 s (0.9%). Mishmeret's (8451) 19.77 s in 2:18:54 (0.24%); 0.04 s in that minute.
- The plan's measures, re-run on a scratch copy of Girsa's record under Mishmeret's config, LIVE stubbed empty, with
  idle at 30% before and 8% after (`<scratch>/br/timing.py`): `read_events()` 0.096-0.117 s, `board_view()` warm
  0.182-0.198 s (medians of 5, three rounds). The plan's 0.115-0.191 and 0.22-0.29 s were taken under other load;
  the parse is 50-60% of the view here.
- `board.py wait` calls `items()`, a whole read, every 5 s (board.py:1343-1359), as the architect says.

The case occurs: a polling page pays the whole parse on every poll, and its size grows with the record.

## The design

Agreed:
- (1) in read_events, with conditions 1-3. The kept parse in Girsa's record holds 35 MB here (tracemalloc, 27,403
  events), as the architect's 35.2 MB, against the server's 54 MB resident now.
- (2) the server's kept answer, keyed by the record's state and Live's read time (condition 4), within 5 s. The view
  reads more than the record (Live, the clock's day, session facts, history, usage.json, config), so the 5 s bound is
  the right cap.
- Reuse: (2) follows Live's own keep-for-EVERY rule (board_server.py:621-640). The rows-shared claim holds on a grep:
  the in-place writes in board.py and board_server.py are to fresh dicts (`statuses`' `st`, `with_facts`' `out`) or
  to rows being built.

## NOTE 1: the existing wheel, and the busy hour

role_usage._parsed (role_usage.py:515-520) already keeps a parse in the process, by the file's (size, mtime), and
parses the whole file again when it changes. The plan does not name it.
- Its rule on Girsa's copy: `read_events` 0.0001 s while the record is unchanged, `board_view()` 0.077-0.162 s, the
  same view.
- On the record, a new row reached Girsa's Board in 858 of the last 24 hours' 17,280 five-second slots (5.0%), and
  Mishmeret's in 519 (3.0%). Girsa's busiest hour had 229 rows.
- So the whole parse again on change would save about 95% of the parse per poll over the day, and at least 68% in
  the busiest hour. The plan's offset saves nearly all of it, at the cost of its rules. Condition 2 checks those
  rules, and the busy hour is the offset's case. The plan may say so in a sentence.

## NOTE 2: the kept answer and one tab

The page polls every 5 s, and the answer is kept 5 s at most, so one tab's next poll finds it expired. (2) serves a
second tab, or two polls inside one Live read. One tab's saving is (1)'s alone.

## NOTE 3: condition 2's check sees the last line

Comparing the last whole line's bytes catches an edit in place that grows the file or moves that line. An edit of
the same length earlier in the file is not seen. Production only appends (`_append`, mode "a+"); tests write the
record with `write_text` (truncate, same inode), as at test_guard.py:2918, test_sessions.py:1007 and
test_board.py:497.

## NOTE 4: the case's size

The audit's "6-9% of a core per open tab, all day" is a tab polling every 5 s. Girsa's server averaged 4.7% over 55
minutes, and used 0.9% in the minute sampled. It is real, and it varies.

## The build (#770) at 16e69e2: READY TO LAND

builder-board-read, head 16e69e2d4f4bc08a504efcb858057612aabb3daa: ce8826a (the offset version) and 16e69e2 (the
architect's #748: read_events through `role_usage._parsed`, NOTE 1's wheel). Checked on `<scratch>/bb/c`.
- The case, its measure re-run (`timing.py`, the build's code, a scratch copy of Girsa's record, 14,989,202 bytes,
  LIVE empty): the first read 0.087 s; a read again 0.24 ms; board_view on the kept parse 0.081 s, after a row
  appended (a whole parse) 0.178 s; board_answer twice in one Live read: 1 build. The builder's: 0.095 s, 0.21 ms,
  0.064 s, 0.158 s.
- notes/board-read/mutations.json by its manifest selection: BASELINE passed, b1-b9 RED.
- My probes: p2, p3 (items() and messages() changing a kept row in place) RED - condition 3's test holds them.
- No reader writes into a shared row: every `read_events()` caller read; the writes in board.py are to new rows,
  the server's landings are `dict(landing, ...)` copies.
- The cache key is the stat before the read, and the record only grows: a row appended during a read is parsed
  again at the next call. `import role_usage` in read_events: 1-5 ms once (`-X importtime`); the guard has it.
- The suite: 389 passed (420 s). `git merge-tree --write-tree main 16e69e2`: rc 0.

NOTE 5. The answer's key carries the record's inode, untested: probe p1 (the key without it) is GREEN. A record
replaced by another of the same size within 5 s and one Live read would be served from the old build; Live.EVERY
bounds that at 5 s, and the record is only appended to. No fix asked.

Landed 2bf59c0..2c66993 as checked: `git range-diff` of the four commits, each `=`.

## Scratch

`<scratch>/bb/`: c/ (16e69e2), probe.json, probe.out, mut.out, timing.py, timing.out, suite.out; the record's copy
deleted after the run.
`<scratch>/br/`: timing.py, timing.out, mine.txt (my read before #740). The copy of Girsa's record was deleted after
the run.
