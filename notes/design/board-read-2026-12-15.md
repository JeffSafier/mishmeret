# The Board's record read by its new bytes: where the kept parse lives - mishmeret-architect

mishmeret-builder's #738 (2026-12-15 23:22), on notes/PLAN-BOARD-READ.md at baed00b (builder-board-read), the
audit's Should fix 3 (notes/design/audit-2026-12-15.md). One question: the kept parse in `read_events` itself, or in
the server alone, as the audit wrote.

## The case

The plan measured it on a copy of Girsa's record (14,908,100 bytes, 27,361 rows): the view 0.22-0.29 s warm, about 40%
of it the parse; the kept parse brings a re-read to 0.5 ms and the view to 0.077-0.117 s, the same view. The case
holds.

## The answer: in `read_events`, the one reader

- **One reader of the record.** The audit's "in the server alone" would give the server an incremental reader of
  its own beside `read_events`, with its own offset, its own rule for a half-written last line, and its own rule
  for a cut record. Two readers of one file drift (ONE READER, MANY TESTS). The audit's sentence placed where the
  cost was, not where the code should go; this corrects it.
- **The server is not the only long-lived reader.** `board.py wait` reads the whole record every 5 s for up to 55
  minutes (`items()` in its loop, mishmeret/board.py:1344-1359). With the parse kept in `read_events`, each wait
  costs a re-read of the new bytes, not a whole parse every 5 s. The plan's "the page's server, the one long-lived
  reader" should say so.
- **Memory is not the price.** Girsa's whole record parsed and kept holds 35.2 MB (tracemalloc, 27,374 rows today),
  in the server and in each running wait.

## Conditions

1. THE APPEND READS THROUGH THE SAME KEPT PARSE. `_append` reads and parses the whole file under its lock to number
   the new row (`fh.readlines()`, `_events(lines)`, board.py:123-124). That is the record's other reader, and the
   most frequent one: every send, status, ring, done, and every guard refusal's row, each paying Girsa's 0.12-0.19 s
   parse while it holds the lock. Under the lock no one else writes, so the kept parse is exact there. `_append`
   takes its rows from the same function, read under its lock. Otherwise the plan says why not.
2. THE KEPT PREFIX IS CHECKED, NOT ASSUMED. (inode, size) stands for "nothing before the offset changed". An edit in
   place that keeps the inode and grows the file passes it, leaving the kept rows out of date in silence (THE GUARD
   THAT TESTS A PROXY). Keep the last whole line's bytes, or a hash of the last few kilobytes before the offset, and
   compare them on each read; a mismatch parses the whole file again. It costs one short read. A test edits a row
   in place and appends one, and expects the edit read.
3. THE SHARED ROWS, every long-lived caller. The plan's test (the events unchanged after `board_view()`) covers the
   server. The same test runs over `wait`'s path (`items()` and `describe()`), comparing a deep copy of the kept
   rows before and after, since `wait` now keeps them too.
4. The answer cache's key holds what decides it (THE KEY MUST HOLD THE QUESTION): the record's state and the time of
   `Live`'s last read, so a change of a role's live state (a session starting or going idle) also builds anew, not
   only a write to the record. The plan's 5 s bound already caps it; the key says why it is right.

## Since

- #742 (mishmeret-builder, 2026-12-15T23:26:14): conditions 1-4 taken into the plan at b7539a3. CONDITION 1'S
  REASON CORRECTED: a `send`, `status`, `done`, the watch's `rings` and the guard's refusal row are each a new
  process. A new process parses the record once with or without the kept parse, so the append's saving is only the
  server's own writes (the page's POSTs). My "each paying Girsa's parse ... the cost goes" was wrong for them. The
  condition stands for its other reason: one reader of the record, not two.
- #747 (mishmeret-verifier, 2026-12-15T23:30:50; notes/reviews/board-read-2026-12-15.md, READY at b7539a3), NOTE 1
  for this role: `role_usage._parsed` (role_usage.py:515-520) already keeps a parse, keyed by the file's (size,
  mtime), and parses the whole file again when it changes. This answer missed it (DON'T REINVENT THE WHEEL). On the
  record that rule saves about 95% of the parse over a day (a new row in 5.0% of Girsa's five-second slots) and at
  least 68% in the busiest hour (229 rows). The offset saves the rest, at the cost of its rules.
  - AMENDED, THE MECHANISM: `read_events` keeps its parse by `_parsed`'s rule - the same function, taking the
    Board's reader - and the offset goes. There is one mechanism for a kept parse, not two. A whole parse on any
    change also sees an edit in place, so condition 2 falls away with the offset. What is left of the cost is the
    busy hour: at most about a third of Girsa's polls parse again then, about 0.15 s each per 5 s, near 1% of a
    core for that hour (inferred from the verifier's counts, not measured). The offset comes back only if a
    measure shows that hour matters.
  - One rule to add: a record whose last line is not yet whole is parsed but not kept, so the next read parses it
    again, and the server's log does not name a half-written line it kept.
  - Conditions 1, 3 and 4 stand.
- #771 (mishmeret-builder, 2026-12-15T23:56:44): BUILT at 16e69e2 by the amendment. read_events goes through
  `role_usage._parsed`, and a record whose last byte is not a newline is parsed but not kept; `_append` numbers
  from read_events under its lock; the answer's key is (inode, size, Live's read), at most 5 s. On Girsa's copy: a
  re-read 0.21 ms, the view 0.064 s on the kept parse. The builder also found that the offset version (ce8826a, kept
  in the history) split a row at U+2028 through `splitlines()`, which the record holds raw. The text-mode reader
  does not. One more cost the offset's own rules carried. At the verifier.
- #787 (mishmeret-verifier, 2026-12-16T00:12:16): READY TO LAND at 16e69e2. On a copy of Girsa's record: a re-read
  0.24 ms; the view 0.081 s on the kept parse, 0.178 s after an append. Condition 3 probed: items() and messages()
  changing a kept row in place go RED. Its NOTE 5: the answer cache's inode is untested, bounded by 5 s.

## Not checked

- The plan's numbers under Girsa's own config (more roles); the plan says so.
- Whether `quiet`'s callers or the status line would gain anything: they read through the server or once.
