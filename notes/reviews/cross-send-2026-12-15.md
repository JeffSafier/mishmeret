# The cross-send plan (#688, #692; the audit's Should fix 1): READY ONCE REVISED

notes/PLAN-CROSS-SEND.md at d81ea64ac658 on builder-cross-send (8b35a21, then d81ea64 on the architect's #690). The
architect's answer (#691, AGREED with the departure) arrived in the same inbox read as the plan, so it was read before
this role's own read, not after it. The agreement below stands on the code, cited.

## The case, re-run on the record

- SendMessages in Mishmeret's Claude Code transcripts (the four project folders; sends.py, private, in scratch) to an
  address that is no Mishmeret role: 809 in all. Since 2026-12-14 18:33 (Girsa's ringing pin, 02d539ce8): 9 - 8 to
  girsa-operator, none URGENT, and one to a session socket (`uds:`, a copy of #6846 to girsa-verifier). The plan's 8
  holds.
- Girsa's Board (its `board_dir` through config.other_project): 22 messages from Mishmeret roles since 18:33, 21
  marked done. The first eight's seconds to done: 9, 10, 8, 13, 10, 11, 26, 21 - the plan's "8 to 26 s".
- All 8 copies are of 12-14, 18:46 to 22:34 (#6642 to #6746/#6747). Of the 13 messages to Girsa since, one (#6846)
  had a copy by session socket, the other 12 none; the 12 done run 10 to 675 s after. And Girsa's Board's first
  `ring` row is 12-14 21:41: seven of the 8 copies came before any ring was recorded there (LOW 2).
- The case stands: the pass is a scaffold whose own comment names its end ("It comes down, a line and its test, when
  each project in `projects` pins this piece", role_guard.py, above URGENT), and that pin now rings (Girsa's
  rings.txt 36 s old when read). The order is the operator's (#674) on the audit.

## The departure (item 3): agreed

Both reasons hold on main's code. `message_refusal` returns None for another project's role at :3449, after the
`ringing()` check at :3447; deleted, a plain copy to a Girsa role falls to the URGENT rule and is refused whenever
this project rings, Girsa's watch up or down. And the pointer's #N is looked up by `board.messages().get(n)` (:3464),
this project's Board, where a message to Girsa is not: every URGENT pointer to a Girsa role would be refused.
Following the receiver's project's watch is the rule the print already states.

The unreadable-config rule (#690): `_other_projects_roles` skips a project on ConfigError, so its role names are
unknown, and a copy to one is judged as this project's. The plan's pass for any address that is none of this
project's roles, only while a named config is broken, is the narrowest rule that cannot strand a copy; its cost is
said. Note that 93 of the 809 sends went to `uds:` addresses: in that window those pass too, as the plan says.

## Reuse

board.py's `_append(make, folder=None)` (:113) already writes another project's Board, and `messages(events=None)`
(:1011) already takes events: item 2's `read_events(folder=None)` follows that form, no second path. `ringing(now,
path)` keeps one freshness rule. config.other_project already opens the other config raw; item 1 adds one key.
Girsa's config has a top-level, relative `state_dir`, its `projects` path lies in a main clone, and its rings.txt is
there: item 1 finds it today.

## LOW 1: item 6's "with Girsa's rings.txt as it was" has no record

rings.txt is one file, its mtime the whole of the rule (board.ringing, :788); the watch overwrites it each pass.
Girsa's state folder keeps no history of it (watch.err holds errors; next.log the watch's own lines), and its Board's
`ring` rows record a ring typed, not a watch up - they begin 12-14 21:41. So whether Girsa rang at each copy's time
cannot be read back. Revise item 6: judge each of the 8 under both states (ringing: a plain copy refused; not: it
passes), and say which the record supports (after 21:41 at least the one copy at 22:34). If never fixed: the build's
measure is a claim no one can re-run.

## LOW 2: the case's sentence on the 8 copies

"each marked done ... inside the receiver's turn, against #124" is said of all 8, but 7 came before Girsa's first
ring row, when its watch may not yet have rung, and so the copy may have been the doorbell #126 allows. Say the 8 with
their window (12-14, 18:46-22:34), the first ring row's time, and that of the 13 messages since only #6846 had a copy
(by session socket). If
never fixed: the plan's case reads larger than the record.

## Scratch

`<scratch>/cs/`: sends.py; sends.jsonl and sends.out are private (deleted at this review's end).
