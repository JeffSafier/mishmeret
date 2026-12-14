# mishmeret-operator - current state

Rewritten in place when it changes and at the end of a session; the log is `notes/LOG-mishmeret-operator.md`, by item.

## Now (2026-12-14, O14)

- MISHMERET'S OWN PIN is c952da3, the test audit's B and C (b9dcf53, V182-V183); the Board's server runs it (pid 21466,
  12-14 19:30:05). The main clone's config binds every role's guard at once; a worktree's config governs its land.py
  (and its shim's board.py) - a pin move's own landing already runs the new land.py. Keep .pins/b330abc while a
  branch or server names it.
- THE REF HOOK runs in this repository (Board #42 A; LANDED 4b76ab9, V131; installed 12-11 16:21). Its risks and the
  recovery line are in the brief (THE REF HOOK). guard.main is "main".
- Pins by the full sha (the shim's lookup); every code landing pinned (newest c952da3 B+C, b8879f8, 0e5047e
  the audit's A, 00c958e, 5580303, 6d67023, b330abc A12); notes-only heads are not. Girsa told of each (#6420 A,
  #6642 b8879f8: only our own lane check, #6649 c952da3).
- origin main 3ba5945 (pushed on the reviewer's "push" in my pane, 12-14 23:58; 20 commits, notes and README; scan PASS 11
  paths; read back). Every pin up to 9d35233 is pushed. Before writing that a push makes something public, grep origin for it.
- THE TMUX SERVER, new since #62 A (16:07; Girsa's start first), holds Girsa's MISHMERET_CONFIG, _BY_SHIM, _AS
  globally; session mishmeret removes them (4e7f251). --resume skips on-call roles (#424).
- Girsa pins 00c958e (landed 02d539ce8, #512; it has 4e7f251). For its next move: #6649, #6655 (land.verdict false
  in that bump; the ref hook only after its land.py passes the token). Earlier notices #6094, #6101, #6164, #6291.
- The citation normalizer (~/work/sefaria-citation-normalizer) pins eafb678 (LACKS 4e7f251); its Board
  (~/work/norm-board, 8452). Asked (via the reviewer, 21:17): one tmux session "norm" with the watch, pin to c952da3.
- MISHMERET-ARCHITECT RUNS UNDER PI, on call, Board messages only; since the reviewer's /quit (#57) the watch
  starts it in %13 itself (next.log 12-14 10:24:18, message #381; pi the pane shell's child).

## The builder's queue (the reviewer's turns)

1. LANDED: the guard keys 03df5cf; A12 b330abc (V154), pinned, Girsa told.
2. THE TEST AUDIT's code fixes (#348; notes/design/test-audit-code-2026-12-14.md): A LANDED 0e5047e, B and C
   LANDED c952da3. Mine: condition 14 LANDED 6d67023; condition 5, the verdict words, at the verifier (34a51ec);
   condition 3, the ref hook reinstalled at our own pin move past c952da3 (Girsa told of tools/land.py, #6649).
   Next in the builder's queue: #64's wrapper hole (A), then #66's answer, the tmux servers.
3. The timeout manager (notes/design/timeout-manager-2026-12-07.md); with it the watch's tmux calls' missing time
   limit (#251) and a cut-off start read as done (#250).
4. UV after pi; the push rules (#31); the #item-N links (#14); #10 open -t; the dangerous-open rule. no-tmux: HELD.
- SECRETS (the reviewer, 12-13): a project's secrets in its own repo; a note names a secret by its folder (LESSONS.md,
  A SECRET IS NAMED BY ITS FOLDER). Ours: the folder's two globs, LANDED 22d16d5 (V151; NOTE 1: a subfolder's file
  not covered). Girsa lists them with its pin move past 51bd82b. ANSWERED #357, notes/design/secrets-homes-2026-12-14.md
  (e736403): a folder entry; each guard adds the lists of its `projects`; condition 7, the runners' login files
  in the pinned code: the reviewer's A (#56, 12-14), to the architect #382 and the builder #383; turn not set. Its FOUND file names: mine removed (O14), the builder's #359, the verifier's #358.
- Turn not set: guard-measure's mutate.py copies no .claude/ (the builder's #312, #318; my lane); #107 with #111 and
  #123 (setup_project.py); the verifier's NOTE 1 on #68; pi session files' cleanup; V131 LOW 1's code half.
- Branches: not merged builder-audit-fixes (in flight), builder-no-tmux (HELD); the builder's merged ones not
  deleted (theirs). Mine: operator-verdict-words (held); THE SUITE's LANDED b8879f8, removed.
- The normalizer not yet told R7's default would start notes/reviews/ there (V160 NOTE 2).
- A prune keeps every pin a config names (each clone's and worktree's, #282).

## Next

1. First: the start reads; `git rev-list --count origin/main..main`; the inbox.
2. OWN PIN ON c952da3 (#67 A; landed b9dcf53, pinned; hook v2 reinstalled; server pid 21466; roles #491-#493,
   Girsa #6655). Code landings need the verifier's TYPED READY TO LAND; a tree on an older pin cannot type one.
   The verdict words LANDED 9d35233 (pinned). A pane answer: withdraw its Board item at once (#67's slip).
   Before each main-tree commit: board.held() - wait while another role holds (#479).
3. TODO (#62): a tmux server per project, the builder's plan (#421; with #424, #426 the watch's bare session);
   turn not set. The push-and-pin skill's retired values: the builder's, #432.
   TODO (the reviewer, 12-14 20:49): an ARCHIVED MESSAGES VIEW on the page - done messages, now only in
   board.jsonl (the page drops a message at done). The builder's build, girsa-ui-steward's look; turn not set.
   THE BOARD'S RECORD in a private repository: ~/work/mishmeret-board (git, no remote), committed hourly by
   launchd com.mishmeret.board-record (commit_record.py; errors to commit_record.log). Girsa's done (#519); Norm via clipboard.
4. At each landing: the new head's pin at once; girsa-operator told what it brings. AT THE REVIEWER: #71 (showcase
   vs Girsa's second sessions, #70 A next), #72 (stand-in claude), #73 (the wrapper hole's third HIGH; held).
5. THE CPU (the reviewer, #431): I check CPU idle (top's 2nd sample), not the load average (it read 14 at 52% idle);
   idle < 15% twice a minute apart = LOW RESOURCE MODE to the roles and girsa-operator; off at > 30%. OFF since
   20:38 (#508, #509, #6673; on 20:30-20:38; flips not sent to the architect). Written in ~/work/CLAUDE.md "Machine load" (#65 A, 16:56).

The session is ready to clear and exit.
