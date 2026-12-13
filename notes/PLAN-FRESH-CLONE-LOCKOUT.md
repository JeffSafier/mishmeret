# Plan: a fresh clone outside ~/work/mishmeret is locked out, reads included

Its turn, the reviewer's (2026-12-12, the builder's pane): BEFORE the A12 guard gaps; "go" (2026-12-13).
mishmeret-architect's answer to Q1-Q4 (#307; notes/design/fresh-clone-lockout-2026-12-13.md, conditions 1-11) is built
in below. Condition 10, the departure from the reviewer's report: the reviewer's Board #52, "A - Build as planned"
(2026-12-13, no note) - sessions with no role stay guarded, no repair, and the builder commits `.claude/mishmeret_shim.py`
(the operator's lane), carried as `--because`. mishmeret-verifier's V142 (#310; notes/reviews/fresh-clone-lockout-2026-12-13.md):
READY ONCE REVISED - LOW 1, NOTE 1, NOTE 2 revised in below.

## The case

TWO OCCURRENCES ON THE RECORD, both sessions started with no role (condition 1):
- THE CLOUD (the reviewer's report, 2026-12-12): a fresh clone in a container (`/home/user/mishmeret`, HOME `/root`).
  Every tool call - Read, Bash, ToolSearch, WebFetch - was refused before the guard ran: "Mishmeret's pinned commit
  5586679... has no worktree at /root/work/mishmeret/.pins/5586679...: in your own terminal, run ...". The clone's
  commit is 8250901, origin's main from 2026-12-09 19:42 to 2026-12-10 17:59 (the architect, origin's reflog); its
  shim and hook launcher are main's today (`git diff --stat 8250901 cdb6b51` on both: empty).
- AN OUTSIDE USER (2026-12-08, relayed by the reviewer to mishmeret-operator): a Windows clone, a pin made by hand
  once, so its `.pins/` switched visitor mode off; a pull named a new pin and every call was refused. The fix sent was
  to clone again. It recurs with each pin move on origin: 21 of 56 pushes since 2026-11-12 moved it.
- No role session on this Mac has met a missing pin: the transcripts' real "has no worktree at" refusals are probes
  alone (the architect's search, 56 Claude Code files and 4 pi files).

WHAT THE CODE DOES (`.claude/mishmeret_shim.py`): tree() looks for the checkout at MISHMERET_DIR, else
`~/work/mishmeret` (line 38; written again in _visitor(), line 90) - never at the clone the hook is in. Visitor mode
steps aside only when that checkout has no `.pins/` AND there is no role signal. A missing pin otherwise exits 2 for
every tool, and the message assumes a terminal on that machine.

REPRODUCED (2026-12-13; a clone at e10fdad in a scratch folder, HOME a scratch folder, the role variables unset, the
PreToolUse hook on a placeholder Read): no folder at `$HOME/work/mishmeret` rc 0; an empty folder there rc 0; the clone
itself there, no `.pins/`, rc 0. An empty `.pins/` there, in a folder or in the clone: rc 2, the cloud's message. An
input with `agent_type` and no `agent_id`: rc 2. The architect's run adds: a `.pins/` in the clone alone, none at
`~/work/mishmeret`, rc 0 - the shim never looks in the clone. So the cloud's message needs a `.pins/` at
`/root/work/mishmeret`, or a role signal with a folder there; which one is not known.

THE CLASS: a session with no role, on a clone where a `.pins/` exists at the checkout the shim reads (its own, or one
at `~/work/mishmeret` belonging to another clone), is refused every call, reads included.

What stays: the guard runs from a pinned commit, never the working tree; "pin missing" never by itself means "allow";
a session with no role on a set-up machine stays guarded (Q1: the reviewer's NO_ROLE rule of 2026-10-04; on the record,
mishmeret-operator's session a21aa0a3, continued without `--agent`, had a push refused as a session with no role).

## What changes

1. THE CHECKOUT FROM THE CLONE (condition 3), Mishmeret's own shim alone. One function, `checkout()`, called by
   tree() and _visitor(): MISHMERET_DIR if set; else the main clone of the shim's own ROOT, by config.main_clone's
   command (`git -C <ROOT> rev-parse --path-format=absolute --git-common-dir`, its parent), never the session's cwd;
   git failing or absent, ROOT itself (a zip download is a visitor). Visitor mode's test is unchanged: no `.pins/` at
   that checkout, no role signal (condition 2). The cloud clone is then a visitor whatever lies at
   `/root/work/mishmeret`. project_shim.py keeps MISHMERET_DIR or `~/work/mishmeret`: a pinning project's pins live in
   the Mishmeret checkout. Measured cost: about 4 ms a call (the architect: ten `rev-parse` runs, 0.036 s).
2. ONE RULE FOR A MISSING PIN, for every session that is not a visitor - a role, no role, a subagent (condition 4); the
   guard's hook alone (`.claude/hooks/role_guard.py`). It passes, by name, Read, Grep, Glob and ToolSearch, and
   refuses every other tool (condition 5: a pass list fails closed, a tool added later included). The ref hook still
   refuses; the other hooks exit as today.
3. THE SECRETS RULE (condition 6): Read, Grep and Glob pass only when the target lies inside this clone's own tree
   (real path, case-folded; Glob's joined pattern normalized, a `..` escaping refused) AND no `guard.sensitive_paths`
   entry lies inside the tree - if one does, nothing passes, as today. Read also compares the file's st_dev and
   st_ino with each listed file's (a hard link inside the clone to a secret outside). Not a copy of the guard's check:
   a narrower rule, held to it ONE WAY by a test (below). THE BASE (V142 LOW 1): a relative path is read against the
   event's `cwd`, an absent Grep or Glob path as "." there, as sensitive_tool_refusal's `at` does (role_guard.py:1669);
   an event with no `cwd` and a relative path is refused. The event is read from stdin ONCE (V142 NOTE 1): stand_in
   reads it and hands it to _visitor() and the missing-pin rule alike.
4. THE MESSAGE (condition 8): why the guard was kept - the `.pins/` folder at its path, or the role signal by name and
   value (MISHMERET_ROLE, CLAUDE_CODE_AGENT, or `agent_type` with no `agent_id`); what is missing; that reads inside
   this clone still pass; the two commands with this checkout's paths; who makes the pin - the config's operator, or
   on a machine with none, a terminal on that machine. It never says to remove `.pins/`.
5. NO REPAIR from any hook (Q4, condition 9): the pin is its checkout's operator's (A12's conditions 10-11); in a
   pinning project the checkout is foreign; two parallel hooks would race one `worktree add`.
6. project_shim.py: no step-aside (condition 2). Whether it takes items 2-4 is this plan's open choice: the builder's
   recommendation is NOT in this piece - no pinning project's lockout is on the record, and setup_project.py never
   replaces a shim, so it would reach only projects set up after it (condition 7). Named, not built.

## Costs named (condition 11)

- With item 1, a session with no role in a second clone of Mishmeret on a set-up machine steps aside (beside A12's
  Q1, `claude -p` outside the project's trees).
- In the degraded state a role cannot send on the Board; its refusal shows in its own pane, and no refusal row is
  written (the Board's code is in the pin). No read reaches outside the clone.
- A Grep that follows a link inside the clone to a folder outside it is not read (the guard's `_holds` reads none).
- A Grep of a folder inside the clone holding a hard link to a listed file passes: the inode check is Read's alone, and
  the guard's `_holds` compares paths, so the guard passes it too (V142 NOTE 2(b)). Named, not built.
- A ROLE session, or a shimmed command (land.py, board.py), in a second clone or a `git clone` copy of Mishmeret finds
  no pin unless MISHMERET_DIR names the set-up checkout (V142 NOTE 2(a)); once on the record, a probe that set
  MISHMERET_DIR itself. Said in REFERENCE.md too.

## Not in this piece

- Running the guard from the working tree: never. A step-aside or the missing-pin rule in project_shim.py (item 6).
- The cloud's own cause (a `.pins/` or a role signal at `/root/work/mishmeret`): the new message says which next time.
- Whether Claude Code 2.1.346 still sets CLAUDE_CODE_AGENT in a hook's environment (the architect's note): measured
  once at the build's live check.

## Measure

- tests/test_visitor.py, as the cloud ran (condition 3): a real git clone, MISHMERET_DIR unset, HOME a scratch folder.
  A `.pins/` at `<HOME>/work/mishmeret` with the clone elsewhere: a visitor, rc 0. A `.pins/` in the clone's own main
  clone, the pin missing: guarded - a Read inside the clone passes, an Edit and a Bash call refused with the message.
  `checkout()` held to config.main_clone on a main clone, a worktree and a folder with no git.
- test_visitor.py:67-70 changes: a session with no role on a set-up machine, its pin missing, now has its Read pass
  (the second occurrence) and its Edit and Bash refused. test_visitor.py:59-66 changes too (V142 LOW 1): a role
  signal's Read, its pin missing, given the clone as `cwd` - a Read inside the clone seen to pass, one outside it
  refused, and a relative path with no `cwd` refused.
- The suite run in the worktree and on a `git clone` copy (V142 NOTE 2(a)).
- THE ONE-WAY TEST (condition 6): a table - the listed file by its path, by `~`, through a link inside the clone,
  case-changed, by a hard link; Grep on a folder holding it; Glob naming it and a `..` pattern; a target outside the
  clone - each through role_guard.sensitive_tool_refusal (its `listed`) and the shim's rule: wherever the guard
  refuses, the shim refuses; and the shim passes a plain file inside the clone.
- Each new rule shown red with it taken out (notes/fresh-clone/mutations.json). A live check: a scratch clone opened
  with `claude`, the message and the role signal read once.

## Files

- `.claude/mishmeret_shim.py` (the operator's lane: the reviewer's words asked on the Board), tests/test_visitor.py
- TUTORIAL.md, docs/REFERENCE.md (the shim and visitor mode), README.md (Getting started, if it names the lockout)
- notes/fresh-clone/mutations.json, notes/PLAN-FRESH-CLONE-LOCKOUT.md, notes/LOG.md, notes/STATE-mishmeret-builder.md
