#!/usr/bin/env python3
"""What each role reads at start, in bytes - a report, not a hook (Board #63 A, 2026-10-20: the architect's plan,
design-study/START-READING-ARCHITECT.md, section 6: "the operator's measurement kept as a tool and run after each
step").

    venv/bin/python .claude/hooks/start_reading_report.py            one line per role
    venv/bin/python .claude/hooks/start_reading_report.py --check    exit 1 on a faulty START READS line

Each role's brief (the config's `start_reads.briefs`, a glob; in Girsa .claude/roles/girsa-*.md) names what it reads
at every start on ONE line:

    START READS: START_HERE.md, LESSONS.md, WRITING.md, design-study/STATE-girsa-<role>.md

paths from the repository's root; a `*` names the newest file it matches (a builder's handover). Added to each role:
what Claude Code loads into every session by itself (the two CLAUDE.md files and the memory index). A log is never on
the line - a status file is read on demand, by item id, never at start (the plan's step 1). A brief without the line
has not moved yet and is reported so.

The brief handed back at a compaction (board_hook.py; notes/PLAN-BRIEF-HOOK.md) is found and fitted here, by the same
glob: `brief_of`, `handed_back`, each runner's cap in BRIEF_CAPS. A brief over Claude Code's cap with no owner's mark
that fits is reported, so its owner sees the hook hands back only its first lines.
"""
import glob
import os
import re
import sys

import config  # noqa: E402  (the project's config: mishmeret/config.py)

REPO = config.root()
TOKEN_BYTES = 3.6   # a rough rate for English prose; other alphabets run higher
BRIEFS = config.load()["start_reads"]["briefs"]           # the project's briefs, a glob from the root
LOGS = tuple(config.load()["start_reads"]["logs"])        # the project's logs, by file name: never on the line
LINE = re.compile(r"^START READS:\s*(.+)$", re.M)
# THE BRIEF HANDED BACK AT A COMPACTION (notes/PLAN-BRIEF-HOOK.md; mishmeret-architect's conditions 1, 6-10): each
# runner's cap on one hook's context, in characters, in this one place. Claude Code 2.1.349 records 10,000 whole and
# cuts from 10,001 to a 2 KB preview and a path (notes/brief-hook/measure_cut.py - run again for a release that may move
# it); its cap leaves a margin. pi cuts none (its test hands back about 58,000).
BRIEF_CAPS = {"claude": 9_500, "pi": None}
KEPT = "<!-- the part handed back after a compaction ends here -->"     # a line of its own, the owner's mark


def auto_loaded(repo, home=os.path.expanduser("~")):
    """[(name, path)] - what Claude Code puts into every session in this repository before its first message."""
    memory = os.path.join(config.transcripts(config.main_clone(repo)), "memory", "MEMORY.md")
    return [("CLAUDE.md", os.path.join(repo, "CLAUDE.md")), ("~/.claude/CLAUDE.md", os.path.join(home, ".claude",
            "CLAUDE.md")), ("the memory index", memory)]


def resolve(repo, name):
    """The file a START READS entry names (a `*` the newest match), or None."""
    if "*" in name:
        found = sorted(glob.glob(os.path.join(repo, name)), key=os.path.getmtime)
        return found[-1] if found else None
    path = os.path.join(repo, name)
    return path if os.path.isfile(path) else None


def brief_of(role, repo=REPO):
    """The role's brief: of the files the config's glob finds, the one named the role or ending `-<role>` (a second
    session's `agent_type` is its role); None for none or two."""
    found = [p for p in glob.glob(os.path.join(repo, BRIEFS))
             if os.path.basename(p)[:-3] == role or os.path.basename(p)[:-3].endswith("-" + role)]
    return found[0] if len(found) == 1 else None


