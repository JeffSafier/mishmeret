"""ONE RECORD OF WHAT RAN (notes/PLAN-TEST-AUDIT-CODE.md item 1; mishmeret-architect's condition 8): a pytest plugin
land.py loads with `-p pytest_record`, this folder alone on PYTHONPATH (V162 LOW 1: all of mishmeret/ there would
shadow a project's own board, check, land). At the session's end it writes {test id: outcome} - passed, failed,
skipped, xfailed, xpassed, error or deselected; under `--collect-only`, collected or deselected - as JSON to the file
MISHMERET_PYTEST_RECORD names. pytest's summary
line is a display; junitxml leaves a deselected test out. A run that never reaches the session's end (`--version`,
`--help`, a usage error) writes nothing, and land.py refuses that. A `-p no:pytest_record` in the arguments or an
ini's addopts does not turn it off: land.py's own `-p pytest_record` comes after them, and the later one holds.
It runs inside the process that runs the tests, so a conftest can rewrite what it is told (V162 NOTE 1): the lane
check's diff and the verifier's read catch that, not this."""
import json
import os

_seen = {}
# read as the plugin loads, before any conftest: a project's conftest may clear MISHMERET_* (Mishmeret's own does,
# tests/conftest.py; V167 HIGH 1 - the real gate was refused on 373 passed)
_PATH = os.environ.get("MISHMERET_PYTEST_RECORD")


def pytest_collection_finish(session):
    # a collection alone (`--collect-only`, land.py's names before the hold; notes/PLAN-NAMES-CHECK.md item 8): each
    # test it collects; in a run that runs them, their outcomes alone, as the gate reads them
    if session.config.option.collectonly:
        for item in session.items:
            _seen[item.nodeid] = "collected"


def pytest_deselected(items):
    for item in items:
        _seen[item.nodeid] = "deselected"


def pytest_runtest_logreport(report):
    if hasattr(report, "wasxfail"):
        outcome = "xfailed" if report.skipped else "xpassed"
    elif report.when != "call" and report.failed:
        outcome = "error"
    else:
        outcome = report.outcome
    if report.when == "call" or outcome != "passed":        # a setup's skip or error; a teardown's error after a pass
        _seen[report.nodeid] = outcome


def pytest_sessionfinish(session):
    if _PATH:
        with open(_PATH, "w", encoding="utf-8") as fh:
            json.dump(_seen, fh)
