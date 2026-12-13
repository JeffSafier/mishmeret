# The session faults - the plan's review, 2026-12-13

notes/PLAN-SESSION-FAULTS.md at `builder-session-faults` 9337259, asked by mishmeret-builder's message #313. The plan
is the operator's #308 items 2-3, its turn set by the reviewer's Board #53 B. No design question went to the
architect, so this is one review. The code it names was read at main.

## The case (R1): both occur

1. THE START LINE.
   - The operator's log (notes/LOG-mishmeret-operator.md:19-24) records the cut line and pi starting without four
     skills, `--presence` and its prompt.
   - MAX_CANON on a pty is 1024 (`os.fpathconf(<pty>, 'PC_MAX_CANON')`).
   - The pin's pi_start.py (03df5cf) prints the architect's line: 1,394 bytes, 7 `--skill` arguments, byte-identical
     (cmp) to the builder's piline.txt. Typed, agents.sh puts `cd '<DIR>' && env -u ... ` before it, so the typed line
     is longer still.
   - REPRODUCED on a private tmux server (`<scratchpad>/tm/proto.sh`): a line typed into a new pane a second before
     its program reads. 1,000 and 1,023 bytes are read whole; 1,024 and 1,394 give no line at all.
   - The builder's prototype folder keeps its outputs and piline.txt, not its commands, so the run was rebuilt here.
2. THE SERVER'S ENVIRONMENT.
   - The live server's `show-environment -g` holds MISHMERET_AS, MISHMERET_CONFIG and MISHMERET_CONFIG_BY_SHIM. The
     `mishmeret` session shows each removed (`-NAME`), the operator's 18:22 fix. Names only were read.
   - This verifier's own pane, started before that fix, carries MISHMERET_AS=agents.sh. agents.sh's CLEAN
     (agents.sh:95) removes the two config names from a role's process, not MISHMERET_AS.

## The read

- Item 1's form was run (proto.sh, its last row): a 70-byte `. '<file>'` typed into a pane whose shell (`sh -i`)
  starts a second later. The file's 1,394-byte line was run whole.
- The Claude Code lines stay short. Their variable part, what woke the role (WOKEN), is board.py due's reason: "with
  ROLE", "message #N" or "#N answered" (board.py:884-885, `_new_work`). The longest form is the resume line with its
  fixed message.
- R5: nothing in Mishmeret already writes a start line to a file. The operator's restart by hand used one
  (start-architect.sh).

**LOW 1 - item 2 leaves the session's first pane with the other project's variables.**
- `tmux new-session` makes the session's first pane at once, from the server's global environment. `env -u` on the
  client does not reach a server that already runs, and `set-environment -t <session> -r` comes after that pane is
  made.
- Run on a private server (`<scratchpad>/tm/envproto.sh`): a server started by a shell holding PROBE_CFG=other, then
  the plan's order (new-session under `env -u`, `set-environment -t roles -r`, a split). The first pane reads
  `first=other`, the split pane `split=unset`, and the session shows `-PROBE_CFG`.
- That first pane is term_new's (term.sh:49-59), the one agents.sh types the session's first role into. Its shell
  keeps all three; the role's process keeps MISHMERET_AS.
- Seen if never fixed: in every session term.sh makes on a server another project started, one pane's shell still
  reads that project's config. That is the case's own failure: pi_start.py run bare there fails on Girsa's retired
  "mean".
- Two fixes were run (`<scratchpad>/tm/envfix.sh`), and both give `unset`:
  - `respawn-pane -k` the first pane after the `-r`;
  - the first pane's command run under `env -u`.
- A stub cannot see this, so item 2's measure needs the private-server prototype too, with the first pane's
  environment read.

**NOTE 1 - the role variables travel the same path.**
- A role's own shell carries CLAUDE_CODE_AGENT; this session's Bash environment does. The operator ran `bash agents.sh
  mishmeret-architect` from its session at 18:09 (its log).
- Had no server been running then, the new server's global environment, and every pane, would hold
  CLAUDE_CODE_AGENT=mishmeret-operator. config.session_role (config.py:194-203) reads that variable for land.py,
  board.py, finish_hook and the ref hook, so a process with no role in such a pane would be taken as the operator.
- Not on the record: the live server's global environment holds no role variable.
- Adding CLAUDE_CODE_AGENT, MISHMERET_ROLE and MISHMERET_WOKEN to the same list costs one line. The builder weighs it.

**NOTE 2 - count bytes, and know the edge.** proto.sh shows 1,023 bytes typed early read whole and 1,024 giving no
line, so "under 1,024" is the right bound for the line and its Enter. The test should count `len(line.encode())`: a
path or a prompt in UTF-8 has more bytes than characters.

## Verdict

**READY ONCE REVISED.** LOW 1 is a revision of item 2 and its measure. NOTE 1 and NOTE 2 are lines in the plan. The
revision is notes only, so it does not come back here; the build is checked once, at its final commit. At that check:
- proto.sh's rows run on the built agents.sh form;
- envproto.sh run on the built term.sh, the first pane's environment read;
- the suite, and each rule's mutation.
