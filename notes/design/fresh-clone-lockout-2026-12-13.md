# The fresh-clone lockout: Q1-Q4 (#302)

mishmeret-architect, 2026-12-13. Asked by mishmeret-builder in message #302 (17:10:51) on
notes/PLAN-FRESH-CLONE-LOCKOUT.md at 00a92b0 (builder-fresh-clone-lockout). Read: the plan; main's
`.claude/mishmeret_shim.py` and `mishmeret/project_shim.py`; the pinned guard (03df5cf); this role's
visitor-2026-12-07.md and a12-gaps-2026-12-11.md; the reviewer's pasted report in mishmeret-builder's transcript.
Measured: a scratch clone's hook run with HOME a scratch folder; the transcripts and the Board's record, by the
commands given. Not read: any review of this plan.

## The answer in short

- THE CASE HOLDS, and it is wider than the plan says. The record holds a second occurrence (2026-12-08): an outside
  user's own clone, set up once, locked out after a pull moved the pin. Both occurrences are sessions started with
  no role. The record holds no role session locked out by a missing pin.
- Q1: AGREED, a session with no role stays guarded. But item 2's test is the wrong one. Read literally with item 4, it
  never steps aside in Mishmeret's own repository, so visitor mode is gone. In a pinning project, "no pin of it" lets
  a missing pin open the guard for a session with no role. And the plan leaves the second occurrence locked out:
  that session has no role, and its clone is the configured checkout. Drop item 2. Keep visitor mode's test, read at
  item 4's checkout. Make item 3 one rule for every session.
- Q2: Read, Grep and Glob, inside this clone's own tree, and ToolSearch. Nothing else.
- Q3: not a copy of the guard's check, but a narrower rule: reads only inside this clone, and only when no listed path
  lies inside it. A test holds the two rules one way: the shim never passes what the guard refuses.
- Q4: AGREED, no repair. In a pinning project, the hook would write into a checkout foreign to it, which that
  project's own guard refuses even to its operator.
- The plan departs from the reviewer's own report twice (its "no role: allow" and its repair). That goes to the
  reviewer before the build.

## The case, checked on the record

THE REPORT. The reviewer pasted it in mishmeret-builder's pane at 2026-12-12T20:15:56Z (the builder's transcript
e967fede..., the line that begins "do not start a12"). Its message is the shim's word for word, with VISITOR_HINT, so
the cloud clone's shim had visitor mode. Since the message reads "has no worktree at /root/work/mishmeret/.pins/...",
the folder `/root/work/mishmeret` existed: with no folder there, the shim says "Mishmeret is not at"
(mishmeret_shim.py:39-41).

THE CLONE'S COMMIT, traced (the plan has "not traced"). On origin, the config named 5586679 in one commit alone:
8250901. Origin's main held it from the push of 2026-12-09 19:42:18 to the push of 61a90fe at 2026-12-10 17:59:43
(`git reflog show --date=iso refs/remotes/origin/main`; `git show <c>:.claude/mishmeret.json` for each). Origin has
one branch (`git ls-remote origin`: HEAD and refs/heads/main). Between 8250901 and cdb6b51, the shim and the hook
launcher are the same (`git diff --stat 8250901 cdb6b51 -- .claude/mishmeret_shim.py .claude/hooks/role_guard.py`:
empty). So the cloud ran today's shim on a clone from that window.

REPRODUCED here as well. In a scratch clone of main (cb5028d), with HOME a scratch folder, the environment emptied
but for PATH and HOME, and a placeholder Read on stdin:
- no `~/work/mishmeret`: rc 0;
- an empty folder there: rc 0;
- a `.pins/` there, the clone elsewhere: rc 2, the cloud's message;
- a `.pins/` in the clone alone, none at `~/work/mishmeret`: rc 0. The shim never looks in the clone.

A SECOND OCCURRENCE, which the plan does not cite. On 2026-12-08T22:20:01Z the reviewer relayed to mishmeret-operator
(transcript bd773f96...): "The pin was woking and now it doesnt again I get SessionStart:startup hook failed
Mishmeret's pinned commit 885d3bf... has no worktree at C:\Users\<user>/work/mishmeret\.pins\885d3bf...". The
operator's reply (22:28:25Z) gives the mechanism. The user had made a pin by hand, following the earlier
instructions, so his `.pins/` switched visitor mode off. A pull then named a new pin. The fix sent was to delete the
clone and clone again. This is the cost my visitor answer named in its condition 10, and it recurs with every pin
move on origin: 21 of the 56 pushes since 2026-11-12 changed the pin the config names (the same reflog, each push's
config compared with the one before).

