# mishmeret-operator - current state

Rewritten in place when it changes and at the end of a session; the log is `notes/LOG-mishmeret-operator.md`, by item.

## Now (2026-12-14, O14)

- MISHMERET'S OWN PIN is b330abc, A12 (838c7a5, V156); the Board's server runs it (pid 58474). The main clone's
  config binds every role's guard at once; a worktree's config governs its land.py alone. A command whose text names
  a listed file is refused, mine too. Keep .pins/03df5cf while a branch or server names it (V156 NOTE 2).
- THE REF HOOK runs in this repository (Board #42 A; LANDED 4b76ab9, V131; installed 12-11 16:21). Its risks and the
  recovery line are in the brief (THE REF HOOK). guard.main is "main".
- Pins by the full sha (the shim's lookup); every code landing pinned (newest 0e5047e the audit's A, 00c958e,
  5580303, 6d67023, b330abc A12); notes-only heads are not. Girsa told of each (#6395, #6417; #6420 the audit's A:
  its landings change - main's gate beside the branch's, gate_timeout; not measured on Girsa).
- origin main faadd0d (pushed on the reviewer's #58 A, 12-14 10:21; suite 370 passed, scan PASS; read back). Main
  18 past it then (two code landings, notes), not pushed. Before writing that a push makes something public, grep origin for it.
- THE TMUX SERVER (Girsa's agents.sh started it) holds Girsa's MISHMERET_CONFIG, _BY_SHIM, MISHMERET_AS globally;
  removed for the mishmeret session's new panes (12-13 18:22); older panes keep them.
- Messages go by `board.py send` alone; SendMessage only for an URGENT: pointer, or to another project's role (a send
  there says to copy it to the session).
- Girsa pins 93798aa (all seven trees); its move waits for its rc22 cut. Pin notices on its Board: #6094 (167da29),
  #6101 (03df5cf), #6164 (4e7f251), #6291 (b330abc, A12's in-place cost 5,711); the audit's note #6341.
- The citation normalizer (~/work/sefaria-citation-normalizer) pins eafb678; its Board (~/work/norm-board, 8452).
- MISHMERET-ARCHITECT RUNS UNDER PI, on call, Board messages only; since the reviewer's /quit (#57) the watch
  starts it in %13 itself (next.log 12-14 10:24:18, message #381; pi the pane shell's child).

## The builder's queue (the reviewer's turns)

1. LANDED: the guard keys 03df5cf; A12 b330abc (V154), pinned, Girsa told.
2. NOW: THE TEST METHODOLOGY AUDIT's code fixes ("audit code fixes now", 12-14 03:01; #348). Validated:
   notes/AUDIT-TEST-METHOD-2026-12-13.md. Mine LANDED b96e896, 2a82c88 (the lane check's THE SUITE; the verifier's
   brief and review skill out of the builder's lane). The builder's plan drafted on builder-audit-fixes (803bf56),
   Q1-Q5 to the architect (#350) with my #333: ANSWERED #355, notes/design/test-audit-code-2026-12-14.md (99812b1),
   conditions 1-16; the builder's plan READY TO BUILD (V164, 98cca77), A first. Mine: condition 14 LANDED 6d67023;
   condition 5's verdict words in the verifier's brief and skill after the builder's board.py;
   condition 3, reinstall the ref hook at the own pin move bringing the token, and tell girsa-operator of its
   tools/land.py.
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
  deleted (theirs). Mine: none (R33 LANDED 00c958e, its worktree removed).
- FLAKE: test_board.py's corner Start test (Playwright goto 30 s) red once under load in a frozen gate; to the
  builder #379. The normalizer not yet told R7's default would start notes/reviews/ there (V160 NOTE 2).
- Pins: a new head pinned at once; a prune keeps every pin a config names - each project's main clone AND each
  worktree's (#282) - the heads past origin, those in notices.

## Next

1. First: the start reads; `git rev-list --count origin/main..main`; the inbox.
2. HELD, UNCOMMITTED: the verdict words in the verifier's brief and R54 (~/work/mishmeret-op-verdict, branch
   operator-verdict-words); test_shipped_skills refuses `--verdict`/`--head` until B's board.py (dd635b6) lands.
   On B's landing: rebase, run tests/test_shipped_skills.py, commit code, to the verifier (#402). B was NOT YET
   at 7e79be6 (#405/#406). V NOTE 1: `land.verdict` in a config breaks every older pin's config.py (ConfigError);
   it goes only into the pin bump's own commit that brings B, or later, here and in Girsa's config.
3. #62 A done 16:07-16:11 (Girsa started first; the server's global env holds Girsa's config, session mishmeret
   removes it). The Board server restarted after it (pid 8650). --resume skips on-call roles: finding #424 to the
   builder; the watch started it 16:13, the verifier 16:14. TODO (#62): a tmux server per project, the builder's plan (#421, with
   #426: the watch's bare session); turn not set.
4. At each landing: the new head's pin at once; girsa-operator told what it brings.

The session is ready to clear and exit.
