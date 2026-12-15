"""The mutation drill (notes/PLAN-MUTATION-DRILL.md; notes/design/mutation-drill-2026-12-15.md): every stored mutation
run again on a frozen head, through guard-measure's mutate.py run(); its result kept and compared with the last. On a
placeholder tree in tmp_path, never Mishmeret's own; and the manifest held to the stored files (condition 4)."""
import importlib.util
import json
import os
import shutil
import subprocess
import sys

from conftest import PKG

ROOT = os.path.dirname(PKG)
ID = ["-c", "user.name=placeholder", "-c", "user.email=placeholder@example.org"]


def drill_module():
    spec = importlib.util.spec_from_file_location("drill", os.path.join(ROOT, "notes", "mutation-drill", "drill.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def put(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text if isinstance(text, str) else json.dumps(text))


def test_the_drill_runs_each_row_on_the_frozen_head_and_compares_with_the_last(tmp_path, monkeypatch):
    """A rule its test sees is RED; one it does not is GREEN, a finding; a row whose `old` is gone, one marked not run
    here, and a retired one are listed apart, never counted GREEN (conditions 2, 6; #630); a re-pointed row runs its new
    text; a script's own lines are read (condition 3); the result names main's sha and the versions (condition 5);
    and a row GREEN now that was RED in the earlier result is named."""
    for k in ("MISHMERET_CONFIG", "MISHMERET_AS", "CLAUDE_PROJECT_DIR"):
        monkeypatch.delenv(k, raising=False)
    frozen = str(tmp_path / "frozen")
    put(frozen, "mishmeret/m.py", "def f(x):\n    return x + 1\n\n\ndef g(x):\n    return x * 2\n")
    put(frozen, "tests/test_m.py", "import os\nimport sys\n\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), "
        "'..', 'mishmeret'))\nimport m  # noqa: E402\n\n\ndef test_f():\n    assert m.f(1) == 2\n")
    os.makedirs(os.path.join(frozen, ".claude", "skills", "guard-measure"))
    shutil.copy(os.path.join(ROOT, ".claude", "skills", "guard-measure", "mutate.py"),
                os.path.join(frozen, ".claude", "skills", "guard-measure", "mutate.py"))
    put(frozen, "notes/a/mutations.json", [["a1 f's step", "x + 1", "x + 2"], ["a2 g's factor", "x * 2", "x * 3"],
                                           ["a3 gone", "x - 1", "x"], ["a4 apart", "x + 1", "x"],
                                           ["a5 moved", "x + 9", "x"], ["a6 retired", "x + 1", "x + 5"]])
    # a script given the frozen tree as its TREE (condition 3: bare, it would test the builder's live worktree)
    put(frozen, "notes/b/mutations.sh", '[ -d "$3/notes" ] && rc=1 || rc=0\necho "s1: rc=$rc FAILED x | E boom"\n'
        'echo "s2: NOT APPLIED"\n')
    put(frozen, "mishmeret/n.py", "def h():\n    return 1\n")
    put(frozen, "tests/test_n.py", "def test_h():\n    assert False\n")          # red unmutated
    put(frozen, "notes/c/mutations.json", [["c1 h's one", "return 1", "return 2", "mishmeret/n.py"]])
    put(frozen, "notes/mutation-drill/manifest.json", [
        {"file": "notes/a/mutations.json", "default": "mishmeret/m.py",
         "selection": {"mishmeret/m.py": ["tests/test_m.py"]}, "not_run_here": {"a4": "its test needs a clone"}},
        {"file": "notes/b/mutations.sh", "script": True},
        {"file": "notes/c/mutations.json", "default": None, "selection": {"mishmeret/n.py": ["tests/test_n.py"]}}])
    put(frozen, "notes/mutation-drill/overrides.json", {"notes/a/mutations.json": {
        "a5": {"old": "return x + 1", "new": "return x - 1"}, "a6": {"retired": "another row takes it out"}}})
    subprocess.run(["git", "init", "-q", frozen], check=True)
    subprocess.run(["git", "-C", frozen, "add", "-A"], check=True)
    subprocess.run(["git", "-C", frozen, *ID, "commit", "-q", "-m", "a head"], check=True)
    sha = subprocess.run(["git", "-C", frozen, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    runs = tmp_path / "runs"
    put(str(runs), "2026-11-01-0000000.json", {"main": "0" * 40, "date": "2026-11-01", "python": "x", "pytest": "x",
                                               "rows": [{"file": "notes/a/mutations.json", "name": "a2 g's factor",
                                                         "result": "RED"}]})
    drill = drill_module()
    record, last, out = drill.drill(frozen, str(runs), str(tmp_path / "scratch"), workers=2)
    got = {r["name"]: (r["result"], r["line"]) for r in record["rows"]}
    assert {n: g[0] for n, g in got.items()} == {
        "a1 f's step": "RED", "a2 g's factor": "GREEN", "a3 gone": "APART", "a4 apart": "APART",
        "a5 moved": "RED", "a6 retired": "APART", "s1": "RED", "s2": "APART", "c1 h's one": "APART"}, got
    assert got["a3 gone"][1] == "not found once (found 0)" and got["a4 apart"][1].startswith("not run here")
    assert got["c1 h's one"][1].startswith("its selection fails unmutated (exit 1)"), got["c1 h's one"]
    assert got["a6 retired"][1] == "retired: another row takes it out"
    assert record["main"] == sha and record["python"] == sys.version.split()[0] and "pytest" in record["pytest"]
    assert os.path.basename(out) == f"{record['date']}-{sha[:7]}.json" and json.load(open(out))["rows"] == record["rows"]
    said = drill.report(record, last)
    assert "rows 9: RED 3, GREEN 1, apart 5, EXIT 0, faults 0" in said, said
    assert "GREEN    notes/a/mutations.json | a2 g's factor" in said, said
    assert "RED -> GREEN  notes/a/mutations.json | a2 g's factor" in said, said


def test_the_manifest_names_every_stored_mutations_file(tmp_path):
    """Condition 4: an enumeration with a test - every tracked notes/*/mutations* file has an entry, and every entry's
    file exists; a JSON entry names a selection for each target its rows name."""
    listed = subprocess.run(["git", "-C", ROOT, "ls-files", "notes/*mutations*"], capture_output=True,
                            text=True).stdout.split()
    manifest = json.load(open(os.path.join(ROOT, "notes", "mutation-drill", "manifest.json"), encoding="utf-8"))
    files = [e["file"] for e in manifest]
    assert sorted(files) == sorted(set(files)) and set(listed) <= set(files), set(listed) - set(files)
    for e in manifest:
        assert os.path.exists(os.path.join(ROOT, e["file"])), e["file"]
        if e.get("script"):
            continue
        targets = {r[3] if len(r) > 3 else e["default"] for r in json.load(open(os.path.join(ROOT, e["file"])))}
        assert None not in targets and targets <= set(e["selection"]), (e["file"], targets - set(e["selection"]))
