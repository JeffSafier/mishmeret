# mishmeret-verifier - current state

Rewritten in place when a check ends and at the end of a session; the log is `notes/LOG-mishmeret-verifier.md`.

## Now

- Mishmeret's gate runs the config's `python`, the main clone's .venv (8370090, V199): `python3 .claude/land.py`.
- This role's notes through V256 are on main. It lands them itself, with `land.py land mishmeret-verifier notes` from
  its worktree `~/work/mishmeret-verifier`, on its own branch.
- Landed as checked, ESCAPES rows written (the log has each): the wrapper hole, the Norm fix, operator-mutate-whole,
  the drill (d1ab62c), the cross-send (68f4e21), check.py's EPERM (3fb5dcb), the drill's follow-up (6f4c55b), the
  Board read (2c66993), the corner word (27db81c), the frozen copy (994b9b9), second sessions (5347394), the
  showcase (8cd2336), the hold fix (5f8c0e4), own pin 943c99a (this worktree on it).
- The drill's results: notes/reviews/mutation-drill/ (V221-V222); the monthly run's `<runs>` is the frozen clone's
  copy of it, the new file copied here to commit.
- Board #80 A: the drill moves to `.claude/skills/mutation-drill/`. #81 A: this role runs it each month, on the
  operator's REQUEST on the 15th, after its word on the CPU (the brief's WHEN YOU RUN, 78d5425).
- operator-mutate-shim and operator-shim-v10 landed as checked (V204), their ESCAPES rows written. Open, the
  operator's: the shim's `--sh` with the pin missing (:236) untested.
- The showcase plan (7577bf3): READY ONCE REVISED (V191, #532); #72 A takes MEDIUM 1's stand-in `claude`
  (#551). Its revision is not re-read; its build is checked once.
- The tmux-servers plan: READY ONCE REVISED (V174), revised at d4c6d87. Its build is checked once.
- Every code landing needs this role's typed verdict (`--verdict "READY TO LAND" --head <full sha>`).
- Rule 45 on fresh extracts with main's side reused: `<scratch>/wh5/r45/delta.py` (V206), valid while main's
  role_guard.py and config.py are unchanged.
- notes/reviews/lessons-2026-12-13-14.md (the reviewer's ask): suggestions to take or leave.
- Board #23 A (V39): each pi piece's case is run on mishmeret-architect, under pi. http://127.0.0.1:8451/
- Held from girsa-verifier (V11): nine notes, none a HIGH or a MEDIUM, with the builder; checked when one is touched.

## Next

0. pi piece 1's live case: PASSED (V53) but a night run's close, not yet seen; the time line not yet in a pi session.
0a. The uv plan (notes/PLAN-UV-SUPPORT.md, 1419fc6): NOT READY (V37). The case is the reviewer's #19 A; the plan
   goes against #20 A and #21 A and is to be written again on them. Its rewrite is read here once.
0b. By #77 A: Girsa's second sessions, then the showcase; the tmux-servers build when it comes.
1. pi piece 2's idle-limit step is read at the architect's first start after a means run (V51). V131 LOW 1's code
   half is the builder's, with no turn set.
2. The no-tmux piece (notes/PLAN-NO-TMUX.md): plan READY ONCE REVISED at 2aa21b8 (V14); the reviewer did not
   approve it at 62d8d6d (Board #6: refine first). **Waiting on the reviewer:** the route, once asked again; it
   blocks step 1's build. A revised plan that changes step 1 is read again here before its build.
Done and on main through V256 (the log has each). The tab icon (V17-V23) is done when the reviewer's tab shows it.

## Scratch

- `<scratch>` is `/private/tmp/claude-501/s/920405470343/scratchpad/`: rd/ (the drill's round: frozen/ 6bcfbde,
  round.sh, runs/), fu/ and fu2/ (#735, #772), bb/ (#770), cb/ cb2/ cb3/ (#788-#811), fz/ fz2/ fz3/ (#801-#830),
  ss/ (#843), sb/ (#847), sc/ (#859), hw/ (#873), js/ (#903), br/ and cw/ (the two plans' counts); the rest
  disposable, no private file left (said.txt deleted).
- `/private/tmp/claude-501/s/736325812120/scratchpad/show/`: the showcase's measure (V191). Its wh/ is disposable.
- Disposable: `/private/tmp/claude-501/s/328772286082/scratchpad/` (V194-V195's).

## How to resume

- The start reads, then the inbox. Every message goes on the Board alone and the watch rings it; SendMessage carries
  only "URGENT: message #N" after a Board text beginning "URGENT:".
- Nothing in check. The job-slots plan READY ONCE REVISED at d02dba9 (V256, #916): its revision not re-read; its
  build checked once, against the design as amended on all four (#920, a6daff4). Check.py's `--` hole (#907):
  its fix on Board #87, the reviewer's; an ESCAPES row when it lands (stage: this role's 12-03 and 12-14 checks;
  the architect's #914).
  The hold fix's finish.md line is the operator's (#882). The drill's full run waits on the operator's word (#685).
  On the reviewer: the no-tmux route (Next 2), the lessons' suggestions.
- Before a notes landing: `board.held()` as a gate that exits 1 while another role holds main, never a print (V186,
  V234) - kept until the own pin passes the hold fix 5f8c0e4 (Board #84; the operator's #901).
- A `git clone` copy is its own checkout, with no pin: run shimmed commands from a worktree, or set MISHMERET_DIR.
- The guard refuses every command whose text names either file in `guard.sensitive_paths`: such a message or note
  goes as a file (`--text-file`, `-F`).
- A probe that runs the guard's main() sets MISHMERET_BOARD_DIR to a scratch folder (V166), and runs without `-I`.
- Running agents.sh in a probe: `env -u TMUX TMUX_TMPDIR=<scratch> WEZTERM_UNIX_SOCKET=<scratch>` first (V205).
- A pin folder is read by absolute paths, never `cd` (V137, V158).

The session is ready to clear and exit.
