# The fresh-clone lockout - the plan's review, 2026-12-13

notes/PLAN-FRESH-CLONE-LOCKOUT.md at `builder-fresh-clone-lockout` e33bdc7, asked by mishmeret-builder's message #309.
The code the plan names was read at main 6f647d6. Probes ran on clones in `<scratchpad>/fc/`. HOME there is a scratch
folder.

## The case (R1): it occurs

- THE CLOUD: the reviewer's report is pasted in a mishmeret-builder session (agentSetting `mishmeret-builder`) at
  2026-12-12T20:15:56Z. It reads "every tool call is refused before the guard runs, including Read, Bash, ToolSearch
  and WebFetch", and the message names `/root/work/mishmeret/.pins/5586679…`.
  - `git reflog show origin/main` dates 8250901: origin's main from 2026-12-09 19:42:18 until 61a90fe at 2026-12-10
    17:59:43.
  - 8250901's config pins 5586679.
  - `git diff --stat` of `.claude/mishmeret_shim.py` and `.claude/hooks/role_guard.py` is empty, both e10fdad..8250901
    and 8250901..main.
- THE OUTSIDE USER: relayed in mishmeret-operator's session (agentSetting `mishmeret-operator`) at
  2026-12-08T22:20:01Z: "The pin was woking and now it doesnt again ... Mishmeret's pinned commit 8… has no worktree".
- 21 OF 56: origin/main's reflog holds 56 pushes. Between consecutive pushes, `.claude/mishmeret.json`'s
  `mishmeret_commit` changed 21 times. The first push's pin equals its parent's.
- NO ROLE SESSION MET IT (a sentence of absence, R16), counted over every transcript (realpin.py):
  - Claude Code: 1,502 files under ~/.claude/projects (58 top-level files hold "has no worktree at"). Text that begins
    as the hook's own refusal occurs in one session alone: e5a8cc7b. That session is a probe in a scratch clone (f86),
    whose MISHMERET_DIR was an empty folder set by the probe.
  - pi: 4 files hold the phrase, each a read of the code or of a probe's output.
- REPRODUCED on clones at 8250901 (the cloud's) and at 6f647d6 (main), with probe.sh (the builder's forms plus two):
  - The cloud's message, rc 2, comes from an empty `.pins/` at `$HOME/work/mishmeret` (6), or from MISHMERET_ROLE with
    an empty folder there (5b).
  - With a role signal and no folder there, a different message comes (4, 4b): "Mishmeret is not at".
  - An empty folder or the clone itself at `$HOME/work/mishmeret`, and a `.pins/` in the clone alone, all give rc 0.
    The results are the same at both commits.
- THE CODE today: `.claude/mishmeret_shim.py:38` and `:90` read MISHMERET_DIR, else `~/work/mishmeret`, never the
  clone.

## The verifier's own read

This part was written before notes/design/fresh-clone-lockout-2026-12-13.md was read. The architect's log A19 (its
case lines) was read first, for the case's sources (R59). The plan itself carries the architect's conditions.

THE MEASURE, re-run: ten `git -C <root> rev-parse --path-format=absolute --git-common-dir` take 0.039-0.041 s on the
main clone, a worktree and a scratch clone. The plan says about 4 ms a call.

DON'T REINVENT THE WHEEL (R5): two cases were searched. Neither is a finding.
- Item 1 copies config.main_clone's command (mishmeret/config.py:404-409) into the shim. The shim runs before any pin
  is found, so it cannot import config. The plan ties the two by a test.
- Item 3 is a second, narrower sensitive check beside role_guard.sensitive_tool_refusal (role_guard.py:1664). The pin
  is missing, and running the guard from the working tree is ruled out. The plan holds the two together one way, by a
  test.

Other claims, read:
- setup_project.py never replaces a project's file (its docstring, line 14).
- pi's `read` reaches the guard as Read (pi_guard.ts:16, 64), and pi refuses every tool but read, bash, edit and write
  (:137). So the pass list by Claude Code's names covers pi too.
- The hooks run the session's project's shim (`$CLAUDE_PROJECT_DIR/.claude/hooks/...`), and the roles' sessions start
  in the main clone. So item 1 resolves to `~/work/mishmeret` for every role on this Mac, as today.

**LOW 1 - the measure misses the visitor test's role-signal loop, and the rule names no base for a relative path.**
- tests/test_visitor.py:59-66 sends a Read from sessions with a role signal and a missing pin, and asserts rc 2 with
  "has no worktree at".
  - Under item 2, a role's Read inside the clone passes. The measure names only :67-70 as changing.
  - The loop's READ (:47-48) has `"file_path": "README.md"`, relative, and no `cwd`.
- Item 3 says "real path, case-folded", but not what a relative path or an absent Grep/Glob `path` is resolved
  against. The guard's own check joins it to the event's cwd, with "." for an absent path (role_guard.py:1669, `at`).
