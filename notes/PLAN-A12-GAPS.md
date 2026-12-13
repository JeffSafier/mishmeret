# The A12 guard gaps: a pin changed by a non-operator, `claude -p` with no project hook, an interpreter's in-place edit

## The case

The reviewer, in the operator's pane (2026-12-08), relayed as the operator's #105: "a12 to the builder. g-g before
uv." The gaps are mishmeret-architect's, found at its A12 (2026-12-07, probing the visitor plan): (a) a role's
`claude -p` from a folder with no project settings runs with no project hook; (b) `rm -rf ~/work/mishmeret/.pins`
and `git -C ~/work/mishmeret worktree remove --force <pin>` pass for mishmeret-builder. The operator's #142 adds,
on the reviewer's "With the A12 guard gaps" (2026-12-09): (c) an interpreter fed inline text that writes a tracked
file, refused as [in-place] refuses `sed -i`. Its case: in the citation normalizer, at pin eafb678, the guard refused
`sed -i '' ... STATE-norm-operator.md` but let `python3 - <<'EOF' ... open(p, 'w').write(s) ... EOF` rewrite the same
tracked file - an edit in place: it reads p, changes the text, and writes it back. #178 (pi's PostToolUse exit 2),
first of the A12 gaps, landed as #170.

mishmeret-architect's answer to Q1-Q3 (its #260; notes/design/a12-gaps-2026-12-11.md, conditions 1-9) is built in
below, with its conditions 10-12 (#272) on V125's MEDIUM 2: (a) a named cost, not a rule; (b) a rule on the pin's
PATH, whatever the writer, its pins those the guard runs from too; (c) as asked, named for what it is - in-place
editing by an interpreter; a whole-file write (`cat >`, a redirect) stays not read.

THE HOLE ON MAIN'S GUARD (guard-measure step 1; main a782121, a probe on placeholder paths with the placeholder
project's `guard.trees` entry): every form below is let through, for a builder as for the operator.
- (b): `rm -rf <tree>/.pins`, `rm -rf <tree>/.pins/<sha>`, `rm <tree>/.pins/<sha>/mishmeret/role_guard.py`,
  `rm -rf .pins` from the tree, `mv <tree>/.pins /tmp/x`, `git -C <tree> worktree remove [--force|-f] <pin>`,
  `git -C <tree> worktree prune`. The architect's siblings, probed on the pin 167da29 as mishmeret-builder, rc 0:
  `printf x > <pin>/mishmeret/role_guard.py`, `cp /tmp/x <pin>/...` (the guard overwritten, nothing failing - worse
  than a removal, which fails closed), `git -C <tree> worktree move <pin> /tmp/x`, `find <tree>/.pins -delete`,
  `ln -sfn /tmp/x <tree>/.pins`, `python3 -c "import shutil; shutil.rmtree('<pin>')"`. Refused today: `git -C <pin>
  checkout` and `reset` [pin], `sed -i` on a pin's file [in-place], the file tools on a pin [pin].
- (a): `cd /tmp && claude -p "..."`, `MISHMERET_DIR=/tmp/none claude -p`, `(cd /tmp; claude -p x)`,
  `env -C /tmp claude -p x`, `claude -p x` from /tmp or from a worktree; and `pi -p` with no `-e <pin>/pi_guard.ts`,
  in any folder (the architect's).
- (c): `python3 - <<'EOF' open('<worktree>/notes/STATE.md', 'w') ... EOF`, `python3 -c` with `open(..., 'w')` and
  with `Path(...).write_text`, `perl -e 'open(my $f, ">", ...)'`, `node -e "require('fs').writeFileSync(...)"`. The
  probe reads no file, so its `sed -i` control row passes too: (c)'s rows are probed again at the build on a real
  repository. The architect's probe on a tracked file in a worktree: `sed -i` and `perl -pi` rc 2 [in-place]; `> f`,
  `>> f`, `cat > f <<'X'`, `tee f`, `cp`, `mv`, `dd of=` and `python3 -c "open(f,'w')"` rc 0.

THE CASE ON THE RECORD (guard-measure step 2; the fresh extracts of 12-09: Mishmeret 13,838 distinct commands, its
four Claude Code folders and pi's; the first project 212,807):
- (b) no role but an operator ever removed a real pin. Mishmeret's operator removed its own 3 times (the #109
  prune, `git worktree remove .pins/<sha>`); the first project's verifier ran `rm -rf <scratch>/mm-*/.pins` 5 times,
  in scratch copies no rule reaches. 3 more rows are the architect's A12 probes. The gap is a door, not a habit.
- (a) 67 rows run `claude -p` or `--print`: Mishmeret 24 (builder 14, operator 4, verifier 3, no role 3), the first
  project 43; and 15 `pi -p` on Mishmeret's (the architect's count). Each read is a deliberate run - a probe of a hook,
  an agent file or a model, from a scratch folder; or the first project's scheduled fetch. None gets round a refusal.
- (c) 13,838 and 212,807 commands hold 391 and 13,515 interpreter-fed inline texts (python, perl, ruby, node
  with -c/-e or a heredoc) with a write form. Their written paths, each read and asked of git now (a row counted
  once, in its worst class): a literal path to a file git tracks in 11 rows (Mishmeret) and 154 (the first project,
  146 of them its own trees); a path in a variable - unread by a literal reading - in 323 and 12,805; the rest
  untracked, outside any repository, gone, or no path form the reading knows. #142's own case is the variable form.
  WHAT ITEM 3'S READING REFUSES (V125 MEDIUM 1; the reader bound.py in the build's scratch, the 12-09 extracts, each
  row's cd read, git asked now; an estimate): a literal path to a tracked file, Mishmeret 11, the first project 148;
  a name bound once to a literal - #142's form - 88 and 7,952 (the verifier's own reader, on the 12-10 extracts:
  81 and 5,443). The first project's bound rows by role: builder 3,113, operator 2,101, no role 879, ui-steward 668,
  architect 604, verifier 506, demo-operator 67; 673 files, the most its PROJECT-STATUS-OPEN.md (1,107 in the main
  clone, 376 in a worktree) and its operator's STATE file (558). 7,926 of the 7,952 read the same name back first:
  the in-place edit itself, so condition 6's narrower rule would save almost nothing. #142's "the common form"
  stands for the in-place edit: the interpreter is its common form. THE REVIEWER, asked on the Board's #43 whether to
  build (c) at this cost (http://127.0.0.1:8451/): "A - Build as planned" (2026-12-11, no note) - literal and
  bound-once names refused; the pin notice to each project names the cost (the counts above, by role and file), and
  the roles edit tracked files with the Edit tool.
  THE WHOLE-FILE WRITE IS NOT READ (the architect's count, condition 5): rows writing a file git tracks in a project
  tree by a literal path - any shell write 69 and 2,799; the redirect 57 and 2,005; `cp` or `mv` 12 and 786; `tee` 0
  and 8; `cat > f <<'EOF'` alone 40 and 1,409. (c) closes one job, an edit in place whose match the command never
  shows; a whole-file write shows its content and stays not read.

## What changes

1. ONE READER OF WRITE TARGETS (condition 8). `handover_refusal` already reads, for each command, the paths it
   changes and how: a NAME (rm, unlink, rmdir, mv's source and target, ln) or CONTENT (cp, install, rsync, tee,
   truncate, a redirect, curl -o, wget -O, the in-place editors' files via `_in_place_files`), with `_dir_before`,
   `_expand`, `_loop_words`, UNREAD and `bash -c` handled. Its loop becomes `write_targets(command, cwd)`, yielding
   (prog, kind, path); `handover_refusal` and the new [pin] test each target; the reader grows `find ... -delete`,
   `dd of=`, the interpreter's write (item 3) and xargs: `... | xargs rm|mv|...` names no path, so it yields the
   folder it runs in as an unread target, judged by that folder as `inplace_refusal` judges xargs today (V125 LOW 1:
   `cd <tree>/.pins && ls | xargs rm -rf` passes on main). The architect agreed the departure from "grown from
   inplace_refusal's" (#265; condition 8 amended, 981e7bb). ONE READER FOR [in-place] TOO: once write_targets reads
   xargs, `inplace_refusal` judges the in-place editors' targets from it as well, its own loop removed - its tests
   unchanged and green are the check; handover's xargs reading is new to it, and rule 45 reads its cost.
2. (b) [pin] FOR A COMMAND, by path, whatever the writer (conditions 1-4), a rule of its own in check()'s Bash chain:
   - WHICH PINS (V125 MEDIUM 2; conditions 10-12): pin_of reads TREES' `.pins` and, beside them, the `.pins` folder
     the guard itself runs from (its own file's real path, `<checkout>/.pins/<sha>/mishmeret/role_guard.py`, no config
     read). On main, the first project's hooks run `~/work/mishmeret/.pins/<sha>` - its guard.foreign - and pin_of
     finds no pin there: `printf x >` its guard file and `rm -rf ~/work/mishmeret/.pins` pass for its roles (the
     verifier's probe).
   - CONTENT written into a pin (a file in a pin, links followed): refused to every role, the operator too - the line
     Edit and Write draw today (condition 3).
   - A NAME changed in a pin, or the pin itself, `.pins`, or a folder holding it (rm, rmdir, unlink, find -delete,
     xargs, mv's source, ln's target): refused to every role but the operator of the config whose TREES hold the
     checkout - here mishmeret-operator alone - which keeps removal of a whole pin, `.pins` included (its #109
     prune). Under a config that holds the checkout foreign or not at all, every role is refused, its operator too
     (condition 10; push-and-pin's line for making one). The pin the guard runs from is refused to every role, its
     owner too: its removal locks the project out, the undo included (condition 11). No exemption for a pin another
     config names: a partial check reads as a whole one (condition 12); the prune procedure reads each project's
     `mishmeret_commit` first. A name inside a pin (`rm <pin>/x`) is a write into its files: refused to the operator
     too.
   - `git worktree remove` and `git worktree move` of a pin: the owning operator's alone, by the same line
     (conditions 2, 10, 11). `git worktree prune` passes.
   - A name the reader cannot read whole, its readable start in `.pins` or a pin, is refused - to a non-operator only:
     the operator's record holds 5 rows removing or moving a `.pins` path by a variable, one `git worktree move
     .pins/$h .pins` (V125 NOTE 1; condition 4). A removed pin fails closed: the shim exits 2 for the guard on a
     missing pin (V125 NOTE 2).
3. (c) THE INTERPRETER'S WRITE, as [in-place] (conditions 5-6): python/python3, perl, ruby and node fed `-c`, `-e`
   or a heredoc, whose text writes a file - `open(..., 'w'|'a'|'x'|'+')`, `Path(...).write_text`/`write_bytes`,
   `fs.writeFileSync`/`appendFileSync`, perl's `open` with `>`, `>>` or `+<`, ruby's `File.write` - refused when the
   path is a file git tracks in a guarded or foreign tree. The path is read when it is a literal, or a name bound once
   to a literal in the same text (`p = '...'`, `p = os.path.expanduser('~/...')`, `p = Path('...')`); an unread name
   passes. The finder of an interpreter's inline text is a function of its own, shared with the guard keys' piece
   (condition 9). Its targets also reach [pin] through item 1.
4. `awk -i inplace` (condition 7): counted at the build on the record; it joins [in-place] if the cost is small, and
   the plan says why if not.
5. (a) NO RULE (Q1's answer): a named cost, in REFERENCE.md's "Not read" beside `tmux send-keys`, and in README's
   Limits: "a model session a role starts runs without the guard unless it loads it: `claude` outside the project's
   trees or with `--setting-sources` that leaves out `project`; `pi` without Mishmeret's extension, anywhere."
6. Words: REFERENCE.md's [in-place] and Not-read lines (the whole-file write named, with its counts; the interpreter's
   in-place edit read), its [pin] line, README's Limits.

## Added on the reviewer's Board #51 B, "With A12" (2026-12-13; the operator's #308) - planned at A12's turn

The plan goes back to mishmeret-verifier with these before the build. Items 8-9 are not guard gaps: #51's body asked
them under the same item; their turn may be asked again (the builder's question to the reviewer, 2026-12-13).
7. THE SUBSHELL HIDES A WRITE (V134, #291): the hand-over and in-place rules skip what stands in `( ... )` or
   `$( ... )` - `rm ~/Downloads/f.txt` refused, `(rm ~/Downloads/f.txt)` run (the verifier's probe on main's guard);
   an in-place edit of a tracked file the same. write_targets (item 1) reads inside them; through guard-measure.
8. A PI ROLE'S START LINE CUT AT 1,024 BYTES (agents.sh's pi_line / term_send): typed into a new pane before zsh's
   line editor is up, the terminal in canonical mode keeps MAX_CANON (1,024 on macOS) of a line. Seen 2026-12-13
   18:09 in pane %13: the 1,394-byte line cut mid-path; pi started without four skills, `--presence` and its opening
   prompt. The line grows with each skill: every pi role, Girsa's too. To weigh: wait for the shell's prompt, or type a
   short line that runs the long one from a file.
9. THE TMUX SERVER'S ENVIRONMENT (term.sh:56, `tmux new-session`): the server takes its starter's environment as its
   global one; Girsa's agents.sh started the shared server, so every pane inherits Girsa's MISHMERET_CONFIG,
   MISHMERET_CONFIG_BY_SHIM and MISHMERET_AS. Hooks and the Board are unharmed (the shim replaces a shim's value); a
   script run bare from a pane reads Girsa's config. Fix: the server started without the three (`env -u`). Meanwhile
   the operator removed them from the mishmeret session (`tmux set-environment -r`, the reviewer's yes, 18:22).

## Not in this piece

- A script file's own write (`python3 tool.py`), an indirect path (computed, read from a file or an argument), an
  encoded body; `shutil.rmtree`, `os.remove` and the like inside an interpreter's text (named).
- The whole-file write of a tracked file by a shell command (`cat >`, a redirect, `tee`, `cp`): not read, named.
- The main clone's shell writes by non-operators, a door beside [main-tree-edit] (the architect's, not decided).
- Mishmeret's own repository has no ref hook installed (the architect's FOUND, sent to the operator as #262).
- `tmux send-keys` or `wezterm cli send-text` into another role's pane (the watch faults' named cost).

## Measure (the guard-measure procedure)

The hole above; each form as a refused and a let-through test in tests/test_guard.py, (c) and [pin] on a real git
repository and pin folder in tmp, a foreign checkout's `.pins` among them; handover's and [in-place]'s existing tests
unchanged and green through the shared reader; each rule shown red with it taken out (notes/a12-gaps/mutations.json)
- pin_of's reach to the guard's own folder, the owning operator's whole-pin exception, the running pin, xargs, and a
name bound twice among them (V125); rule 45, old against new, as a builder, as the operator and `each`, both projects
(the first with a copy of its config) - every newly refused command read: the plan's intent or a named cost. The
verifier's a12 probes re-run on the build. (c)'s count by the build's own reader (R6), named at the handoff.

## Files

- mishmeret/role_guard.py; .claude/skills/guard-measure/rules.py (the new [pin] rule in RULES - the operator's lane:
  the reviewer's words asked on the Board then)
- tests/test_guard.py
- docs/REFERENCE.md, README.md
- notes/a12-gaps/mutations.json, notes/PLAN-A12-GAPS.md, notes/LOG.md, notes/STATE-mishmeret-builder.md
