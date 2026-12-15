"""THE MUTATION DRILL (notes/PLAN-MUTATION-DRILL.md; notes/design/mutation-drill-2026-12-15.md, conditions 1-8): every
stored mutation run again on one head of main, its result kept and compared with the last. A row now GREEN is a test
that no longer sees its rule - a finding.

    python3 -I drill.py FROZEN RUNS SCRATCH [--workers N] [--only FILE ...]

FROZEN is a copy of main's head that no one edits (`git clone -s <main clone> <scratch>/frozen`: it has a HEAD, and
no session works in it). Each JSON file's rows go through FROZEN's .claude/skills/guard-measure/mutate.py `run()`,
unchanged (the operator's #610), with the manifest's selection for the row's target - FROZEN's
notes/mutation-drill/manifest.json - and each selection run once unmutated first. A row whose `old` is not found
exactly once in its target is listed apart, not run; so is one the manifest marks not run here, and one whose
selection fails unmutated. A script entry runs as it is, with FROZEN as its TREE. Re-pointed and retired rows
(condition 6) are FROZEN's notes/mutation-drill/overrides.json: {file: {row name: {"old", "new"} or {"retired": why}}}.

Writes RUNS/<date>-<main's short sha>.json and prints the counts, each GREEN by file and row, then what changed since
the newest earlier result in RUNS. Run it under a Python with pytest (the config's), after the CPU check."""
import argparse
import concurrent.futures
import datetime
import glob
import json
import os
import re
import subprocess
import sys


def load_run(frozen):
    sys.path.insert(0, os.path.join(frozen, ".claude", "skills", "guard-measure"))
    import mutate
    return mutate.run


def rows_of(frozen, entry, overrides):
    """[(name, target, old, new, selection, apart)] - `apart` the reason a row is not run, else None."""
    rows = json.load(open(os.path.join(frozen, entry["file"]), encoding="utf-8"))
    mine = overrides.get(entry["file"], {})
    out = []
    for r in rows:
        name, old, new = r[:3]
        target = r[3] if len(r) > 3 else entry.get("default")
        key = name.split()[0]
        o = mine.get(name) or mine.get(key) or {}
        if "retired" in o:
            out.append((name, target, old, new, None, "retired: " + o["retired"]))
            continue
        old, new = o.get("old", old), o.get("new", new)
        selection = (entry.get("selection") or {}).get(target)
        apart = (entry.get("not_run_here") or {}).get(key)
        if apart:
            apart = "not run here: " + apart
        elif not target or selection is None:
            apart = "no target or selection in the manifest"
        else:
            path = os.path.join(frozen, target)
            found = open(path, encoding="utf-8").read().count(old) if os.path.exists(path) else 0
            if found != 1:
                apart = f"not found once (found {found})"
        # -x: a RED row stops at its first failing test, as mutate.py's own runs do (a whole selection per row made
        # the trial 80 s a row)
        out.append((name, target, old, new, (selection or []) + entry.get("pytest", []) + ["-q", "-x"], apart))
    return out


def run_script(frozen, entry, scratch):
    """A script entry's rows, from its own `name: rc=N` lines: 1 RED, 0 GREEN, NOT APPLIED / DOES NOT PARSE apart."""
    os.makedirs(scratch, exist_ok=True)
    r = subprocess.run(["bash", os.path.join(frozen, entry["file"]), scratch, sys.executable, frozen],
                       capture_output=True, text=True)
    out = []
    for line in r.stdout.splitlines():
        m = re.match(r"(\S+): (?:rc=(\d+)|(NOT APPLIED|DOES NOT PARSE))(.*)", line)
        if not m:
            continue
        name, rc, said, rest = m.groups()
        result = said and "APART" or {"1": "RED", "0": "GREEN"}.get(rc, f"EXIT {rc}")
        out.append({"file": entry["file"], "name": name, "target": None, "selection": None, "result": result,
                    "line": (said or rest).strip()[:200]})
    if not out:
        out.append({"file": entry["file"], "name": "(the script)", "target": None, "selection": None,
                    "result": "FAULT", "line": f"rc={r.returncode} {r.stderr.strip()[:200]}"})
    return out


