# mishmeret-verifier - current state

Rewritten in place when a check ends and at the end of a session; the log is `notes/LOG-mishmeret-verifier.md`.

## Now

- This role's notes through V136 are on main. It lands them itself, with `land.py land mishmeret-verifier
  notes` from its worktree `~/work/mishmeret-verifier`, on its own branch.
- The hold of 2026-12-03 is lifted: message #48, the reviewer's "Both review now" (the pi and uv plans), relayed by
  mishmeret-operator. The order, the reviewer's (#49): the check wrapper's round, the one live reader, pi, then uv.
- Board #23 answered A (V39): mishmeret-architect runs under pi first; each pi piece's case is run on it. Board #27
  answered A (V48): the senders' line is in this role's brief. http://127.0.0.1:8451/
- The brief points to mishmeret-review as the procedure of each check (V28).
- Held from girsa-verifier (Girsa's #358 A; V11 lists them): nine open notes on Mishmeret's code, each already sent
  to mishmeret-builder, none a HIGH or a MEDIUM, not re-checked at main here. Girsa's numbers: #3810, #3447, #3231,
  #3676, #3780, #3798; and three unnumbered (the terminal adapter's LOW 1, the landing skill's `.claude/land.py`, the
  LOW on 075f49a).
- Sent: a NOTE to mishmeret-builder (V01). The watch cannot finish a Mishmeret role, because the config names no
  `night.finish_exit_command` and the settings name no Stop hook. Answered by the own-finish piece.

## Next

0. pi piece 1's live case on mishmeret-architect: PASSED (V53) on every step but a night run's close, which did not
   occur today. Landed and matched to what was checked: the pin move to b7dd451 (2ee007a, f18f854), pi piece 2
   (d3aeed6) and #29 A (017e3c4).
   The time line reaches this live Claude Code session (V66). Not yet seen: the line in a pi session, at the
   architect's next start.
0a. The uv plan (notes/PLAN-UV-SUPPORT.md, 1419fc6): NOT READY (V37, 93b5829). The case is the
   reviewer's #19 A; the plan goes against #20 A and #21 A and is to be written again on them. Its rewrite is read
   here once.
1. pi piece 2's idle-limit step is read at the architect's first start after a means run (V51). #68, #70 and #74
   landed as 8c009b0 (V64); NOTE 1 is open in its As built. Landed and matched (the log has each): V70-V118,
   through #170 (a647ac5) and the own pin move to cb2ab28 (122789f, V118).
   #199, Girsa's idle-exit rule: VERIFIED (V119), landed 167da29 and matched (V120). The own pin move to it:
   landed 27d4eaf and matched (V121-V122). REFERENCE's pi paragraph: landed 8b9e62c and
   matched (V123-V124). The guard keys' plan: READY TO BUILD at 46bf1a3 (V127,
   V129). The A12 plan: READY TO BUILD at f3c5d43 (V125-V130), built after the guard keys (#44 A).
   The own ref hook: landed 4b76ab9, installed and matched (V131-V132). The guard keys: NOT YET at 7cae678 (V134);
   its code round at c376083 (build 1078612) VERIFIED with findings (V135, notes/reviews/guard-keys-2026-12-12.md:
   LOW 1, NOTE 1, the builder's; the round has come back once); landed as 03df5cf with a fix of both. The own pin
   move to 03df5cf with the two paths listed (6f1f06e): READY TO LAND (V136, R50 run); match its landing when the
   operator reports it (patch-id, the server restarted after it). Then A12's build. V131 LOW 1's code half (the hook's missing-shim sentence) is the builder's,
   no turn set.
2. The no-tmux piece (notes/PLAN-NO-TMUX.md): plan READY ONCE REVISED at `builder-no-tmux` 2aa21b8 (V14,
   notes/reviews/no-tmux-2026-12-02.md), the builder's revision c7d756d notes only, not re-checked. The reviewer did
   not approve the plan at 62d8d6d (Board #6: refine first). At 3b522c3 the builder has answered the reviewer's
   questions, and has not yet revised the proposal (step 1 gains a window of all roles) or asked the route again.
   **Waiting on the reviewer:** the route, once asked again; it blocks step 1's build. A revised plan that changes
   step 1 is read again here before its build.
3. A held note (V11) is checked when the builder answers it or a piece touches it.

Done and on main (the log has each): V02-V13; V17-V23 (the tab icon's address is done only when the reviewer's tab
shows Girsa's icon, not this role's to run); V25-V29 (pins 9e28def and 93798aa, the review skill). Landed, each checked: the
check wrapper (V31-V35, 0478db2), one live reader (V36-V38, 20c487c), Board #25's sentence (V41, a9f50b3), pi
piece 1 (V40-V43, 9fe9ef9).

## Scratch

- The session begun 2026-12-12 (V134): its scratchpad holds the guard keys' check - archive copies c1, c2, c4,
  old, pnew, pv1, sv1; the clone cl; the probe project pp/ (a scratch HOME with dummy files, probe.py, cases*.json);
  today's extracts ri/; rule 45's r45/ and cfg/; count.py, rows.py, the mutation outputs; mcphome/ (the `claude mcp`
  measure). The round's (V135): archive copies r2, r2m, r2p, r45b/old and new; the clone cl2; extracts ri2/;
  r45b.sh, b2r.py, xargs_count.py, suite2.sh, mut2/, mutpi2/. The pin move's (V136): pin20/ (a scratch clone with
  pins and a worktree, setup.sh, land.sh, hooks.py, other.py, server.py, r45.sh). Deleted at this session's finish,
  a path a command.

## How to resume

- The start reads, then the inbox. Since the own pin is at bbb99fa (f1d863e), every message goes on the Board alone
  and the watch rings it; SendMessage carries only "URGENT: message #N" after a Board text beginning "URGENT:".
- The watch starts this role while mishmeret-builder runs, and finishes it once the builder is down.
- First: the inbox. Then a plan, a build or a round when one comes (Next 0a, 1, 2): the own pin move's landing
  report or A12's build is likely next.
- The session begun 2026-12-12 is open; the own pin move is checked (V136).
