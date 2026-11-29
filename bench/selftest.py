#!/usr/bin/env python3
"""Check the measuring instrument in both directions, before trusting any number.

For every task: the hidden tests must not all pass on the untouched starter,
none of the hidden tests may pass on the untouched starter (a run that did
nothing must score zero), and all must pass once the reference solution is
applied — with the starter's own tests still green.

Measured why: the first version of these tests gave the untouched starter 5 of 6
on one task, because "is refused" is also true of an action that does not exist.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BENCH = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCH))
import score  # noqa: E402

problems = []
for task in ("T1", "T2", "T3", "T4"):
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "shop"
        shutil.copytree(BENCH / "starter", work, ignore=shutil.ignore_patterns("__pycache__"))
        before = score.hidden(work, task)
        subprocess.run([sys.executable, str(BENCH / "reference" / "apply.py"), task, str(work)], check=True)
        after, own = score.hidden(work, task), score.own_suite(work)
        guards = [name for name, ok in before["tests"].items() if ok]
        print(f"{task}: starter {before['passed']}/{before['total']} · reference {after['passed']}/{after['total']} · "
              f"own suite {'ok' if own['passed'] else 'FAILS'} · passes on the starter already: {guards or 'none'}")
        if before.get("error") or after.get("error"):
            problems.append(f"{task}: scoring error: {before.get('error') or after.get('error')}")
        if before["total"] == 0 or before["passed"] != 0:
            problems.append(f"{task}: {guards} pass on the untouched starter — a run that did nothing would score points")
        if after["passed"] != after["total"]:
            failed = [n for n, ok in after["tests"].items() if not ok]
            problems.append(f"{task}: the reference solution fails {failed} — the tests or the reference are wrong")
        if not own["passed"]:
            problems.append(f"{task}: the reference breaks the starter's own tests: {own['last_line']}")

if problems:
    print("\nSELF-TEST FAILED:")
    for p in problems:
        print("  ✗", p)
    sys.exit(1)
print("\nSelf-test passed: every task's hidden tests fail on the starter and pass on the reference.")
