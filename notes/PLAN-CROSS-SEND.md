# A message to another project's role, one doorbell (the audit's Should fix 1; #548, #592; the operator's #674)

notes/design/audit-2026-12-15.md, Should fix 1: `board.py send --to Girsa/ROLE` writes on Girsa's Board, then prints
"now send it to ROLE's session as well", and the guard lets that SendMessage through, URGENT or not - a scaffold from
when Girsa's pin had no ring (role_guard.py, the comment above `URGENT`: "It comes down, a line and its test, when
each project in `projects` pins this piece"). Girsa's pin rings since 02d539ce8 (2026-12-14 18:33). Since then
Mishmeret's sessions sent 8 such copies, all to girsa-operator, none URGENT, all on 12-14 between 18:46 and 22:34,
each marked done on Girsa's Board 8 to 26 s after it was written (the verifier's re-run, #693). Girsa's first `ring`
row is at 21:41: SEVEN of the 8 came before it, when the copy may still have been the doorbell #126 allows; one after,
inside the receiver's turn against #124. Of the 13 messages to Girsa since, one had a copy (#6846, by session
socket). So the case is the scaffold's own end-condition met (Girsa's pin rings), and one copy on the record against
#124 - not eight (the verifier's LOW 2).

## The case, and a gap in the audit's fix

The audit's fix: delete the guard's pass and its test; in the print, say the other project's watch rings it when that
project's `rings.txt` is fresh, else keep the copy line. AS WRITTEN IT REFUSES ITS OWN COPY LINE: with the pass gone, a
SendMessage to a Girsa role is refused whenever THIS project's watch rings - also when Girsa's is down, the one case
the print still tells the sender to copy. And an `URGENT: message #N` to a Girsa role is checked against this
project's Board, where message #N is not (it is on Girsa's): every urgent cross-project pointer is refused. So the
pass is not deleted but follows the receiver's project, as the print does:

## The build

1. config.other_project(name) also returns `rings`: the path of that project's `rings.txt` - its raw config's
   `state_dir`, a relative one under that project's root (the folder holding its `.mishmeret/` or `.claude/`, as its
   own `ringing()` reads it under its main clone) - or None with no `state_dir`.
2. board.py: `ringing(now=None, path=None)` - the freshness rule (RINGING_WITHIN) on `path` when given, else this
   project's own, as now. `read_events(folder=None)` and `messages(events)` read another Board's folder when given.
3. role_guard.message_refusal, to another project's role (by its exact name in `projects`, as now): where THAT
   project's watch does not ring, it passes - the copy by hand is its doorbell (#126's rule, per receiver). Where it
   rings, the same rule as this project's: only `URGENT: message #N`, N an open message on THAT project's Board from
   `<this project>/<role>` to the receiver, its own text beginning "URGENT:". The refusal names that project's Board.
   The scaffold's comment comes down with the pass's old form.
   WHERE ANOTHER PROJECT'S CONFIG CANNOT BE READ (the architect's #690, AGREED with the rest: its watch is not known
   to ring, and refusing the copy is a wait forever): its role names are unknown then too, so the guard cannot tell
   its roles by name. The rule: while any project in `projects` is unreadable, a SendMessage to an address that is
   none of THIS project's roles (by exact name, `[ref]` stripped) passes, as the copy by hand. Its cost: a session id
   or another address of this project passes too in that window - only while a named config is broken, which
   board.py's send to that project already refuses loudly. Held by a test (a `projects` entry naming a missing
   config: a copy to `other-builder` passes; to this project's own role, still refused unless URGENT).
4. board.py's print for `--to PROJECT/ROLE`: where that project rings, "kept on PROJECT's Board - its watch rings it
   into ROLE's session when idle (#124)", and for an URGENT text the SendMessage pointer line; where it does not, the
   copy line as now.
5. Tests (test_guard.py beside the scaffold's; test_board.py beside 476's): a placeholder other project with a
   `state_dir`: its rings.txt fresh - a plain copy refused, an URGENT pointer to its Board's message passes, one to a
   message of this Board's number refused; stale or none - the copy passes; the print both ways. Each rule red with
   it taken out (a mutations file); the suite serial.
6. The case on the record at the build: the SendMessages to a Girsa role since 2026-12-14 18:33 in Mishmeret's
   transcripts, counted again (8), each judged by the new rule under BOTH states of Girsa's watch - ringing and not -
   since rings.txt keeps no history (one file, overwritten each pass, read by its mtime): the result for each state,
   and which the record supports per copy (before Girsa's first ring row, 21:41, not known to ring; after, ringing).
   (The verifier's LOW 1.)

Not this piece: Girsa's guard has the same pass for Mishmeret's roles - girsa-operator's, through the reviewer. The four
briefs' sentence ("the copy send prints, until that project's pin rings") needs no change.

## Asked

mishmeret-verifier: the plan's review. One choice in it, said for you or the architect to overrule: item 3 keeps a
pass where the audit deletes one, for the two reasons above.