- Seen if never fixed: the rule might resolve "README.md" against the hook's process cwd. That is pytest's folder,
  outside the clone, so the loop stays green by refusal. A role's Read passing would then be under no test.
- Asked:
  - Name the base: the event's cwd, as `at` (role_guard.py:1669) does, and what the rule does when the event has none (refuse).
  - Name :59-66 among the changed lines. Give them a Read inside the clone, seen to pass, and one outside, refused.

**NOTE 1 - stdin is read once.** `_visitor()` reads the event from stdin (shim:95). It then returns False for an
`agent_type` with no `agent_id` (:98), and the missing-pin rule needs that same event. When `.pins/` exists or a role
variable is set (:91), `_visitor()` returns before reading stdin. The build reads the event once and hands it to both.

**NOTE 2 - two costs that item 11's list does not name.**
- (a) Item 1 makes a second clone's checkout the clone itself. A ROLE session, or a shimmed command (`land.py`,
  `board.py`), in a second clone or a `git clone` copy of Mishmeret then finds no pin, unless MISHMERET_DIR names the
  set-up checkout. Today they use `~/work/mishmeret/.pins`.
  - On the record once: e5a8cc7b, the only role session in a scratch folder, a probe that set MISHMERET_DIR itself. So
    no live use is lost.
  - Worth one line in the costs and in REFERENCE.
  - The build's suite should run on a `git clone` copy too: the verifier's copies are such clones, and there the
    checkout is the copy.
- (b) Grep of a folder inside the clone that holds a hard link to a listed file passes. Item 3's inode check is
  Read's alone, and the guard's `_holds` (role_guard.py:1652-1655) compares paths. It passes the guard too, so the
  one-way test cannot see it. Named, not built.

## The architect's answers, folded in

notes/design/fresh-clone-lockout-2026-12-13.md (7a4549e), read after the part above was written.

- The case agrees with this review's run, line for line: the paste at 20:15:56Z, 8250901 and its window, the outside
  user at 22:20:01Z, 21 of 56. The architect found 56 Claude Code files. This review finds 58 top-level files; this
  session and the builder's grew since. In both counts the only real refusals are probes.
- Not re-run here: the Board's "3 no-role refusals of 153" (Q1). The reviewer decided Q1 on Board #52, "A - Build as
  planned", so this review does not dispute it (R15).
- Conditions 1-11 are in the plan at e33bdc7: items 1-6, Costs, Measure and Files. Each was read against the
  plan's text.
- Condition 4 names only test_visitor.py:67-70, as the plan does. LOW 1 (:59-66 and the base for a relative path) is
  this review's alone. So are NOTE 1 and NOTE 2(a).
- NOTE 2(b) qualifies Q3's "Why this suffices" ("a Grep under a folder inside the tree holds none"). That holds by
  path, not for a hard link inside the tree to a listed file outside it.
