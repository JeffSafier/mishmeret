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

## The build (#696) at 7757065: READY TO LAND

builder-cross-send, head 77570658c689e788d89aea69040cc25ed5c59107: d81ea64, 98435e4 (LOW 1-2 revised), 7757065 (the
build), on main 180c8ca. `git range-diff 180c8ca..d81ea64 180c8ca..7757065`: the plan's two commits `=`. Every run on
a `git clone -s` of 7757065 (`<scratch>/xs/c/`).

The case, run (`<scratch>/xs/case.py`): a stand-in Girsa in scratch (Girsa's config with its Board and state folder
moved there, one open URGENT #1 from `Mishmeret/mishmeret-verifier`), a copy of this project's config naming it, this
project ringing. Each SendMessage as mishmeret-verifier through main's pinned guard (943c99a) and the build's:

| SendMessage | main | build |
|---|---|---|
| plain copy to girsa-operator, Girsa ringing | 0 | 2 |
| `URGENT: message #1 ...`, Girsa ringing | 0 | 0 |
| `URGENT: message #2` (none), Girsa ringing | 0 | 2, "there is no message #2 on Girsa's Board" |
| `URGENT: message #1` to girsa-builder | 0 | 2 |
| plain copy, `girsa-operator [a1]`, Girsa ringing | 2 | 2 |
| plain copy, Girsa's rings.txt an hour old | 0 | 0 |
| plain to `uds:...`, Girsa readable | 2 | 2 |
| Girsa unreadable: plain to girsa-operator | 2 | 0 (#690) |
| Girsa unreadable: plain to mishmeret-builder | 2 | 2 |

The refusal names Girsa's Board and `--to Girsa/girsa-operator`. Each guard run took 0.06-0.07 s. Reading Girsa's
real Board (27,150 events) through `board.read_events(folder)` and `messages()` took 0.05 s, three times. The build's
config.py on this project's real config finds Girsa's real rings.txt in its state folder: 48 s old,
`ringing(path=)` True.

Rule 45's like for SendMessage (`<scratch>/xs/r45s.py`): every distinct (role, to, message) SendMessage in
Mishmeret's four transcript folders, as the role its transcript ran as, through both guards on the stand-ins. 794:
353 to a Girsa role, 392 to a Mishmeret role, 46 to `uds:`, 3 other.
- Girsa ringing: 351 changed, all to a Girsa role, 0 to 2 (350 plain; 1 URGENT pointer, refused "there is no
  message #N on Girsa's Board", the stand-in's);
  the 2 unchanged had no role on the record (an empty `agent_type`), which both guards let pass. Faults 0.
- Girsa not ringing: 0 changed, faults 0.
- So nothing outside a Girsa role changes, and a Girsa role changes only while Girsa's watch rings. Rule 45 for
  Bash: role_guard.py's diff touches message_refusal and `_other_projects` alone (read).

Measures re-run:
- notes/cross-send/mutations.json through mutate.py, `tests/test_guard.py tests/test_board.py -k "pointer_alone or
  another_projects_role" -q -x`: BASELINE passed, c1-c9 RED, each by its rule's test.
- That selection: 2 passed. The suite: 385 passed, 5 warnings (test_shipped_skills' re-read reminders; the fifth
  for mishmeret-landing, which names board.py), 348 s.
- `git merge-tree --write-tree main 7757065`: rc 0.

Reuse: `read_events(folder)` and `ringing(path=)` widen the existing functions, `_append` and `messages` were
already folder-ready, and `other_project` gains one key. No new reader.

NOTE 1. other_project finds rings.txt under the folder that holds the other config's `.claude/` or `.mishmeret/`.
Its docstring says that is where the other project's own ringing() reads it "under its main clone". That holds
while `projects` names a main clone's config, as Girsa's entry does (found, 48 s old). Pointed at a worktree's
config, the guard would read that worktree's state folder.

NOTE 2. The four briefs' SENDING line says "To another project's role (`--to Girsa/<role>`), the copy send prints,
until that project's pin rings." After this build, send prints the copy while that project's watch does not ring,
and "send nothing more" while it does. The briefs' owner may want "watch" for "pin".

NIT 1. docs/REFERENCE.md's `projects` paragraph still says the other config is read "for its Board's folder, its
roles' names and its accept list alone". Its `state_dir` is now read too.

NIT 2. Seven added lines are over 120 characters: role_guard.py's refusal head (183) and two of its strings (122),
the `[ref]` line (122), two board.py lines (121), and one test line (122).

## The new head 3d68319 (#719): READY TO LAND

builder-cross-send rebased on the drill's landing, head 3d68319e96c3d30b209a18bcdfb48c49cf3cf720. `git range-diff`
of 7757065 against it: four `=`, then 3d68319. That commit adds notes/cross-send/mutations.json's entry to the
drill's manifest and REFERENCE.md's "its watch's `state_dir`" (NIT 1). Checked on a `git clone -s`
(`<scratch>/mh/xs/`).
- drill.planned() with `--only notes/cross-send/mutations.json`: 9 jobs, 0 apart. c1-c5 on role_guard.py, c6 on
  config.py, c7-c9 on board.py, each with the selection recorded.
- mutate.py with that selection on the head: BASELINE passed, c1-c9 RED.
- tests/test_mutation_drill.py: 2 passed. The suite: 387 passed, 5 warnings, 388 s, at idle 69%.
- merge-tree with main: rc 0, and with the check-eperm head before it: rc 0.

NIT 3. The edited REFERENCE.md line is 129 characters, one more line over 120 (41 to 42). NIT 2 stands, as the
builder records.

## Scratch

`<scratch>/mh/xs/`: the new head's clone; mxs.out, txs.out, suite-xs.out beside it.
`<scratch>/cs/`: sends.py; sends.jsonl and sends.out are private (deleted at this review's end).
`<scratch>/xs/`: c/ (7757065), case.py, r45s.py, two.py, case.out, r45s.out, mut.out, suite.out. The stand-ins g/
and mm/, holding copies of the two configs, deleted at this review's end.
