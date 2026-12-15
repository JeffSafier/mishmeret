# The Board's record read once, then by its new bytes (the audit's Should fix 3; the operator's #674, Board #82 A)

## The case

notes/design/audit-2026-12-15.md, Should fix 3: the Board's record is one append-only file, and every read parses
all of it. The page polls `/api/board` every 5 s; each poll reads and parses the whole record, builds the view from
it, and hashes the view to answer 204 when the page holds it already - so an unchanged answer costs the same as a new
one. The audit measured Girsa's record at 14.6 MB, 26,618 rows, about 6-9% of a core per open tab, all day, on a
machine whose idle the reviewer rations; both costs grow with the file.

Measured here (scratch prototype, `prof.py`, `proto.py`; Girsa's record copied to scratch, 14,908,100 bytes, 27,361
rows, judged under Mishmeret's config and its four roles, LIVE stubbed empty):
- `read_events()` 0.115-0.191 s (0.29 s under the profiler); `board_view()` 0.64-0.68 s cold, 0.22-0.29 s warm
  (median of 5, three rounds). The parse is about 40% of a warm view; json.loads alone 0.20 s of 0.68 under cProfile.
- The prototype's incremental read (the parse kept, by the file's inode and the offset of its last whole line;
  only new bytes read): the first read 0.159 s, again 0.6 ms, after one appended row 0.5 ms, and the same events as
  a full read. `board_view()` on it: median 0.077-0.117 s against 0.221-0.289 s on a full read, the same view (JSON
  compared, sorted keys). About 60% less per poll.
- Not measured: Girsa's own config (more roles, so more per-role scans of the events; the share of the parse is
  smaller there); the watch's passes, which run `board.py` in new processes (the audit: the command-line tools
  stay as they are until one parse passes about a second).

## The build

1. `board.read_events(folder=None)` keeps each record's parse in the process: {path: (inode, offset, events)},
   under a lock. A read opens the file, and when its inode is the kept one and its size is not below the offset,
   parses only the bytes from the offset to the last newline; else it parses the whole file again (a record
   replaced or cut). A last line with no newline yet is left for the next read - `_append` writes a row and its
   newline in one write under its lock, so a reader without the lock can see one half-written; `_events`'s rule for
   a line that is not whole (skipped and named) is unchanged. It returns a new list each call, so a caller's list
   change does not reach the kept one. The rows themselves are shared: every function that builds the view copies a
   row before changing it (`dict(e, ...)`: items, qas, messages, with_facts; plans, held and landings return rows
   unchanged) - a test holds it.
   A process that reads once and exits - each `board.py` command, statusline.py, the role guard's hook - gains
   nothing and loses nothing; the page's server, the one long-lived reader, gets the kept parse.
2. `board_server`: the `/api/board` answer (the view's body and its hash) is kept and served again while the
   record's (inode, size) is the same and it is younger than `Live.EVERY` (5 s) - every open tab shares one build
   per interval. A record that grew (a send, the page's own POST of an answer) builds anew at the next poll, so the
   page shows its own answer at once, as now.
3. docs/REFERENCE.md (:452, the page's server): a sentence.

## The tests

- tests/test_board.py: after a full read, appended rows are read alone and the events equal a fresh parse; a row
  written in two halves is read once whole (the half not taken); a record replaced (new inode) or cut is parsed
  anew; a caller's change to the returned list does not reach the next read; `board_view()` twice on the kept parse
  equals the view on a fresh process's read, and the events are unchanged after it (a row changed in place would
  fail it).
- The server: two `/api/board` polls within 5 s build the view once; an append between them builds anew; a 204
  for a hash it holds.
- Each rule red with it taken out: notes/board-read/mutations.json; its manifest entry.

## Files

mishmeret/board.py, mishmeret/board_server.py, tests/test_board.py, docs/REFERENCE.md,
notes/board-read/mutations.json, .claude/skills/mutation-drill/manifest.json (Board #80 A).

## Asked

- mishmeret-verifier: the plan's review.
- mishmeret-architect: keeping the parse in `read_events` itself (one function, the server its one long-lived
  caller), or in the server alone, as the audit wrote? The prototype's numbers are the same either way.
