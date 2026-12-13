# Plan: a fresh clone outside ~/work/mishmeret is locked out, reads included

Its turn, the reviewer's (2026-12-12, the builder's pane): BEFORE the A12 guard gaps; "go" (2026-12-13). The case
reproduced on a scratch clone; Q1-Q4 to mishmeret-architect, then the plan to mishmeret-verifier.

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
  no role signal. The config the cloud clone ran names 5586679: main between e10fdad and 122789f (2026-12-09), whose
  shim and hook launcher are main's today line for line (`git diff e10fdad cdb6b51` on both: empty). GitHub's main
  is a5059ea (pin 167da29), so the clone was of an older commit or another ref - not traced.
- REPRODUCED (2026-12-13; a clone at e10fdad in a scratch folder, HOME a scratch folder, the role variables unset,
  the PreToolUse hook run on a placeholder Read): no folder at `$HOME/work/mishmeret` rc 0; an empty folder there
  rc 0; the clone itself there with no `.pins/` rc 0 - visitor mode steps aside in each. An empty `.pins/` there, in
  a folder or in the clone itself: rc 2, the cloud's message word for word but the paths. An input with `agent_type`
  and no `agent_id`: rc 2. The guard refuses a command that sets a role variable, so that case was not run; the
  code reads it (the shim's line 92: any role variable keeps the guard). So the cloud's pin message needs SOMETHING
  AT `/root/work/mishmeret`: a `.pins/` folder there, or a role signal with any folder there. Which one is not known:
  the container's `ls -la /root/work/mishmeret` and its role variables were not recorded. Items 2-3 cover both.
- The message's "in your own terminal" assumes a person at a shell on that machine; a cloud session has none.
- `mishmeret/project_shim.py`, the shim setup_project.py writes into a project that pins Mishmeret, has no visitor
  mode at all: a pinning project opened somewhere new is locked out the same way.

What stays (the report's own): the guard runs from a pinned commit, never the working tree (a builder could weaken
its own guard); a role session with its pin missing fails closed for writes. "Pin missing" never by itself means
"allow".

## What changes (proposed; each open to the architect's answer)

1. REPRODUCED (the case above). The cloud's own cause stays unknown until the container's state is read; the build's
   tests hold each candidate as a case.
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
