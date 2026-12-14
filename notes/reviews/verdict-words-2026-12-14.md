# A verdict is sent typed (operator-verdict-words, 34a51ec) - mishmeret-verifier

mishmeret-operator's #483: one commit on main 3297dfd. The shipped review skill's R54 and this role's brief say a
verdict goes with `board.py send ... --verdict WORD --head SHA`. The build's verdict becomes READY TO LAND or NOT YET,
in place of VERIFIED and LANDED-READY. It is this role's brief, and the operator's lane. The check runs on a clone at
34a51ece0941 (c483).

VERDICT: READY TO LAND at 34a51ece0941, landed after the own pin carries c952da3 (LOW 1); NIT 1 and NIT 2.

## LOW 1: the live Board does not take `--verdict` yet

This verdict's own typed send, through the live shim (`python3 .claude/board/board.py send ... --verdict 'READY TO
LAND' --head <40 hex>`), exited 2: "unrecognized arguments: --verdict ... --head ...". The shim runs the pinned
board.py, and main's tracked config pins b330abc, which has no such option. The operator's log (3297dfd) says
"PINNED c952da3050fc...", and `.pins/c952da3050fc` exists in the main clone, but main's config does not name it. If
34a51ec lands before the own pin's move, every verdict sent as the brief says fails, and the verifier must send it
plain. So the order: the pin move to c952da3 (or later) lands first, then this. The verdict here went plain, for that
reason.

## Checked against the code on main

- The words: board.py's VERDICTS (mishmeret/board.py:980) are READY, READY ONCE REVISED, NOT READY, READY TO LAND and
  NOT YET, and LANDS (:981) is READY TO LAND. These are the brief's and R54's, each in its place.
- The head: send refuses a head that is not a full sha (:962). On a scratch Board with 34a51ec's board.py and the live
  config, `send --role mishmeret-verifier --to mishmeret-operator --verdict 'READY TO LAND' --head <40 hex>` wrote one
  row with role, to, verdict and head. The same with `--head 34a51ec` exited 2, "--head is the full sha".
- The reader: land.py's verdict_refusal (:517) takes READY TO LAND rows from `land.verifier` to the landing role, and
  matches their head by `git patch-id --verbatim`. A verdict to another project's role is refused (board.py), so a
  typed verdict is this project's alone, which the brief leaves unsaid and need not say.
- No VERIFIED, LANDED-READY or READY TO BUILD is left in the brief or the skill (a search of both).
- tests/test_shipped_skills.py, test_readme_counts.py and test_own_project.py: 23 passed, rc 0. The warning "re-read the
  shipped skill mishmeret-review" no longer shows. The brief is 5,865 bytes.

## NIT 1: when land.verdict is on

The brief says "Only READY TO LAND for that head lets code land, once the pin's land.verdict is on". land.py reads
`land.verdict` with a default of true (land.py:83), and Mishmeret's config does not set it. So the check is live from
the pin that carries c952da3, not from a later switch (LOW 1 has the pin). The words could read: "from the pin that carries it (land.verdict, on unless the config turns it
off)".

## NIT 2: which message carries the type

The brief sends the verdict to the builder and a copy to mishmeret-operator. land.py reads only a row whose `to` is the
landing role. The paragraph could say the verdict to the landing role is typed and the copy goes plain. R54 says "a
build"; the brief adds "or a check before a landing", which the skill could carry too, for the operator's own pieces.