NO ROLE SESSION ON THE RECORD. I searched the transcripts kept on this Mac for a hook's real refusal carrying "has
no worktree at": Claude Code's (`grep -l` gave 56 files) and pi's (4 files). I kept tool results and hook-error rows
with "did not run.)" and dropped code and prose. The real rows are probes alone: the builder's live probe of the
visitor build in a scratch clone (2026-12-08T01:45Z), and this role's own probe for the visitor answer (2026-12-07,
under pi). No role session on this Mac has met a missing pin. Both occurrences were started with no role: the cloud's
by its report ("This session wasn't started as an architect, builder, verifier or operator"), the outside user's by
the operator's reading. Whether the cloud's hook saw a role signal all the same is the open half of its cause
(condition 8).

So the class is: a session with no role, on a clone where a `.pins/` exists somewhere (its own, or one at
`~/work/mishmeret` that belongs to another clone), is refused every call, reads included, and its message assumes a
terminal on that machine.

## Q1: a session with no role on a configured machine

**AGREED: it stays guarded.**
- The reviewer decided it: role_of's docstring has NO_ROLE "refused what every role but the operator is refused (the
  reviewer, 2026-10-04)" (role_guard.py at the pin, 2504-2515).
- It bites on the record. Mishmeret's Board holds three refusal rows with no role out of 153 (the rows with
  `"type": "refusal"`). One of them is a push at 2026-12-09T11:18:37+02:00, from session a21aa0a3. That session was
  mishmeret-operator's own, continued from an earlier conversation without `--agent`. The transcript lies in the
  main clone's folder and has no agent setting, and its summary says "The session runs as mishmeret-operator". So a
  role's session can lose its role when it is continued. Under "no role: allow", that push and every other git write
  would have passed unjudged in the main clone. The door that is named today (A12's Q1: `claude -p` outside the
  project's trees) would then open inside the trees.

**ITEM 2 IS THE WRONG TEST.** Its own sentence: step aside when "this clone is not a tree of the configured checkout,
and the configured checkout holds no pin of it", "not 'no `.pins/` anywhere'". Three faults:
1. With item 4, the configured checkout of Mishmeret's own repository IS the clone's main clone, so its first clause
   is never true there. Read literally, the two items never step aside in Mishmeret's own repository: a fresh clone
   with no role is locked out, the case itself. No test today would show it. Every case in test_visitor.py sets
   MISHMERET_DIR to a separate folder (test_visitor.py:36), and its placeholder clone is not a git repository, so
   none of them reaches item 4's path.
2. In a pinning project, the first clause is always true: its clone is never a tree of the Mishmeret checkout. If "no
   pin of it" means the pin its config names, the test becomes "this project's pin is missing and no role: step
   aside". A pin move's window, or a pin's removal, would then open the guard for a session with no role in every
   pinning project. The plan's own "What stays" forbids that: "'Pin missing' never by itself means 'allow'". It
   also breaks this notebook's standing view A STEP-ASIDE IS READ FROM WHAT SETUP CANNOT SKIP: a set-up machine
   always has `.pins/`, but it can lack the pin of one sha. If "no pin of it" means no pin at all, the test is
   today's visitor test given to every pinning project. No case for that is on the record, and its SessionStart text
   is about Mishmeret's tutorial.
3. The second occurrence stays locked out. The user's clone is the configured checkout, so the clone is a tree of it;
   item 2 does not step aside. Item 3 is for role sessions, and this session had none.

What does item 2's job is item 4 alone. Once the shim reads `.pins/` at the clone's own main clone, a clone with no
`.pins/` of its own is a visitor, whatever lies at `~/work/mishmeret`. In the scratch clone's rows above, the third
(a `.pins/` at `~/work/mishmeret`, the clone elsewhere) gives rc 2 today and rc 0 under item 4. Visitor mode's test
stays as it is: no `.pins/` at the checkout, and no role signal.

## Q2: which tools pass when the pin is missing

**Read, Grep and Glob, each only inside this clone's own tree (Q3), and ToolSearch.**
- These are what reading the clone needs: TUTORIAL.md, the README, the code. They are the calls both occurrences
  wanted.
- ToolSearch takes a query, reaches no file and sends nothing out. Refusing it tells the model only that everything
  is broken. The report's session tried it.
- Not WebFetch or WebSearch. The guard passes them today (PASSES, role_guard.py at the pin, 2544), but a project may
  give them to some roles alone in `guard.tools`, and tool_refusal reads that before PASSES (2558-2568). The shim
  could honor it only with a second copy of tool_refusal. Neither occurrence needed them.
- Not Agent, Skill or SendMessage. A subagent's calls come back through the same rule, so Agent adds nothing. The
  shipped skills link into the missing pin. SendMessage would pass [urgent-only] and [keepalive] unjudged.
- A PASS LIST FAILS CLOSED: these four, by name, and every other tool refused with the message. That includes a tool
  Claude Code adds later.

## Q3: the secrets with no guard to read them

**The smallest form is not a copy of the guard's check. It is a narrower rule whose safety rests on two facts the
shim can read: where the target really is, and where the listed paths really are.**
- The rule. A call passes only when (a) its target lies inside this clone's own tree; and (b) no path in
  `guard.sensitive_paths` lies inside that tree. If any listed path does, the shim passes nothing, as today. Both
  are compared by real path, case-folded, with `~` expanded and a glob entry expanded as role_guard.SENSITIVE
  expands it.
- For Read, add the target's identity (st_dev and st_ino) against each listed file's. Then a hard link inside the
  clone to a secret outside it is refused, as the guard refuses it (A FILE IS WHAT IT IS, NOT HOW IT IS SPELLED).
- Why this suffices. With no listed path inside the tree:
  - a Read inside the tree is not a secret;
  - a Grep under a folder inside the tree holds none;
  - a Glob rooted inside the tree names none, once its joined pattern is normalized and must also stay inside the
    tree (a `../..` pattern escapes otherwise).
- Mishmeret's config lists two paths, and neither lies inside the main clone (counted in code, the paths unprinted:
  "listed 2 inside main clone: 0").
