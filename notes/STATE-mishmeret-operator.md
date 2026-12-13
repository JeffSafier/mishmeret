# mishmeret-operator - current state

Rewritten in place when it changes and at the end of a session; the log is `notes/LOG-mishmeret-operator.md`, by item.

## Now (2026-12-13, O13)

- MISHMERET'S OWN PIN is 03df5cf, the guard keys (Board #46 A; LANDED cdb6b51, V136). The Board's server runs it
  (pid 27801). Every session's hooks read the main clone's config, so the guard binds all roles at once; a
  worktree's config governs its land.py alone. A command whose text names a listed file is refused, mine too.
- THE REF HOOK runs in this repository (Board #42 A; LANDED 4b76ab9, V131, matched V132; installed 12-11 16:21).
  Its risks and the recovery line are in the brief (THE REF HOOK). guard.main is "main".
- Pins are named by the full sha (the shim's lookup). 193 in .pins; every code landing pinned (newest b96e896 and
  22d16d5, mine, nothing shipped: Girsa not told; 4e7f251 told, its #6164); notes-only heads are not.
- THE TMUX SERVER (Girsa's agents.sh started it) holds Girsa's MISHMERET_CONFIG, _BY_SHIM, MISHMERET_AS globally;
  removed for the mishmeret session's new panes (12-13 18:22); older panes keep them.
- origin main b999d13 ("yes push", this pane, 12-13 22:55; 35 commits, scan PASS, 30 paths; read back after a
  fetch). Before writing that a push makes something public, grep origin for it (#48's false line, O13).
- Messages go by `board.py send` alone; SendMessage only for an URGENT: pointer, or to another project's role (a
  send there says to copy it to the session; Girsa's pin does not ring ours).
- Girsa pins 93798aa (all seven trees); its move waits for its rc22 cut (Girsa #378). Told: the idle-exit rule's
  pin notice (#6094: 167da29 or later, and the three items its pin commit must carry); the guard keys' pin notice
  (#6101: 03df5cf or later, the two files and the script to list in the pin-move commit, the costs). Girsa's own Board command is `.mishmeret/board.py`.
- The citation normalizer (~/work/sefaria-citation-normalizer) pins eafb678; its Board (~/work/norm-board, 8452)
  is board.py only.
- MISHMERET-ARCHITECT RUNS UNDER PI, on call: Board messages only; on its cut start line until started again.
- The state and the log change through the Edit tool alone (the guard refuses sed -i on them).

## The builder's queue (the reviewer's turns)

1. LANDED: the guard keys, 03df5cf (Board #45 A let the builder commit guard-measure's rules.py); the own pin on it.
2. NOW: A12 (builder-a12-gaps) built at 898a85a: NOT YET (V150, #334: MEDIUM 1, [pin] lets a name the guard cannot
   read through), one code round. Girsa's notice: the in-place rule's count (#43 A) and its pins in our .pins (V125).
- THE TEST METHODOLOGY AUDIT (the reviewer's ~/Downloads, "validate findings then act on them", 12-14 01:00):
  validated, notes/AUDIT-TEST-METHOD-2026-12-13.md (5280583). Mine LANDED b96e896 (V152; the lane check fails a
  skip, a narrowed collection or fewer tests without --because; the verifier's brief and review skill out of the
  builder's lane); its LOW 1 round bc48820 (operator-suite-low1) at the verifier, #339. Builder told, #340. The
  code findings (the fast-forward bypass, a verdict to land, a gate that counts, --tests, escapes, the method's
  document) to the architect, #333; their turn against A12 asked of the reviewer. Girsa's note: clipboard.
3. The timeout manager (notes/design/timeout-manager-2026-12-07.md); with it the watch's tmux calls' missing time
   limit (#251: one send-keys hung 16 h 26 min, 12-10 21:14 to 12-11 13:40) and a cut-off start read as done (#250).
4. UV after pi; the push rules (#31); the #item-N links (#14); #10 open -t; the dangerous-open rule. no-tmux: HELD.
- The normalizer's guard keys notice went to the reviewer's clipboard (12-12): the guard refuses a SendMessage to
  norm-operator ([urgent-only]) and the normalizer is not in our projects. Not confirmed relayed.
- SECRETS (the reviewer, 12-13 22:16): a project's secrets are listed in its own repo; a note names a secret by its
  folder, never its file name. The guard has no folder entry, only globs. Girsa lists ~/.config/girsa/* and /.*
  with its pin move past 51bd82b (after rc22; tried earlier, refused every session). Ours: the same two globs,
  LANDED 22d16d5 (V151; NOTE 1: a subfolder's file is not covered). #329, #331, #341 to the architect: Girsa's
  entry out of our config, a machine-local list every guard reads, the subfolder.
- #291 ("go 291", 12-13): the lane check's surname rule LANDED 72ce0ec (V139, V140), pinned; nothing for a
  pinning project (no shipped file). Board #51 B: the ( ... ) / $( ... ) guard gap, the pi start line cut at 1,024
  bytes (MAX_CANON) and term.sh's tmux environment go into the A12 plan - sent to the builder, #308.
- Turn not set: guard-measure's mutate.py copies no .claude/, so a mutation of the shim needs a wrapper (the
  builder's #312, #318; my lane); #107 with #111 and #123 (setup_project.py); the verifier's NOTE 1 on #68; pi session files' cleanup;
  V131 LOW 1's code half (the ref hook's refusal naming the restore line). CLOSED: #152, #170 (the REFERENCE
  paragraph landed 8b9e62c).
- Branches merged, not deleted (the builder's): builder-downloads, -gate-python, -idle-limit, -pi-posttool,
  -pi-reference, -urgent-text, -watch-faults. Not merged: builder-guard-keys, builder-a12-gaps, builder-no-tmux (HELD).
- Pins: a new head pinned at once; a prune keeps every pin a config names - each project's main clone AND each
  worktree's (#282) - the heads past origin, those in notices.

## Next

1. First: the start reads; `git rev-list --count origin/main..main`; the inbox (0 open at the O12 finish).
2. Tonight (12-13 22:55): no stop for the budget; at 5-hour exhaustion, wait for 01:00 and go on at full speed.
   WAITING ON THE REVIEWER: whether the normalizer's notice was relayed.
3. At each landing: the new head's pin at once; girsa-operator told what it brings.

The session is ready to clear and exit.
