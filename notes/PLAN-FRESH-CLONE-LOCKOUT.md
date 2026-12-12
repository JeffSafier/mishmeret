# Plan: a fresh clone outside ~/work/mishmeret is locked out, reads included

DRAFT, 2026-12-12: the case and the questions only. Its turn, the reviewer's (2026-12-12, the builder's pane): after
the budget resets, BEFORE the A12 guard gaps. The prototype, the counts and the review come then: not yet sent to
mishmeret-architect or mishmeret-verifier.

## The case

The reviewer's report from a cloud session (Claude Code in a container, a fresh clone at `/home/user/mishmeret`,
HOME `/root`, not started as a role). Every tool call - Read, Bash, ToolSearch, WebFetch - was refused before the
guard ran:

    Mishmeret's pinned commit 5586679... has no worktree at /root/work/mishmeret/.pins/5586679...: in your own
    terminal, run ... (.claude/hooks/role_guard.py did not run.)

What the code does (`.claude/mishmeret_shim.py` on main, cdb6b51):
- tree() looks for the checkout at MISHMERET_DIR, else `~/work/mishmeret` (line 38) - never at the clone the session
  is in. A pin missing there raises Missing; the hook exits 2 for every tool.
- Visitor mode (notes/PLAN-VISITOR.md, bdb61b9) steps aside only when the checkout has no `.pins/` folder AND there is
  no role signal. The message names the pin, not a missing checkout: so something stood at `/root/work/mishmeret`, and
  visitor mode did not step aside. WHY IS NOT KNOWN: a `.pins/` folder there, a role variable in the container's
  environment, or stdin. The cloud session's record is not on this machine. Step 1 below finds it.
- The message's "in your own terminal" assumes a person at a shell on that machine; a cloud session has none.
- `mishmeret/project_shim.py`, the shim setup_project.py writes into a project that pins Mishmeret, has no visitor
  mode at all: a pinning project opened somewhere new is locked out the same way.

What stays (the report's own): the guard runs from a pinned commit, never the working tree (a builder could weaken
its own guard); a role session with its pin missing fails closed for writes. "Pin missing" never by itself means
"allow".

## What changes (proposed; each open to the architect's answer)

1. REPRODUCE FIRST: a clone in a scratch folder, HOME a scratch folder, and each candidate cause (a `.pins/` at the
   default checkout, a role variable, a clone at the default place) run through the hook with a placeholder Read.
   The cause found decides how much of 2-5 is needed (ASK WHY BEFORE DESIGNING FOR A GAP).
2. NO MISHMERET SET UP FOR THIS CLONE, NO ROLE: step aside. The test becomes "this clone is not a tree of the
   configured checkout, and the configured checkout holds no pin of it", with no role signal - not "no `.pins/`
   anywhere". In both shims (Mishmeret's own and project_shim.py).
3. A ROLE SESSION, PIN MISSING: read-only tools pass, writes refused. The shim cannot run the pin's guard, so it reads
   `guard.sensitive_paths` from the project's config itself and refuses those (matched by the file, as the guard does).
4. THE CHECKOUT FOUND FROM THE CLONE, for Mishmeret's own repository alone: its main clone by `git rev-parse
   --path-format=absolute --git-common-dir`. A pinning project's pins live in the Mishmeret checkout, not in its own
   clone, so its shim keeps MISHMERET_DIR or `~/work/mishmeret`.
5. THE MESSAGE: what is missing, that reads still work, and the commands with this clone's paths - not "in your own
   terminal".

## Questions for mishmeret-architect

- Q1, a session with no role on a configured machine. The report asks "no role: allow". Today a plain `claude` in
  `~/work/mishmeret` is guarded on purpose: the guard keeps a session with no role from git writes in the main clone
  (refusal()'s NO_ROLE lines). The builder's recommendation: keep it guarded; step aside only where no Mishmeret is
  set up for this clone (item 2).
- Q2, which tools are read-only for item 3. WebFetch sends a URL out; the guard refuses a tool it does not know until
  the project names its owners. Read, Grep, Glob, ToolSearch only?
- Q3, the sensitive-path check in the shim: a second copy of the guard's (THE SECOND COPY OF THE TRUTH). Its smallest
  form, and a test holding the two to the same answers.
- Q4, the report's "repair the pin itself" (`git worktree add --detach .pins/<sha> <sha>` from the hook). The
  builder's recommendation: no - any role's tool call would make a worktree in the operator's checkout, and the A12
  plan makes a pin's making and removal the operator's alone. The message gives the command instead.

## Not in this piece

- Running the guard from the working tree: never.
- A pinning project's own copy of the shim moves only with its operator's pin move (the first project's girsa-operator).

## Files

- `.claude/mishmeret_shim.py` (the operator's lane: the reviewer's words asked on the Board), `mishmeret/project_shim.py`
- tests/test_visitor.py
- TUTORIAL.md, docs/REFERENCE.md, README.md (Getting started)
- notes/PLAN-FRESH-CLONE-LOCKOUT.md, notes/LOG.md, notes/STATE-mishmeret-builder.md