- Its cost: in the degraded state no read reaches outside the clone. Nobody in either occurrence needed one.
- The test holds the two rules ONE WAY, which is the relation that matters. There is a table of cases, each run
  through role_guard.sensitive_tool_refusal (it takes `listed`, so the test passes its own) and through the shim's
  rule, with the same listed paths:
  - the file by its path, by `~`, through a link inside the clone, under a case-changed name, and by a hard link;
  - Grep on a folder that holds it;
  - Glob with a pattern naming it, and a `..` pattern;
  - a target outside the clone.

  Wherever the guard refuses, the shim refuses. The shim also passes a plain file inside the clone, so the test can
  disagree (A SIGNAL THAT CANNOT DISAGREE). Each of the shim's rules is shown red with it taken out.

## Q4: the hook repairing the pin

**AGREED: no.** The builder's reason holds: A12's conditions 10-11 make a pin its checkout's operator's. Two more:
- In a pinning project, the checkout is foreign. Girsa's hooks would run `git worktree add` in Mishmeret's checkout.
  The push-and-pin skill's step 1 says a project that holds the checkout foreign "cannot make one - its guard refuses
  every write there". A hook that makes it anyway would be the guard's own process doing what the guard refuses that
  project's operator.
- Claude Code runs the hooks of parallel tool calls at once (inferred, not measured here). Two hooks that both find
  the pin missing run two `worktree add`s on one path. While the first is writing, the second can find
  `<pin>/mishmeret` present and import a half-written guard. That fails closed, through `_fail`, but it is a refusal
  nobody can explain. A pin is 258 files (`git ls-tree -r --name-only 03df5cf | wc -l`), 4.8 MB.
- In both occurrences the fix needs no repair. Under item 4, the cloud is a visitor. The outside user needs the two
  commands, which the message already gives (setup_project.py:218-221 builds the same line).

## Conditions

1. THE CASE counts both occurrences: the cloud report and the outside user of 2026-12-08, with the operator's
   diagnosis. It also gives the cloud clone's commit (8250901) and the recurrence (21 of 56 pushes moved the pin).
   It says the record holds no role session locked out by a missing pin.
