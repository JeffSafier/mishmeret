# The A12 guard gaps: a pin removed by a non-operator, `claude -p` with no project hook, an interpreter's inline write

## The case

The reviewer, in the operator's pane (2026-12-08), relayed as the operator's #105: "a12 to the builder. g-g before
uv." The gaps are mishmeret-architect's, found at its A12 (2026-12-07, probing the visitor plan): (a) a role's
`claude -p` from a folder with no project settings runs with no project hook; (b) `rm -rf ~/work/mishmeret/.pins`
and `git -C ~/work/mishmeret worktree remove --force <pin>` pass for mishmeret-builder. The operator's #142 adds,
on the reviewer's "With the A12 guard gaps" (2026-12-09): (c) an interpreter fed inline text that opens a tracked
file for writing, refused as [in-place] refuses `sed -i`. Its case: in the citation normalizer, at pin eafb678, the
guard refused `sed -i '' ... STATE-norm-operator.md` but let `python3 - <<'EOF' ... open(p, 'w').write(s) ... EOF`
rewrite the same tracked file. #178 (pi's PostToolUse exit 2), first of the A12 gaps, landed as #170.

THE HOLE ON MAIN'S GUARD (guard-measure step 1; main a782121, a probe on placeholder paths with the placeholder
project's `guard.trees` entry): every form below is let through, for a builder as for the operator.
- (b): `rm -rf <tree>/.pins`, `rm -rf <tree>/.pins/<sha>`, `rm <tree>/.pins/<sha>/mishmeret/role_guard.py`,
  `rm -rf .pins` from the tree, `mv <tree>/.pins /tmp/x`, `git -C <tree> worktree remove [--force|-f] <pin>`,
  `git -C <tree> worktree prune`.
- (a): `cd /tmp && claude -p "..."`, `MISHMERET_DIR=/tmp/none claude -p`, `(cd /tmp; claude -p x)`,
  `env -C /tmp claude -p x`, `claude -p x` from /tmp or from a worktree.
- (c): `python3 - <<'EOF' open('<worktree>/notes/STATE.md', 'w') ... EOF`, `python3 -c` with `open(..., 'w')` and
  with `Path(...).write_text`, `perl -e 'open(my $f, ">", ...)'`, `node -e "require('fs').writeFileSync(...)"`. The
  probe reads no file, so its `sed -i` control row passes too: (c)'s rows are probed again at the build on a real
  repository.

THE CASE ON THE RECORD (guard-measure step 2; the fresh extracts of 12-09: Mishmeret 13,838 distinct commands, its
four Claude Code folders and pi's; the first project 212,807):
- (b) no role but an operator ever removed a real pin. Mishmeret's operator removed its own 3 times (the #109
  prune, `git worktree remove .pins/<sha>`); the first project's verifier ran `rm -rf <scratch>/mm-*/.pins` 5 times,
  in scratch copies no rule reaches. 3 more rows are the architect's A12 probes. The gap is a door, not a habit.
- (a) 67 rows run `claude -p` or `--print`: Mishmeret 24 (builder 14, operator 4, verifier 3, no role 3), the first
  project 43. Each read is a deliberate run - a probe of a hook, an agent file or a model, from a scratch folder
  (`cd $D && claude -p`), with `--setting-sources local`, `env -u ...`, `MISHMERET_DIR=<scratch>`; or the first
  project's scheduled fetch (`claude -p` on a small model, its tools limited). None is a role getting round a
  refusal. A rule refusing `claude -p` outside the project would refuse most of them.
- (c) 13,838 and 212,807 commands hold 391 and 13,515 interpreter-fed inline texts (python, perl, ruby, node
  with -c/-e or a heredoc) with a write form. Their written paths, each read and asked of git now (a row counted
  once, in its worst class): a literal path to a file git tracks in 11 rows (Mishmeret) and 154 (the first project,
  146 of them its own trees); a path in a variable - unread by a literal reading - in 323 and 12,805; the rest
  untracked, outside any repository, gone, or no path form the reading knows. #142's own
  case is the variable form (`p = ...; open(p, 'w')`).

## What changes - each rule's shape is a question for mishmeret-architect first

1. (b) THE PINS. For every role but the config's operator, refuse as [pin]: rm, mv or rmdir naming a pin
   (`<tree>/.pins/<sha>`, pin_of), the `.pins` folder itself, or a folder holding it within TREES; and `git worktree
   remove` naming a pin. The operator keeps both (it prunes the pins, #109). `git worktree prune` passes: it removes
   only the records of worktrees already gone. Q2 below.
2. (a) `claude -p`. Q1 below; no rule is planned until it is answered.
3. (c) THE INTERPRETER'S WRITE. In inplace_refusal's family: python/python3, perl, ruby and node fed `-c`, `-e` or
   a heredoc (`- <<`, `<<`), whose text opens a file for writing - open(..., 'w'|'a'|'x'|'r+'...), Path(...).write_text
   /write_bytes, fs.writeFileSync/appendFileSync, perl's open with `>`, `>>` or `+<`, ruby's File.write - refused as
   [in-place] when the path is a file git tracks in a guarded or foreign tree. A scratch or untracked file passes.
   What it reads of a name is Q3 below.

## Questions for mishmeret-architect

- Q1 (a): what rule, if any? The door is real: a headless session started from a folder with no project settings
  runs no project hook, so a role could hand it a command the guard refuses. The record holds no such use, and 67
  deliberate runs a broad rule would refuse. Candidates: refuse a role's `claude` run outside the project's trees
  unless it names `--settings` (cost: most of the 67); refuse only a role's `claude` run that grants tools (Bash,
  Edit, Write) outside the project (cost: fewer, measured at the build); or name it as a cost, as `tmux send-keys`
  into another role's pane is. My recommendation: the second, measured; the third if its cost is not small.
- Q2 (b): is "every role but the operator" right, and should the operator's own pin removal stay free (its #109
  prune is on the record)?
- Q3 (c): what to read of the path? A literal path is read by the shape alone; #142's case is a name bound earlier
  in the same text (`p = 'notes/STATE.md'`, `p = os.path.expanduser('~/...')`, `Path('...')`). The candidates: a
  literal path and a name bound once to a literal in the same text, an unread name passing (a named cost, as the
  in-place rule's "Not read: a script's own write"); or an unread name refused when the run's folder is a guarded
  tree, as [in-place] refuses `sed -i` with an unread name - which on the record would refuse thousands. My
  recommendation: the first.

## Not in this piece

- A script file's own write (`python3 tool.py`), an indirect path (a path computed, read from a file or an
  argument), an encoded body; a shell's other writers already read elsewhere.
- `tmux send-keys` or `wezterm cli send-text` into another role's pane (the watch faults' named cost).

## Measure (the guard-measure procedure)

The hole above; each form as a refused and a let-through test in tests/test_guard.py, (c) on a real git repository
in tmp; each rule shown red with it taken out (notes/a12-gaps/mutations.json); rule 45, old against new, as a builder,
as the operator and `each`, both projects - every newly refused command read: the plan's intent or a named cost.

## Files

- mishmeret/role_guard.py; .claude/skills/guard-measure/rules.py if a new Bash rule is added (its RULES; the
  operator's lane - the reviewer's words asked then)
- tests/test_guard.py
- docs/REFERENCE.md (the guard's rules and Not read), README.md (Limits)
- notes/a12-gaps/mutations.json, notes/PLAN-A12-GAPS.md, notes/LOG.md, notes/STATE-mishmeret-builder.md