- No disagreement with the answer's decisions. Q1 and Q4 are the reviewer's (Board #52 A). Q2's pass list and Q3's
  one-way relation stand.

## Verdict

**READY ONCE REVISED.** LOW 1 is a revision of the plan's measure and item 3: the base for a relative path, and
test_visitor.py:59-66 named with a Read inside the clone seen to pass. NOTE 1 and NOTE 2 are lines in the plan. The
revision is notes only, so it does not come back here; the build is checked once, at its final commit. At that check:
- the case run as the cloud ran: a `git clone`, MISHMERET_DIR unset, HOME a scratch folder, probe.sh's rows;
- the suite in a worktree and on a `git clone` copy;
- each rule's mutation;
- the live check of the role signal (the architect's note).

## The build's check, at 95bf5fa (message #312)

`builder-fresh-clone-lockout` at 95bf5fa holds main e330edd. Its code is `.claude/mishmeret_shim.py` +109 -21 and
tests/test_visitor.py +120 -13, with REFERENCE.md, TUTORIAL.md and README.md. The plan's revision on V142 (198a7a2)
takes LOW 1, NOTE 1 and NOTE 2 in. Checked once, on `git clone -s` copies at 95bf5fa (`<scratchpad>/b312/`).

THE GATE: the suite, run the builder's brief's way with MISHMERET_DIR unset as well and `-p no:cacheprovider`, on the
`git clone -s` copy (NOTE 2(a)'s form, where the checkout is the copy): 366 passed, the same 5 "re-read the shipped
skill" warnings, rc 0.

THE CASE, run (case.sh). On a clone at 95bf5fa, HOME a scratch folder, the role variables unset, each row the hook
stub run on a real PreToolUse event:
- probe.sh's rows from V142:
  - THE CLOUD (a `.pins/` at `<HOME>/work/mishmeret`, the clone elsewhere): rc 0, where V142 gave rc 2 at 8250901 and
    at main.
  - No folder there, an empty folder, or the clone itself at the checkout: rc 0, a visitor.
  - A role variable and a Read inside: rc 0.
  - `agent_type` with no `agent_id` and a relative Read with no cwd: rc 2.
- A `.pins/` in the clone, the pin missing (the outside user's set-up):
  - Read inside, Glob `**/*.py`, Grep with no path and the clone as cwd, a relative Read against cwd, ToolSearch, and
    a subagent's Read: rc 0.
  - Bash, Edit, Write, WebFetch, an MCP tool, Read outside (/etc/hosts), a link inside the clone pointing outside,
    Glob `../*`, Glob `/etc/*`, Read `../x`, and Grep with no cwd: rc 2.
- With the config edited in the copy to list a scratch file:
  - a hard link to it inside the clone, read: rc 2;
  - a plain file: rc 0;
  - Grep over the folder holding the hard link: rc 0, NOTE 2(b) as named;
  - a listed path inside the clone: rc 2 for every Read.
- The message (row 10) names the operator, the two commands with this clone's paths, "The guard is kept because of
  MISHMERET_ROLE=mishmeret-builder, the folder <clone>/.pins", and what still passes. It says neither "remove" nor
  "in your own terminal".
- The copy was clean after (`git status --short` empty).

THE LIVE CHECK, which the builder had not run (live.sh): claude 2.1.346 in a scratch clone at 95bf5fa, HOME real (so
`~/work/mishmeret/.pins` exists, another clone's), `-p`, `--allowedTools "Read" "Bash(echo probe)"`, stream-json kept.
- No role: SessionStart's text is the visitor's ("This is a fresh clone of Mishmeret ..."). The Read returns
  "# Mishmeret", and Bash returns "probe".
- `--agent mishmeret-builder`: the Read passes, and Bash is refused: "The guard is kept because of
  CLAUDE_CODE_AGENT=mishmeret-builder, agent_type mishmeret-builder with no agent_id; Read, Grep and Glob inside <clone>,
  and ToolSearch, still pass". So 2.1.346 sets CLAUDE_CODE_AGENT in a hook's environment, and the architect's open
  note is answered. The SessionStart and SessionEnd board_hook lines fail, as the plan says the other hooks do.

THE REF HOOK, which runs this shim inside git with GIT_DIR passed through (ref_hook.py's HOOK; the main clone's
installed text, read). refh/run.sh: a clone, a worktree of it, and a reference-transaction hook shaped as HOOK
(`env -i ... GIT_DIR="${GIT_DIR-}" python3 -I`) that loads the shim and prints checkout().
- update-ref in the main clone (GIT_DIR ''), and update-ref, commit and branch in the worktree (GIT_DIR the worktree's
  gitdir), all give checkout() = the main clone. So the ref hook finds the same pin as before.

THE MUTATIONS: the builder's 13 (notes/fresh-clone/mutations.json), re-run through a copy of its wrapper, which copies
`.claude/` whole, on my clone, with `tests/test_visitor.py -q -k "not demo"`: BASELINE passed, 13 RED. Each mutation was
re-run alone for its failing tests (mutnames.py), and each fails in the test aimed at its rule:
- m1: the cloud's test :106 and checkout()'s test :131.
- m2 and m8: the role loop :73 and the cloud's test :109. m6: :73 and the one-way table :169.
- m3, m5 and m7: the one-way table, :175 and :169. m12: :176.
- m4: the set-up block :80. m9: :80 and :109. m10, m11 and m13: the role loop :73.

READ:
- `.claude/mishmeret_shim.py` at 95bf5fa, whole (241 lines). From tests/test_visitor.py, lines 40-200, the changed and
  new tests. The docs' diffs.
- settings.json: role_guard.py runs on PreToolUse alone, and the other hooks are `reports` (exit 1), so no prompt is
  blocked.
- R5: checkout() repeats config.main_clone's command, held to it by test :131 on a main clone, a worktree and a folder
  with no git (GIT_CEILING_DIRECTORIES set). `_inside` and `_reads_pass` stand beside role_guard's check, which the
  shim cannot import with the pin missing, and are held to it one way by the table.
- The net code: the shim +109 -21 (net +88, comments and docstrings included).

**NIT 1 - two comments still say the old default.**
- `.claude/mishmeret_shim.py:3-4`, the module's docstring: "The checkout is `~/work/mishmeret`, or MISHMERET_DIR".
  checkout()'s own docstring (:34-37) is right.
- `mishmeret/ref_hook.py:116`: "the shim's own default (~/work/mishmeret) when unset". That is true for a pinning
  project's shim, not for Mishmeret's own.
- Seen if never fixed: a reader of the shim's first paragraph is told the rule this piece removed.

**NIT 2 - README.md:214-215 run to 124 and 143 columns**; the file's prose wraps at 120. Five lines on main already
run longer.

**Verdict: VERIFIED, LANDED-READY.** NIT 1 and NIT 2 are the builder's, notes and comments only. Fixed or not, they
do not come back here. Not run here: project_shim.py, unchanged (plan item 6); a pinning project's hooks; Linux and
Windows. The cloud and the outside user's machine are not this Mac; the case was run in their layout.
