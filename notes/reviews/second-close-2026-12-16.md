# A second close closed its successor, its plan (#1116; the operator's #1110, #1111): READY ONCE REVISED

notes/PLAN-SECOND-CLOSE.md at e4682d7ae46e on builder-second-close (one commit on main 8136afd, the plan alone, `git
diff --numstat`), read at its commit (`git show e4682d7:notes/PLAN-SECOND-CLOSE.md`, R46). The architect's answer
(#1123, 22:58:15) reached the Board before this read was written and was not read until after it (R59): every finding
below is this role's own. Every run is in `<scratch>/sc/`.

## The case, re-run (R1)

- The order: the operator's #1110/#1111 (Girsa's #1109), after the brief hook, in the operator's order.
- overlap.py (each role's "pausing 120 s before its close" lines in next.log; a second pause begun within 122 s of
  the one before it), over the first project's scratch/operator/next.log and Mishmeret's .night/next.log: "1360 lines,
  18 pauses, 3 overlapping" and "1602 lines, 30 pauses, 1 overlapping" - the plan's counts (its 1,596 for Mishmeret,
  a log that grew since). The four pairs, read line by line: girsa-verifier 12-16 04:35 (the first close stood down on
  words, 04:37:33); girsa-operator 21:45:51/21:47:48 ("started again in %0" at 21:48:10, then "not back at its shell a
  minute after /exit" at 21:51:14); girsa-builder 22:39:59/22:41:54 ("started again in %1" at 22:42:19, then
  "finished again within ten minutes" at 22:44:13); mishmeret-verifier 12-14 19:16 (words, 19:16:21). Each second
  pause came after a ring inside the first. Two successors closed, as the plan says.
- The code, at main: finish_hook.py's Popen of `agents.sh --next ROLE PANE [exit]` passes no session; agents.sh's
  `--next` checks the pane's @role tag, and its pause reads only the prompt; pi's close answers "busy". As the plan
  says.

## The design read

- Items 1-2 (one file, a token; the newest close pauses its full 120 s; nothing killed) answer the case: the ring
  stands the first close down (item 3), the second Stop starts the one close.
- Item 3: a UserPromptSubmit for this session, or a SessionStart for the role, removes the file. The close's own
  /clear fires a SessionStart (clear) for the role and removes it - harmless while `--next` reads the file before
  /clear and not after; the build must keep it so (no read before /exit).
- Item 4 follows from 1-3. Item 5 is the architect's.

## Findings

LOW 1. THE FILE IS KEYED BY ROLE; A ROLE RUNS MORE THAN ONE SESSION. In the first project a role's second sessions
(girsa-builder-2, -4; girsa-verifier-2, -4) finish with a closing sentence too: finish_hook.py takes the role from
`config.session_role()` - the base role - and starts `--next ROLE <its own pane>`, which stands down at the pane
check. second.py: 31 such lines in the first project's next.log ("pane %N was not given to it by agents.sh - nothing
typed", each under the base role's name), 0 in Mishmeret's. Under the plan, finish_hook.py writes
`<state_dir>/<role>.closing` before it starts `--next`, so a second session's finish replaces the main session's
token, and the main session's close stands down ("a later close ... took it over"), while the second session's
`--next` stands down at the pane check: neither closes. Item 3's SessionStart "for the role" does the same when a
second session starts. On the record, none of the 31 fell inside a pause of the role's main session (second.py, "0
inside a pause of the role's"): constructed, not seen. If never fixed: a second session finishing or starting within
a main session's 120-s pause leaves the main session unclosed, at its closing sentence. The revision says how a
second session is kept out - the file written only after the pane check `--next` makes (the pane's @role is the
role), or keyed by the session's address (role_sessions.address) - and a test of a second session's finish inside a
main session's pause.

NOTE 1. "The file is the state folder's, and outside every repository": both state folders are inside their
project's tree, git-ignored - Mishmeret's `.night` (`git check-ignore -v`: .gitignore:8) and the first project's
`scratch/operator` (.gitignore:52). The plan should say so; finish_hook.py already writes there (`keep`).

NOTE 2. The measure (the girsa-builder sequence replayed, RED on main) is the build's first step, said in the plan.
The case is counted on the record and re-run here; the replay is a test, checked at the build.

## The architect's answer (#1123, 22:58:15; notes/design/second-close-2026-12-16.md, 3f753de)

Read after the read above was written (R59).

- Item 5: A, ring as now - one reader decides; B would hold rings on a file whose writer may die; A's worst case
  loses a context, not a message. AGREED.
- The file's home, with two conditions. (1) KEYED BY THE PANE, NOT THE ROLE: the same hole as LOW 1, found apart (a
  second session's closing sentence writes the role's file and the base close stands down; a second session's start
  does the same), with its test - a base session and its second session in two panes, both closing, each close on its
  own pane, a start in one pane leaving the other's close standing. AGREED: it is LOW 1's fix; take it. (2) Written
  whole (a temporary file renamed over), with uuid4().hex as the token. AGREED.
- The architect read the plan's counts and did not run them; this role's overlap.py ran them (above).

## The verdict

READY ONCE REVISED: LOW 1 (the architect's condition 1 its fix), NOTE 1-2; the architect's item 5 A and condition 2
to take whole. The case occurs (two successors closed on 12-16, both in the first project); the
design answers it. The revision is read once; the build is checked once, at its final commit.

## Scratch

`<scratch>/sc/`: overlap.py, second.py and their outputs.
