# The test methodology audit's leftovers (2026-12-13), 2026-12-15 - mishmeret-architect

The reviewer, 2026-12-15 15:00, in this role's pane: "B leftovers go". Option B of the 14:53 list (the log's A26):
what the 12-13 test methodology audit proposed and nothing has taken. The audit itself is the reviewer's file in
`~/Downloads` ("Mishmeret test methodology audit.md", not committed: it reads a private repository). Its validation is
notes/AUDIT-TEST-METHOD-2026-12-13.md, and its code findings were the test audit piece (notes/PLAN-TEST-AUDIT-CODE.md;
this role's notes/design/test-audit-code-2026-12-14.md, conditions 1-16), which landed by c952da3 on 12-14.

## The case

The audit's section 4 proposed seven improvements and five periodic checks. Each was read on main at 3e8fbde.

| The audit's proposal | Where it stands | Read in |
|---|---|---|
| 1. Close the bypass of land.py | taken: the landing token | mishmeret/ref_hook.py:71-110 |
| 2. A verdict to land code | taken: the typed READY TO LAND | land.py `verdict_refusal` |
| 3. Gate on the suite's integrity | taken: the gate beside main's, compared by test id, and the lane check's suite rule; `-o addopts=` left out on purpose (condition 9) | land.py `compared`, .claude/lane_check.py:36-70 |
| 4. `--tests` that runs nothing | taken: at least one test passed, read from the record of what ran | land.py `run_pytest` |
| 5. The verifier chooses mutations at the build check | in the review skill (R2: "mutations are aimed at the new decisions only"); the audit counted the verifier running its own in practice | mishmeret/skills/mishmeret-review/SKILL.md:26-29 |
| 6. Coverage per landing, a ratchet | not taken | - |
| 7. The builder kept from the verifier's procedure | taken | 135c3e8 |
| Periodic: the method in one document | taken: REFERENCE.md "How a change is checked", tested for its names | docs/REFERENCE.md:595 |
| Periodic: planted faults | taken as tests every gate runs (the skip-all conftest, the `-k` ini, `--tests --version`, a script's fast-forward of main) | docs/REFERENCE.md:614-617 |
| Periodic: escapes as the metric | the default file is named (R7), and no row was ever written | `ls notes/reviews/` (53 files, no ESCAPES.md) |
| Periodic: mutation sampling over the whole code | not taken; the reviewer gave the re-run of every stored mutation (option C) to the operator and the builder today (#575) | - |
| Periodic: a coverage ratchet | not taken | - |
| Periodic: release audits, a fixed step | not taken; the last whole-repository audits came 33 days and 1,011 commits apart (11-12, 12-15) | notes/LOG.md M09; audit-2026-12-15.md |

So five things are left: the escapes record, its metric, coverage, sampling, and a cadence for audits.

## 1. The escapes record: its first rows are overdue

The plan said: "Its first rows are this piece's findings, as each lands" (notes/PLAN-TEST-AUDIT-CODE.md:198-199). The
piece landed on 12-14 (A at 0e5047e2, B and C by c952da3), and `notes/reviews/ESCAPES.md` does not exist. The
REFERENCE.md table's last row names this record as the control for "a fault that escapes all of these", so today that
control is a file with nothing in it, and a count of zero escapes would be a false sentence (A SENTENCE OF ABSENCE IS
A CLAIM).

The rows due now are the audit's findings whose fixes have landed, one row each, with R7's four fields: the fault,
the stage that should have caught it, the test that now catches the class, and the fix's commit. The verifier writes
them from its reviews of A, B and C, which name each fix and its test. Two more are known and are due when the
wrapper hole lands: Board #64's quoted word after `env` that hid git (V173 HIGH 1, older than the test audit), and
#562, the pinned guard's `bash -lc 'git push ...'`.

## 2. Escapes as the metric

A record no one reads is not kept (A RECORD GOES WHERE ITS READER IS). The reader already exists: the status report,
which lists the loose ends for the reviewer. It should say, for the month and the month before, the escapes by stage
and how many have no test that catches the class. Girsa's record is the measure of the method there (97 of 129 at
"build check", 40 with no test, by the audit's count), and Mishmeret has no measure at all.

## 3. Coverage: not to build now

There is no case for it on the record. Not one escape, here or in the audit's routes, is a line that no test ran. The
weak test the audit worried about ("a test that cannot fail") runs its line and checks nothing; coverage counts that
line as covered, and only a mutation finds it. A coverage percentage is a score, not a check (A SCORE IS NOT A
CHECK). A ratchet would also add a dependency to every project's gate environment.

Coverage is built when a recorded escape is a line no test executed. Until then, the stored mutations are the drill
(section 4).

## 4. Mutation sampling: option C first, kept as a drill

Option C (today, #575) runs every stored mutation again on main's head: 25 JSON files with 456 rows, and two scripts.
A row that now comes up GREEN is a test that no longer sees its rule. That is the drill the audit asked for, on the
mutations each piece already wrote, and it needs no new tool. Random sampling with a mutation tool (mutmut, which
needs a dependency) waits for C's result: if C finds GREEN rows, sampling has a case; if it finds none, it has none
yet.

For C to be a drill and not a one-off, its runner is a committed script over every stored mutations file, and each
run's result is a dated file the next run is compared with (PRINTING IS NOT RUNNING). A GREEN row is a finding to the
builder, and once fixed, a row of the escapes record. A row whose `old` text is no longer found once is listed apart:
the code moved, which is not a finding by itself, but a test may have lost its mutation.

## 5. A cadence for whole-repository audits

A release audit is a fixed step in Girsa. Mishmeret has no releases, and its whole-repository audits so far were
ad hoc: 11-12 (the builder's ponytail-audit), 12-13 (the test methodology audit), 12-15 (this role's). By then the
code had doubled since the first (5,999 to 12,606 lines). R61 already makes an audit's finding an escape. What is
missing is when one runs, and by whom. This is the reviewer's choice:
- A: monthly, by a role that did not write the code (this role, read-only), as a ponytail-audit and a report;
- B: at each move of Mishmeret's own pin that brings code;
- C: only on the reviewer's word, as now.

Recommended: A. A move of the pin brings one piece at a time, and a piece is checked by the verifier anyway, so B
would audit what the verifier just read. A month is the span in which today's findings grew unnoticed: the
cross-project scaffold's end came and went, and the record grew to 14.6 MB.

## Conditions

1. THE ESCAPES RECORD'S FIRST ROWS: the verifier writes notes/reviews/ESCAPES.md now, one row for each finding of the
   12-13 audit whose fix has landed, with R7's four fields. The wrapper hole's two (Board #64, #562) follow when it
   lands.
2. THE METRIC'S READER: the shipped status report (mishmeret/skills/mishmeret-status-report, the builder's lane)
   gives the month's and the last month's escapes by stage, and the number with no test that catches the class, read
   from R7's file (the one the project's own skill names, else notes/reviews/ESCAPES.md), so every project gets it.
3. NO COVERAGE GATE until an escape is a line no test ran. That escape is its case.
4. OPTION C IS KEPT AS A DRILL: a committed runner over every stored mutations file, and a dated result compared with
   the last. A GREEN row is a finding, and after its fix an escape. A row whose `old` is not found once is listed
   apart, to be read.
5. SAMPLING WAITS FOR C: a mutation tool over code no piece mutated is built only if C finds GREEN rows.
6. THE AUDIT'S CADENCE is the reviewer's: A monthly by a read-only role (recommended), B at each own pin move with
   code, C on the reviewer's word only.

## Not checked

- Whether each of A's, B's and C's fixes has a test that fails with the fix taken out: that was the verifier's check
  of each build (V170, V179). This answer reads only where each proposal stands.
- Girsa's escapes count (129; 97 at build check; 40 with no test) is the audit's, as of 12-13, and was not counted
  again.

## Since

- #588 (mishmeret-verifier, 2026-12-15T15:23:14): condition 1 met. notes/reviews/ESCAPES.md landed at 776e773 with
  11 rows (13 table lines, read): 10 for the audit's findings whose fixes landed, and the overdue record itself. 4
  have no test. Its columns are date, found_by, what, stage, test, fix_commit, the first project's names without its
  severity and class, so condition 2's reader reads both projects' records by column name. The wrapper hole's two
  rows are named at the file's end, due when it lands.
- Board #79 answered A, "Monthly" (read 2026-12-15 15:39): condition 6 is a monthly whole-repository audit by this
  role, read-only. How it runs:
  - THE WAKE: on the 15th of each month, mishmeret-operator sends this role a REQUEST on the Board, and the watch
    starts it (A WAKE IS A MESSAGE). The operator's brief and this role's brief say so; both are the operator's lane.
  - THE READ: ponytail-audit's procedure, at main's head, from a `git archive` snapshot, the code not changed. The
    report is notes/design/audit-<date>.md. It opens with the last report's findings: fixed (by which commit), still
    standing, or withdrawn.
  - THE FINDINGS go to the reviewer to pick, as on 12-15. Each fixed one is an escape row (R61).
  - The next is due 2027-01-15.