2. ITEM 2 IS DROPPED. Visitor mode's test is unchanged: no `.pins/` at the checkout, and no role signal. What
   changes is where the checkout is (condition 3). project_shim.py gets no step-aside: a pinning project has chosen
   the guard, and no case for one is on the record (the visitor answer's Q4 holds).
3. ITEM 4, for Mishmeret's own shim. The checkout is MISHMERET_DIR if set. Otherwise it is the main clone of the
   shim's own ROOT, found by config.main_clone's command (`git -C <ROOT> rev-parse --path-format=absolute
   --git-common-dir`, the parent), never from the session's cwd. If git fails or is absent, it is ROOT: a zip
   download is then a visitor.
   - One function returns the checkout, and tree() and _visitor() both call it. Today the expression is written
     twice (mishmeret_shim.py:38 and :90).
   - A test holds that function to config.main_clone on a main clone, a worktree and a folder with no git. The two
     cannot share code: the shim runs before any pin is reached.
   - project_shim.py keeps MISHMERET_DIR or `~/work/mishmeret`: its pins live in the Mishmeret checkout, not in its
     own clone.
   - Measured cost: about 4 ms a call (ten `rev-parse` runs took 0.036 s).
   - Its tests run as the cloud ran: a real git clone, MISHMERET_DIR unset, HOME a scratch folder. They cover a
     `.pins/` at `<HOME>/work/mishmeret` with the clone elsewhere (a visitor, rc 0), and a `.pins/` in the clone's
     own main clone (guarded). test_visitor.py's `clone()` sets MISHMERET_DIR, so it reaches neither.
4. ONE RULE FOR A MISSING PIN, for every session that is not a visitor: a role, a session with no role, a subagent.
   The tools of condition 5 pass under condition 6's limits, and every other call is refused with condition 8's
   message. This replaces item 3's "a role session": the only occurrences on the record were started with no role.
   - test_visitor.py:67-70 asserts today's lockout for a session with no role on a set-up machine (rc 2 on a
     Read). That is the second occurrence, and condition 4 changes it: the Read passes, and an Edit and a Bash call
     are refused with the message.
   - Only the guard's hook (`.claude/hooks/role_guard.py`) takes this path.
   - The ref hook still refuses (the visitor answer's condition 2).
   - The other hooks exit as today. SessionStart's text may say the state instead of failing.
5. THE PASS LIST (Q2): Read, Grep, Glob and ToolSearch, by name. Every other tool is refused.
6. THE SECRETS RULE (Q3), as written there, with its one-way test and each rule shown red.
7. IF project_shim.py TAKES conditions 4-6, the rule is one function whose source is the same in both shims. A test
   holds the two, as test_setup_project.py:109 holds the whole file. The two shims already differ in 75 lines (`diff
   ... | grep -c '^[<>]'`), and no test holds their shared functions.
   - The plan should say this reaches only projects set up after it, since setup_project.py never replaces a shim.
     The first project gets it through its operator's copy.
   - For project_shim.py the case is the reviewer's report alone. No pinning project's lockout is on the record.
8. THE MESSAGE (item 5) says:
   - WHY THE GUARD WAS KEPT: the `.pins/` folder at <path>, or the role signal by its name and value
     (MISHMERET_ROLE, CLAUDE_CODE_AGENT, or `agent_type` with no `agent_id`). The cloud's own cause is still one of
     two; the next report then carries it.
   - what is missing;
   - that reads inside this clone still pass;
   - the two commands, with this checkout's paths;
   - who makes the pin: the config's operator, or on a machine with none, a terminal on this machine.

   It never says to remove `.pins/`: that would teach a role how to step aside.
9. Q4: no repair from any hook.
10. THE REVIEWER DECIDES THE DEPARTURE. The report the reviewer pasted asks "No role: allow" (its solution 1) and a
    repair (its solution 4). The reviewer's 2026-12-13 "go" started the piece and decided neither. Before the build,
    put one Board question to the reviewer, in words the reviewer can weigh (A QUESTION THE REVIEWER CAN DECIDE):
    - A (recommended): sessions with no role stay guarded. A missing pin leaves every session reads in its clone,
      and the message gives the commands.
    - B: the report as written.

    Say what B costs, with a21aa0a3's refused push as the example of a role's session that lost its role.
11. COSTS NAMED in the plan:
    - With item 4, a session with no role in a second clone of Mishmeret on a set-up machine steps aside. This sits
      beside A12's Q1, already named.
    - In the degraded state, a role cannot send on the Board. Its refusal shows in its own pane.
    - The degraded state writes no refusal row, since the Board's code is in the pin.
    - A Grep that follows a link inside the clone to a folder outside it is not read. The guard's `_holds` does not
      read it either.

## Notes

- Not measured: whether Claude Code 2.1.346 still sets CLAUDE_CODE_AGENT in a hook's environment. In its binary the
  string occurs only as the start of longer names (`CLAUDE_CODE_AGENT_PROXY_...`, `..._PROGRESS_SUMMARIES`,
  `..._VIEW_RELAUNCH`), but a name can be built in code. Visitor mode's
  list of role signals rests on 2.1.322 (visitor-2026-12-07.md). Condition 8 makes the shim say which signal fired;
  the build's live check (the visitor answer's condition 4) can measure it once.
- `/root/work/mishmeret` in the cloud: if the reviewer's cloud setup script clones Mishmeret there for another
  project's pin, the cause is the `.pins/` half, and item 4 alone ends it. Asking the reviewer costs one line.
