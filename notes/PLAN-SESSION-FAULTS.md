# Plan: a pi role's start line cut at 1,024 bytes, and every pane carrying another project's config

The operator's #308 items 2-3, on the reviewer's Board #51 B ("With A12"); their turn moved by the reviewer's Board #53
B (2026-12-13): a small piece of its own, after the fresh-clone lockout, before A12. Item 1 of #308 (a subshell hides a
write) stays in the A12 plan. No design question for mishmeret-architect: the choices below are the operator's own
fix ideas, weighed here; the plan goes to mishmeret-verifier.

## The case

1. THE START LINE (#308 item 2). agents.sh types a pi role's start line into a new pane (pi_line, term_send) before
   zsh's line editor is up. The pane's terminal is then in canonical mode, and macOS keeps MAX_CANON bytes of a line
   (`getconf MAX_CANON /dev/tty`: 1024). Seen 2026-12-13 18:09 by the operator: `bash agents.sh mishmeret-architect`
   made pane %13, whose scrollback holds the line cut at exactly 1,024 characters, mid-path; pi started without four
   skills, `--presence` and its opening prompt, and said "skill path does not exist".
   - MEASURED: the architect's line from pi_start.py at the pin 03df5cf is 1,394 bytes, 7 `--skill` arguments. It
     grows with each skill: every pi role is at risk, Girsa's too.
   - REPRODUCED on a private tmux server (`tmux -S <scratch socket>`, never the live one): a pane whose program reads
     one line after a second's sleep; a 1,000-byte line typed then gives 1,000 bytes read; a 1,394-byte line gives no
     line at all - once the buffer is full, the rest, the Enter with it, is dropped.
2. THE SERVER'S ENVIRONMENT (#308 item 3; term.sh:56, `tmux new-session`). tmux takes the environment of the shell
   that starts its server as its global one. Girsa's agents.sh started the one server both projects use, so
   `tmux show-environment -g` held Girsa's MISHMERET_CONFIG, MISHMERET_CONFIG_BY_SHIM (its config's path) and
   MISHMERET_AS=agents.sh, and every pane inherited them, Mishmeret's too. Hooks and the Board are unharmed (the shim
   replaces a value a shim set); a script run bare from a pane reads the other project's config (pi_start.py run by
   hand failed on Girsa's retired "mean"). The operator removed them from the mishmeret session (`tmux
   set-environment -t mishmeret -r`, the reviewer's yes, 18:22).

## What changes

1. THE START LINE FROM A FILE: agents.sh writes pi_start.py's line to `<state_dir>/start-<role>.sh` and types
   `. '<that file>'` - a short line, read by the same shell as today, so its `cd` and the pane's shell stay as they
   are. Weighed against waiting for the shell's prompt: a prompt has no fixed form to wait for (zsh's, a user's
   theme), and a wait is a time limit's guess; the file holds the line whatever its length. A Claude Code role's
   start and resume lines stay typed whole: each is under 1,024 bytes, held so by a test (below).
2. THE SERVER STARTED CLEAN: term.sh's `tmux new-session` runs under `env -u MISHMERET_CONFIG -u
   MISHMERET_CONFIG_BY_SHIM -u MISHMERET_AS`, and after it makes the roles' session, `tmux set-environment -t <session>
   -r` each of the three, so a server another project's older code started holds none of them for this session's
   panes. WezTerm: its mux server's environment is not measured; named.

## Not in this piece

- Girsa's own agents.sh: fixed there only when its operator moves its pin.
- A ring typed into a Claude Code pane (raw mode, no line limit) is unchanged.
- WezTerm's environment (above); Linux's MAX_CANON (4,096 on Linux, not run).

## Measure

- tests/test_sessions.py, the stubs first on PATH (never the live tmux): a pi role's start types `. '<file>'`, the
  file holds pi_start.py's line whole, and the typed line is under 1,024 bytes; every line agents.sh types into a
  shell for a Claude Code role, its longest form (resume with its message), under 1,024 bytes.
- tests/test_term.py: new-session's environment lacks the three; set-environment -r is called for each.
- Each rule shown red with it taken out (notes/session-faults/mutations.json). The prototype re-run with the fix:
  the short line typed early arrives whole.

## Files

- mishmeret/agents.sh, mishmeret/term.sh
- tests/test_sessions.py, tests/test_term.py
- docs/REFERENCE.md (the terminal)
- notes/session-faults/mutations.json, notes/PLAN-SESSION-FAULTS.md, notes/LOG.md, notes/STATE-mishmeret-builder.md
