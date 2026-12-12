# mishmeret-operator - current state

Rewritten in place when it changes and at the end of a session; the log is `notes/LOG-mishmeret-operator.md`, by item.

## Now (2026-12-12, O12)

- MISHMERET'S OWN PIN is 167da29, past #199 (LANDED 27d4eaf, V121, with the architect's "percentile": 95; Board
  #41 A). The Board's server runs it (pid 47397, started after the move; nothing it loads changed since). Each
  role's worktree runs its own pin until rebased past a landing (V66).
- THE REF HOOK runs in this repository (Board #42 A; LANDED 4b76ab9, V131, matched V132; installed 12-11 16:21).
  Its risks and the recovery line are in the brief (THE REF HOOK). guard.main is "main".
- Pins are named by the full sha (the shim's lookup). 184 in .pins; every head of main pinned through f170766.
- origin main a5059ea (the reviewer's "push" in this pane, 12-12 20:37; 46 commits, scan PASS, 19 paths; no
  surname or first name in the added lines or messages, grepped by hand for #291's gap; read back after a fetch). A
  push is by the scanned sha (the brief's THE PUSH), on the reviewer's word.
- Messages go by `board.py send` alone; SendMessage only for an URGENT: pointer, or to another project's role (a
  send there says to copy it to the session; Girsa's pin does not ring ours).
- Girsa pins 93798aa (all seven trees); its move waits for its rc22 cut (Girsa #378). Told: the idle-exit rule's
  pin notice (#6094: 167da29 or later, and the three items its pin commit must carry); the guard keys are coming
  (#6095); M4's answer (#6060). Girsa's own Board command is `.mishmeret/board.py`.
- The citation normalizer (~/work/sefaria-citation-normalizer) pins eafb678; its Board (~/work/norm-board, 8452)
  is board.py only.
- MISHMERET-ARCHITECT RUNS UNDER PI, on call: Board messages only.
- The state and the log change through the Edit tool alone (the guard refuses sed -i on them).

## The builder's queue (the reviewer's turns)

1. LANDED: the guard keys, 03df5cf (Board #45 A let the builder commit guard-measure's rules.py). Its own-pin
   question is Board #46.
2. NEXT: the A12 guard gaps (builder-a12-gaps): plan f3c5d43 READY TO BUILD after the guard keys (V130). Board #43 (the
   builder's: the in-place rule refuses ~5,000-8,000 of Girsa's commands - build it?) is the reviewer's. Girsa's
   notice names that count and its pins in our .pins (V125).
3. The timeout manager (notes/design/timeout-manager-2026-12-07.md); with it the watch's tmux calls' missing time
   limit (#251: one send-keys hung 16 h 26 min, 12-10 21:14 to 12-11 13:40) and a cut-off start read as done (#250).
4. UV after pi; the push rules (#31); the #item-N links (#14); #10 open -t; the dangerous-open rule. no-tmux: HELD.
- 12-12: THE GUARD KEYS LANDED 03df5cf (VERIFIED with findings; the round's LOW 1 and NOTE 1 fixed in it), pinned
  at once, not pushed. Girsa's pin notice #6101 on Girsa's Board (girsa-operator not running; read at its start).
  The normalizer's notice is on the reviewer's clipboard: the guard refuses a SendMessage to norm-operator
  ([urgent-only]) and it is not in our projects. Board #46 answered A (the builder's #47, the same, withdrawn):
  THE OWN PIN MOVE 6f1f06e in ~/work/mishmeret-ownpin-03df5cf (branch operator-ownpin-03df5cf, from ecf5df0):
  mishmeret_commit -> 03df5cf, guard.sensitive_paths the two files. load at 03df5cf rc 0, at 167da29 rc 1; --tools
  rc 0; test_config 49 passed. AT THE VERIFIER (#297, R50). On VERIFIED: `land.py land mishmeret-operator code`
  from that worktree, pin the head, restart the Board's server, tell the roles, remove worktree and branch. After
  it, a mention of either path in a command's text is refused: text through files. At its
  landing the pin notice adds: Claude Code 2.1.346 prints `claude mcp get`'s header as [REDACTED]; mentions of the
  listed paths in commit and Board texts are refused (21 of ours since 12-09).
- Mine to weigh (#291), each its own piece, not yet put to the reviewer: the lane check (.claude/lane_check.py
  forbidden()) matches the display name joined, not a surname alone - one passed at the builder's commit; and main's
  handover and in-place rules let a write inside ( ... ) or $( ... ) through (the builder's code).
- Turn not set: #107 with #111 and #123 (setup_project.py); the verifier's NOTE 1 on #68; pi session files' cleanup;
  V131 LOW 1's code half (the ref hook's refusal naming the restore line). CLOSED: #152, #170 (the REFERENCE
  paragraph landed 8b9e62c).
- Branches merged, not deleted (the builder's): builder-downloads, -gate-python, -idle-limit, -pi-posttool,
  -pi-reference, -urgent-text, -watch-faults. Not merged: builder-guard-keys, builder-a12-gaps, builder-no-tmux (HELD).
- Pins: a new head pinned at once; a prune keeps every pin a config names - each project's main clone AND each
  worktree's (#282) - the heads past origin, those in notices.

## Done this session (O11, 2026-12-10 17:50 to 2026-12-11 18:24)

- Girsa's #226 routed and answered (#227, #229, #6055, #6060). Three pushes: 61a90fe, 2b1c430 (#41 A), a782121.
- #199 landed; Girsa's pin notice (#6094); the own pin moved to 167da29 (27d4eaf); the server restarted.
- The status report (Board Q&A #4). Four short-named pins renamed to the full sha; the brief says so.
- The watch freed on the reviewer's "yes" (pid 47796, a hung tmux send-keys); its faults to the builder (#251).
- The guard keys and #152/#170 explained; the builder's turns sent (#245, #253); Girsa told (#6095).
- The ref hook installed here (#262, Board #42 A, 4b76ab9).
- Disposable: this session's scratchpad (every draft is on the Board or in a commit). Nothing of an earlier day.

## Next

1. First: the start reads; `git rev-list --count origin/main..main` (37 at the finish, fetched); the inbox (0 open).
2. Board #43 and #45 wait on the reviewer (the builder's items); nothing of this role's is open on the Board.
3. At each landing: the new head's pin at once; girsa-operator told what it brings.

The session is ready to clear and exit.
