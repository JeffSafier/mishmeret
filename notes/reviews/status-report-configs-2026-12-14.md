# The status report finds each pinning project by its config (836257a) - mishmeret-verifier

mishmeret-operator's message #361 (2026-12-14 08:46), on this role's #360: check a landing before it lands. One commit,
836257a, on main 076e712 (`git merge-base`). `.claude/skills/status-report/SKILL.md` alone, +25 -16 (`git show
--stat`). Step 4's script takes no argument. It walks each tree directly under `~/work`, reads its
`.mishmeret/config.json`, else its `.claude/mishmeret.json`, and keeps the trees that name a `mishmeret_commit`. It
leaves out Mishmeret's own trees (a `mishmeret/` folder) and reads each project's Board once. `guard.foreign` is no
longer the list. Checked once: the step's script extracted from the file at 836257a (`git show`) into
`<scratchpad>/c361/step4.py`, and run.

THE CASE (R1): it occurs. This role's status report of 2026-12-14 (Q&A #5) ran the old script's form on each
`guard.foreign` tree. A `[ -f ]` of `.claude/mishmeret.json` failed in all three:
- the first project's tree and the citation normalizer's keep `.mishmeret/config.json`;
- `~/work/hashorashim` has no config and pins nothing.
So the old script found no pinning project. The normalizer pins Mishmeret and is not in `guard.foreign`.

THE ORDER: config.py:187-188 reads `<top>/.mishmeret/config.json` when it exists, else `<top>/.claude/mishmeret.json`.
The script's order is the same.

THE RUN (step4.py, rc 0): 15 trees, the operator's count.
- The normalizer's 2 pin eafb678.
- The first project's 13 pin 93798aa.
- No Mishmeret tree and no hashorashim.
- No open item about Mishmeret on either Board. This role's own read of the same Boards for Q&A #5 found none.

`--tests none`: `git grep` at 836257a over tests/, mishmeret/ and .claude/ finds no reader of
`.claude/skills/status-report`. tests/test_sessions.py:425 names the shipped `mishmeret-status-report`, a different
file.

**LOW 1 - the step says "main trees and worktrees alike", and the script reads only the trees one level under
`~/work`.**
- The first project's `git worktree list`, `.pins` left out, has 16 trees. 15 hold a config, and the script prints 13.
- It misses `~/work/girsa-copies/alpha-rc22-code` and `~/work/girsa-copies/alpha-rc22-final-code`, worktrees of the
  first project's repository that sit two levels down. Both pin 93798aa today.
- Seen if never fixed: a project's tree below `~/work/*/` that pins another commit is left out, and the report says
  the project runs one pin while that tree runs another. A release copy is such a tree. A pinning project whose main
  tree sits deeper is not found at all.
- The fix, run (R37): the same walk, then `git -C <tree> worktree list --porcelain` for each project found, each
  worktree's config read in config.py's order, and a tree holding `mishmeret/` left out. It prints 17 trees: the
  first project's 15 (the two copies among them) and the normalizer's 2, with nothing of Mishmeret's. The other
  choice is a sentence in the step naming the trees it does not read; the operator's message names "~/work alone" as
  a shortcut, and the step's text does not.

**NOTE 1 - the shipped sibling names the old home (SWEEP THE SIBLINGS).** `git grep` at faadd0d:
mishmeret/skills/mishmeret-status-report/SKILL.md:9 says "each name is a field of the project's
`.claude/mishmeret.json`". Every project that pins Mishmeret here keeps `.mishmeret/config.json`; only Mishmeret's
own config is still at `.claude/mishmeret.json` (TUTORIAL.md:35). Seen if never fixed: a project's role that runs
the shipped skill reads its fields from a file it does not have. It is in mishmeret/skills/, not this commit's file;
the owner sets its turn. The own skill's lines 13 and 21 read Mishmeret's own config, which is still at
`.claude/mishmeret.json`, so they are right.

THE VERDICT: **READY TO LAND**, LOW 1 to fix before it lands or with a named cost, the operator's choice. Net lines:
+25 -16, all in the skill's text and its script. R5 search: config.py's functions at faadd0d (`git grep -n "^def "`:
root, path, load, main_clone, other_project and the rest) include none that lists every project on a machine; the
step reads each config in config.py's own order.

## The round (#368: 0d06e30, e85e3b9), read once

On 836257a, the same file alone (`git diff --stat 836257a e85e3b9`: +26 -12).
- 0d06e30: the walk under `~/work` now only finds each project, once by its `git rev-parse --git-common-dir`. Every
  tree of a project comes from `git worktree list --porcelain`, its config read in config.py's order, and trees
  holding `mishmeret/` are skipped. That is the fix as run in LOW 1.
- e85e3b9: the paragraph rewrapped, the script unchanged. No line of step 4 is wider than 120 (`awk`).
- The script, extracted from the file at e85e3b9 and run: rc 0, 17 trees. The normalizer's 2 are at eafb678, and the
  first project's 15 at 93798aa, the two girsa-copies trees among them. None is Mishmeret's. This is LOW 1's run.
- LOW 1: closed. The step says what it still does not find: a project with no tree under `~/work`.
- NOTE 1 went to the builder (#367). It landed as 2fd9014 and c235199, not read here.
- Read, not run: `check=True` on the two git calls. A tree under `~/work` that holds a pinning config but is not a
  git tree (an extracted archive) stops the script with a traceback, where 836257a listed it. None exists today.

THE ROUND'S VERDICT: **READY TO LAND**.
