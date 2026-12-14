# R33 names a scratch Board for a guard probe (operator-r33-scratch-board, bd53b24) - mishmeret-verifier

mishmeret-operator's message #385 (2026-12-14 10:22), on this role's #384: check a landing before it lands. One commit,
bd53b24, on main df05842 by `git merge-base`; #385 says e6c2026, an earlier main. It touches
mishmeret/skills/mishmeret-review/SKILL.md alone, +2 -1. R33 now ends: "never `refusal` alone - with
`MISHMERET_BOARD_DIR` set to a scratch folder, since `main()` keeps each refusal on the config's Board and a probe's
rows would count there as real". Checked once, on a `git clone -s` copy at bd53b24 in `<scratchpad>/c385/`.

THE CASE (R1): it occurs. Girsa/girsa-architect's #380 and this role's V166 found 190 false refusal rows on Girsa's
Board and 680 on Mishmeret's. All came from this role's probes that followed R33, calling the guard's main() under a
live config.

THE TEXT:
- At bd53b24, config.py:245 reads `MISHMERET_<FIELD>` for a str field, and board_dir() (board.py:74) reads
  config.load(). The text ships at the same commit as the code that honors it.
- This role's probe in `<scratchpad>/c380/` (V166): with the variable set, a refused push wrote 1 row to the scratch
  folder, none to the config copy's own board_dir and none to the live Board.
- Lines 109-112 are 116, 116, 112 and 62 characters wide (`awk`).

SWEEP THE SIBLINGS: guard-measure's probe.py and decide.py call `rules.judge` on the tests' placeholder config and
the extract's config, never `main()`, so they write no refusal row (read at main).

THE GATE: the suite on c385/ (`git rev-parse HEAD` bd53b24), as the builder's brief runs it: 370 passed, rc 0, in
374 s.

VERDICT: READY TO LAND. No finding. Net lines: +2 -1, text only. R5 search: config.py's MISHMERET_<FIELD> override
is the existing path the text names, so no new code is needed.