def _heading(rel, lines, n=None):
    if n is None:
        return f"Your brief, {rel}, handed back whole after the compaction:\n\n"
    return (f"Your brief's first part, {rel}, lines 1-{n} of {len(lines)}, handed back after the compaction; read the "
            f"rest of it now, from line {n + 1}:\n\n")


def _fit(rel, lines, cap):
    """(how, n): the brief whole ("whole", all its lines), its owner's kept part ("marked", the lines before KEPT), or
    its first whole lines ("first") - each with its heading within `cap` characters (None: no cap)."""
    if cap is None or len(_heading(rel, lines)) + len("".join(lines)) <= cap:
        return "whole", len(lines)
    marks = [i for i, line in enumerate(lines) if line.strip() == KEPT]
    if marks and len(_heading(rel, lines, marks[0])) + len("".join(lines[:marks[0]])) <= cap:
        return "marked", marks[0]
    n, size = 0, 0
    while n < len(lines) and len(_heading(rel, lines, n + 1)) + size + len(lines[n]) <= cap:
        size += len(lines[n])
        n += 1
    return "first", n


def _lines(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read().splitlines(keepends=True)


def handed_back(role, runner=None, repo=REPO):
    """What the compaction hook hands the role: its brief whole within the runner's cap ("pi <version>" is pi's, else
    Claude Code's), else its kept part or its first whole lines under a heading that says so - never "whole" for a
    part, never a text the runner cuts; a line when no one brief is found."""
    path = brief_of(role, repo)
    if path is None:
        return f"No brief handed back after the compaction: {BRIEFS} names no one file for {role}."
    rel, lines = os.path.relpath(path, repo), _lines(path)
    how, n = _fit(rel, lines, BRIEF_CAPS["pi" if str(runner or "").startswith("pi ") else "claude"])
    return _heading(rel, lines, None if how == "whole" else n) + "".join(lines[:n])


def report(repo=REPO, home=os.path.expanduser("~")):
    """(lines, faults): one line per role; each fault a sentence naming the brief and the entry."""
    lines, faults = [], []
    auto = sum(os.path.getsize(p) for _, p in auto_loaded(repo, home) if os.path.isfile(p))
    lines += [f"(not counted - {name} not found at {p})" for name, p in auto_loaded(repo, home) if not os.path.isfile(p)]
    for brief in sorted(glob.glob(os.path.join(repo, BRIEFS))):
        role = os.path.basename(brief)[:-3]
        rel, cap = os.path.relpath(brief, repo), BRIEF_CAPS["claude"]
        if _fit(rel, _lines(brief), cap)[0] == "first":      # condition 9: the owner sees it
            lines.append(f"{role}: {len(''.join(_lines(brief))):,} characters, over the hook's {cap:,}: mark the part "
                         f"handed back after a compaction ({KEPT}), or shorten it")
        found = LINE.findall(open(brief, encoding="utf-8").read())
        if not found:
            lines.append(f"{role:20} not moved yet (no START READS line in its brief)")
            continue
        if len(found) > 1:
            faults.append(f"{role}: {len(found)} START READS lines - one only")
        total, parts = auto + os.path.getsize(brief), []
        for name in (n.strip() for n in found[0].split(",") if n.strip()):
            if os.path.basename(name) in LOGS:
                faults.append(f"{role}: {name} is a log - read it on demand, by item id, never at start")
            path = resolve(repo, name)
            if path is None:
                faults.append(f"{role}: {name} names no file")
                continue
            size = os.path.getsize(path)
            total += size
            parts.append(f"{name} {size / 1000:.1f}")
        lines.append(f"{role:20} {total / 1000:5.0f} KB (~{total / TOKEN_BYTES / 1000:.0f}k tokens): automatic "
                     f"{auto / 1000:.1f}, brief {os.path.getsize(brief) / 1000:.1f}, " + ", ".join(parts))
    return lines, faults


def main(argv):
    lines, faults = report()
    print("\n".join(lines + ["FAULT " + f for f in faults]))
    return 1 if ("--check" in argv and faults) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
