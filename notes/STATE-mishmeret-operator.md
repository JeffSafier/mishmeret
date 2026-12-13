# mishmeret-operator - current state

Rewritten in place when it changes and at the end of a session; the log is `notes/LOG-mishmeret-operator.md`, by item.

## Now (2026-12-13, O13)

- MISHMERET'S OWN PIN is 03df5cf, the guard keys, with guard.sensitive_paths listing Girsa's two secret files
  (Board #46 A; LANDED cdb6b51, V136 READY TO LAND #298, the verifier to match it, #299). The Board's server runs it
  (pid 27801, restarted after the landing). Every session's hooks read the main clone's config, so the guard binds
  all roles at once (V136 NOTE 2); a worktree's config governs its land.py alone. Roles told #299-#301.
- AFTER THE LISTING: a command whose text names either file is refused, mine too - text goes through files (Write,
  then -F / --text-file). V136's rule 45: 38 of our 15,570 commands newly refused (builder 26, verifier 10).
- THE REF HOOK runs in this repository (Board #42 A; LANDED 4b76ab9, V131, matched V132; installed 12-11 16:21).
  Its risks and the recovery line are in the brief (THE REF HOOK). guard.main is "main".
- Pins are named by the full sha (the shim's lookup). 190 in .pins; every code landing pinned (newest 4e7f251, the
  session faults; Girsa told, its #6164); notes-only heads are not.
- THE TMUX SERVER is shared with Girsa and was started by Girsa's agents.sh: its global environment holds Girsa's
  MISHMERET_CONFIG, _BY_SHIM and MISHMERET_AS. Removed for the mishmeret session's new panes (`tmux set-environment
  -t mishmeret -r`, the reviewer's yes 12-13 18:22); panes started before keep them. The note to girsa-operator went
  to the reviewer's clipboard.
- origin main 37c6d05 (Board #49 A, 12-13; 20 commits, scan PASS, 22 paths; each roster name word alone 0 hits, by
  hand for #291's gap; read back after a fetch). A push is by the scanned sha (the brief's THE PUSH), on the
  reviewer's word. Before writing that a push makes something public, grep origin for it (#48's false line, O13).
- Messages go by `board.py send` alone; SendMessage only for an URGENT: pointer, or to another project's role (a
  send there says to copy it to the session; Girsa's pin does not ring ours).
- Girsa pins 93798aa (all seven trees); its move waits for its rc22 cut (Girsa #378). Told: the idle-exit rule's
  pin notice (#6094: 167da29 or later, and the three items its pin commit must carry); the guard keys' pin notice
  (#6101: 03df5cf or later, the two files and the script to list in the pin-move commit, the costs). Girsa's own Board command is `.mishmeret/board.py`.
- The citation normalizer (~/work/sefaria-citation-normalizer) pins eafb678; its Board (~/work/norm-board, 8452)
  is board.py only.
- MISHMERET-ARCHITECT RUNS UNDER PI, on call: Board messages only.
- The state and the log change through the Edit tool alone (the guard refuses sed -i on them).

## The builder's queue (the reviewer's turns)

1. LANDED: the guard keys, 03df5cf (Board #45 A let the builder commit guard-measure's rules.py); the own pin on it.
2. NEXT: the A12 guard gaps (builder-a12-gaps): plan f3c5d43 READY TO BUILD after the guard keys (V130). Board #43 (the
   in-place rule refuses ~5,000-8,000 of Girsa's commands): answered A, build as planned. Girsa's
   notice names that count and its pins in our .pins (V125).
3. The timeout manager (notes/design/timeout-manager-2026-12-07.md); with it the watch's tmux calls' missing time
   limit (#251: one send-keys hung 16 h 26 min, 12-10 21:14 to 12-11 13:40) and a cut-off start read as done (#250).
4. UV after pi; the push rules (#31); the #item-N links (#14); #10 open -t; the dangerous-open rule. no-tmux: HELD.
- The normalizer's guard keys notice went to the reviewer's clipboard (12-12): the guard refuses a SendMessage to
  norm-operator ([urgent-only]) and the normalizer is not in our projects. Not confirmed relayed.
- SECRETS (the reviewer, 12-13 22:16): a project's secrets are listed in its own repo; a note names a secret by its
  folder, never its file name. Girsa asked to guard ~/.config/girsa/ whole (reviewer's clipboard); #329 to the
  architect: Girsa's entry out of our config, a machine-local list every guard reads.
- #291 ("go 291", 12-13): the lane check's surname rule LANDED 72ce0ec (V139, V140), pinned; nothing for a
  pinning project (no shipped file). Board #51 B: the ( ... ) / $( ... ) guard gap, the pi start line cut at 1,024
  bytes (MAX_CANON) and term.sh's tmux environment go into the A12 plan - sent to the builder, #308.
- THE ARCHITECT'S PI runs on its cut start line until it is started again (4e7f251's agents.sh types it whole).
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
2. THE REVIEWER'S WORD 12-12 21:30 ("don't send messages that will start the roles") is lifted: "budget reset no
   restrict" in this pane, 12-13 17:35. Messages that start roles go as usual.
3. PUSH HELD: "push main" (12-13 22:12); 5703c0d scanned PASS (33 commits, 30 paths), not pushed - da8120f names a
   file in Girsa's config folder no origin file names; held until Girsa guards the folder (the reviewer's "yes").
   WAITING ON THE REVIEWER: Girsa's word on the folder; whether the normalizer's notice was relayed.
4. At each landing: the new head's pin at once; girsa-operator told what it brings.

The session is ready to clear and exit.
