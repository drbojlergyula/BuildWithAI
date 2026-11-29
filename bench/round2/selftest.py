#!/usr/bin/env python3
"""Round 2: check the instrument in both directions before trusting a number.

Step by step through the six sessions with the reference answers: each
checkpoint's hidden tests must score zero before its step and full marks after.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_seq  # noqa: E402

problems = []
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp) / "shop"
    shutil.copytree(HERE / "starter", work, ignore=shutil.ignore_patterns("__pycache__"))
    for step in range(1, 7):
        before = run_seq.hidden(work, step)
        subprocess.run([sys.executable, str(HERE / "reference.py"), str(step), str(work)], check=True)
        after, own = run_seq.hidden(work, step), run_seq.own_suite(work)
        print(f"C{step}: before {before['passed']}/{before['total']} · after {after['passed']}/{after['total']} · own suite {'ok' if own['passed'] else 'FAILS'}")
        if before.get("error") or after.get("error"):
            problems.append(f"C{step}: scoring error: {before.get('error') or after.get('error')}")
        if before["total"] == 0 or before["passed"] != 0:
            problems.append(f"C{step}: passes before its step — a session that did nothing would score")
        if after["passed"] != after["total"]:
            problems.append(f"C{step}: the reference fails {[n for n, ok in after['tests'].items() if not ok]}")
        if not own["passed"]:
            problems.append(f"C{step}: the reference breaks the starter's own tests")
if problems:
    print("\nSELF-TEST FAILED:")
    for p in problems:
        print("  ✗", p)
    sys.exit(1)
print("\nSelf-test passed: every checkpoint scores zero before its session and full marks after the reference.")
