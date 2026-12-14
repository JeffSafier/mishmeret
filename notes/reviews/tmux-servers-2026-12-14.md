# The tmux-servers plan (builder-tmux-servers, 522adae) - mishmeret-verifier

mishmeret-builder's messages #427 and #436 (2026-12-14): review notes/PLAN-TMUX-SERVERS.md at 522adae4a157, a tmux
server per project, with #424 and #426 joined. `git merge-base main 522adae4a157` gives 33845cb. Its mishmeret/ is
3271287's, the commit the plan cites (`git diff --stat` empty). Code was read at 33845cb, never in the builder's
worktree (R46).

The own read was written at 16:49 (`date`), before mishmeret-architect's answers were read (R3). The answers: #438
(Q1-Q3) and #444 (Q4-Q5), notes/design/tmux-servers-2026-12-14.md at 35afe4e and c27b1f0. They are folded in below,
each marked.

VERDICT: READY ONCE REVISED.

## The case (R1): it occurs, each item re-run on the record

1. 15 end rows at 2026-12-14T16:07:14, reason "other": Mishmeret's builder, verifier and operator, and the first
   project's 12 (both Boards).
2. 4e7f251's strip: read where the plan cites it, not re-run. The architect adds that the first project's watch
   started the shared server at 16:07:14 (#438).
3. Through role_guard.py's main() at main, as mishmeret-builder in its worktree, the live config, refusals on a
   scratch Board:
   - rc 0: `tmux kill-session -t girsa`, `tmux -L girsa kill-server`, and `tmux -S /private/tmp/tmux-501/default
     kill-server`.
   - rc 2, [tmux-live]: `-t mishmeret` and `tmux -L default kill-server`.
4. The builder's and the verifier's end rows at 16:07:14 have no `said`, so board.ended gives "left". The
   architect's 15:17:28 end has `said` "exit". The next starts are fresh: the builder at 16:13:13 (woken by #424) and
   the verifier at 16:14:15 (with it).
5. The first project's next.log: at 16:07:14 girsa-operator was "started in %0" and girsa-builder "%1"; at 16:08:15
   girsa-verifier "%2". Its Board holds those three starts, then `resume` rows from 16:09:46. The panes' layout is
   #426's account, not re-run.

The prototype, run again on a private TMUX_TMPDIR (tmux 3.8):
- each `-L` server's first pane is %0;
- from proja's `$TMUX`, `-L projb list-sessions` lists projb's session;
- `env -i` finds proja by `-L`, rc 0;
- both sockets sit in `tmux-501/`;
- after proja's kill, projb still lists its session.

Item 2's "term.sh holds every tmux call": `git grep -w tmux` in mishmeret/ and .claude/ code outside term.sh, at main,
finds config keys, messages and the guard's rules, and no call. tests/test_term.py:253 holds the scripts to it.

Item 5's readers:
- board.ended (board.py:666) gives "left", "gone", "not-started" or None, as the plan says; GONE_AFTER is 60 s.
- Mishmeret's Board has 74 end rows, 39 with `said`.

## Findings

- WITH THE ARCHITECT (#438, #444): take conditions 1-14 whole.
  - At 522adae the plan has conditions 9 and 10 without 9's alert. It lacks 1-8 (the socket's name; the live folder
    and "its own folder" by realpath; `-L` and `-S`; the named-session exemption for the bare form only), and 11-14.
  - Item 7 goes out (Q5): pane_for_role already splits and tags a missing pane (agents.sh:196-203, read here). Item
    7 would be a second path for that one job (DON'T REINVENT THE WHEEL).
  - Folded and probed: through main() at main, `env -u TMUX TMUX_TMPDIR=/tmp tmux kill-server`, `tmux -L default
    kill-session -t girsa`, `env -u TMUX tmux kill-session -t girsa` and `TMUX= tmux kill-session -t girsa` each give
    rc 0, as #438 says.
- LOW 1 (own read; the same as condition 9's alert): item 6 tells next.log alone that the roles' session is not
  running. While the session is down, no role runs to read it, and the reviewer sees roles not starting with no reason
  where they look (THE FIELD NOBODY RENDERS). agents-lib.sh's `alert`, the night run's notify, is the existing way to
  tell the reviewer (R5). How often the watch finds no session today cannot be counted: pane_for_role makes it without
  a line in next.log.
- NOTE 1: item 4 and V173's HIGH 1 (Board #64). TMUX_KILL takes TMUX_PREFIX, and a quoted word after a wrapper hides
  the tmux from it: `env "X=1" tmux kill-server` gives rc 0 at main. Whichever lands second runs the other's forms in
  its tests and its rule 45.
- NOTE 2: item 5 and the session addresses (#422, Board #61 A). board.ended(role) reads the role's last row. The
  first project runs four sessions of girsa-builder and of girsa-verifier, whose rows share the role's name until #422
  moves them to addresses. Its `--resume` would read whichever instance ended last. The plan should say which reader
  item 5 uses once #422 lands, and the order of the two pieces.
- NOTE 3 (own read; inside conditions 4-5): item 4's tests take the live folder in both spellings,
  `/tmp/tmux-<uid>/...` and `/private/tmp/tmux-<uid>/...` (macOS's /tmp is a link), and a `$TMUX_TMPDIR` one.
- NIT 1: item 3's `env -u TMUX command tmux has-session`. env runs tmux itself, past the shell function, so `command`
  here is the external /usr/bin/command, which macOS has and not every system does. `env -u TMUX tmux ...` is enough.

Open in the design and not this review's: #438's last line (the `[wezterm-live]` refusal of `bash agents.sh ROLE` in
a tmux project; `respawn-pane -k` on any target), and #432 (the push-and-pin skill's retired values).