def drill(frozen, runs, scratch, workers=3, only=None):
    run = load_run(frozen)
    manifest = json.load(open(os.path.join(frozen, "notes", "mutation-drill", "manifest.json"), encoding="utf-8"))
    path = os.path.join(frozen, "notes", "mutation-drill", "overrides.json")
    overrides = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    entries = [e for e in manifest if not only or e["file"] in only]
    results, jobs = [], []
    for e in entries:
        if e.get("script"):
            results += run_script(frozen, e, os.path.join(scratch, "script-" + e["file"].replace("/", "_")))
            continue
        for name, target, old, new, selection, apart in rows_of(frozen, e, overrides):
            row = {"file": e["file"], "name": name, "target": target, "selection": selection}
            if apart:
                results.append(dict(row, result="APART", line=apart))
            else:
                jobs.append((row, target, old, new, selection))
    # each selection unmutated once: a red one would read every row of it RED (mutate.py's own baseline rule)
    selections = sorted({tuple(j[4]) for j in jobs})
    baseline = {}

    def base(sel):
        return sel, run(frozen, os.path.join(scratch, "base-%d" % selections.index(sel)), list(sel))

    def one(i, job):
        row, target, old, new, selection = job
        rc, line = run(frozen, os.path.join(scratch, "w%d" % (i % workers)), selection, target, old, new)
        result = "RED" if rc == 1 else "GREEN" if rc == 0 else f"EXIT {rc}"
        return dict(row, result=result, line=line[:200])

    with concurrent.futures.ThreadPoolExecutor(workers) as pool:
        for sel, (rc, line) in pool.map(base, selections):
            baseline[sel] = (rc, line)
        ok = [j for j in jobs if baseline[tuple(j[4])][0] == 0]
        for j in jobs:
            if baseline[tuple(j[4])][0] != 0:
                rc, line = baseline[tuple(j[4])]
                results.append(dict(j[0], result="APART", line=f"its selection fails unmutated (exit {rc}): {line}"[:200]))
        # one scratch per worker: the jobs are dealt so no two running at once share one
        for k in range(0, len(ok), workers):
            results += list(pool.map(lambda a: one(*a), [(k + n, j) for n, j in enumerate(ok[k:k + workers])]))
    sha = subprocess.run(["git", "-C", frozen, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    pytest = subprocess.run([sys.executable, "-m", "pytest", "--version"], capture_output=True, text=True)
    record = {"main": sha, "date": datetime.date.today().isoformat(), "python": sys.version.split()[0],
              "pytest": (pytest.stdout or pytest.stderr).strip(), "rows": results}
    os.makedirs(runs, exist_ok=True)
    earlier = sorted(glob.glob(os.path.join(runs, "*.json")))
    out = os.path.join(runs, f"{record['date']}-{sha[:7] or 'nohead'}.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(record, fh, indent=1)
        fh.write("\n")
    last = next((json.load(open(p, encoding="utf-8")) for p in reversed(earlier) if p != out), None)
    return record, last, out


def report(record, last):
    rows = record["rows"]
    count = lambda what: sum(1 for r in rows if r["result"] == what)
    lines = [f"main {record['main'][:9]}, Python {record['python']}, {record['pytest']}",
             f"rows {len(rows)}: RED {count('RED')}, GREEN {count('GREEN')}, apart {count('APART')}, "
             f"EXIT {sum(1 for r in rows if r['result'].startswith('EXIT'))}, faults {count('FAULT')}"]
    for what in ("GREEN", "EXIT", "FAULT", "APART"):
        for r in rows:
            if r["result"].startswith(what):
                lines.append(f"  {r['result']:8} {r['file']} | {r['name']} | {r['line']}")
    if last:
        before = {(r["file"], r["name"]): r["result"] for r in last["rows"]}
        now = {(r["file"], r["name"]): r["result"] for r in rows}
        lines.append(f"since {last['date']} ({last['main'][:9]}):")
        for k in sorted(now):
            if k in before and before[k] != now[k]:
                lines.append(f"  {before[k]} -> {now[k]}  {k[0]} | {k[1]}")
        lines += [f"  added  {k[0]} | {k[1]}" for k in sorted(set(now) - set(before))]
        lines += [f"  gone   {k[0]} | {k[1]}" for k in sorted(set(before) - set(now))]
    return "\n".join(lines)


def main(argv):
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("frozen")
    p.add_argument("runs")
    p.add_argument("scratch")
    p.add_argument("--workers", type=int, default=3)
    p.add_argument("--only", nargs="*")
    a = p.parse_args(argv)
    record, last, out = drill(os.path.abspath(a.frozen), os.path.abspath(a.runs), os.path.abspath(a.scratch),
                              a.workers, a.only)
    print(report(record, last))
    print("written", out)
    return 1 if any(r["result"] in ("GREEN", "FAULT") or r["result"].startswith("EXIT") for r in record["rows"]) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
