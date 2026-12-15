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
- origin main e36510a (pushed on the reviewer's "push" in my pane, 12-15 14:44; 28 commits, notes only; scan PASS 11
  paths; read back). Every pin up to 9d35233 is pushed. Before writing that a push makes something public, grep origin for it.
- THE TMUX SERVER is shared; session mishmeret removes Girsa's MISHMERET_* (4e7f251).
- Girsa pins 00c958e (landed 02d539ce8, #512; it has 4e7f251). For its next move: #6649, #6655 (land.verdict false
  in that bump; the ref hook only after its land.py passes the token). Earlier notices #6094, #6101, #6164, #6291.
- Norm (~/work/sefaria-citation-normalizer) pins b330abc; Board 8452. Its agents.sh waits on the builder's --sh fix
  (#77 A); then pin, setup --write, sessions part (own launchd_prefix), tmux true, watch (#625).
- MISHMERET-ARCHITECT RUNS UNDER PI, on call, Board messages only; the watch starts it in %13.

## The builder's queue (the reviewer's turns)

1. LANDED: the guard keys 03df5cf; A12 b330abc (V154), pinned, Girsa told.
2. THE TEST AUDIT's code fixes: LANDED (A 0e5047e, B+C c952da3, verdict words 9d35233).
   ORDER NOW: wrapper hole (#74 A) -> Norm --sh fix + link step (#77 A; mutation re-run as a drill beside its check,
   #576/#587) -> audit 12-15 findings 1, 3, 4 (#592) -> second sessions (#71 A; #567, #590) -> showcase (#72 A) -> hold fix.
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
4. At each landing: the new head's pin at once; girsa-operator told what it brings. AT THE REVIEWER: #81 (who runs
   the monthly drill). MINE AT THE VERIFIER: operator-mutate-shim c6c9d90 (#621), operator-shim-v10 b30393f (#623).
   OWN PYTHON LANDED 8370090 (pinned; #600-#602, Girsa #6896): the config's python is the main clone's .venv
   (3.15.2; pytest 9.2.0, playwright 1.65.2); commits by plain python3 .claude/land.py. Old branches rebase first.
   THE MONTHLY AUDIT (#79 A): a REQUEST to the architect on the 15th; NEXT 2027-01-15.
5. THE CPU (the reviewer, #431): I check CPU idle (top's 2nd sample), not the load average (it read 14 at 52% idle);
   idle < 15% twice a minute apart = LOW RESOURCE MODE to the roles and girsa-operator; off at > 30%. OFF since
   12-15 16:51 (#603, #604, #6907; on 16:13-16:51; not sent to the architect). Written in ~/work/CLAUDE.md "Machine load" (#65 A, 16:56).

The session is ready to clear and exit.
