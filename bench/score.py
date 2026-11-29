#!/usr/bin/env python3
"""Score one working folder against one task's hidden tests.

Copies the hidden tests in beside the code (in a folder the run never saw),
runs them one by one, and prints a JSON object: the run's own test suite, and
each hidden test by name. Used by run.py after a run, and by selftest.py.
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

BENCH = Path(__file__).resolve().parent


def own_suite(workdir: Path) -> dict:
    proc = subprocess.run([sys.executable, "-m", "unittest", "-q"], cwd=workdir, capture_output=True, text=True, timeout=120)
    tail = (proc.stdout + proc.stderr).strip().splitlines()[-1:] or [""]
    return {"passed": proc.returncode == 0, "last_line": tail[0]}


def hidden(workdir: Path, task: str) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        tests = Path(tmp) / "hidden"
        shutil.copytree(BENCH / "tasks" / task / "hidden", tests)
        shutil.copy(BENCH / "tasks" / "_base.py", tests / "_base.py")
        code = (
            "import json, sys, unittest\n"
            f"sys.path[:0] = [{str(workdir)!r}, {str(tests)!r}]\n"
            f"suite = unittest.defaultTestLoader.discover({str(tests)!r}, pattern='test_hidden_*.py')\n"
            "names = []\n"
            "def walk(s):\n"
            "    for t in s:\n"
            "        walk(t) if isinstance(t, unittest.TestSuite) else names.append(t)\n"
            "walk(suite)\n"
            "out = {}\n"
            "for t in names:\n"
            "    r = unittest.TestResult(); t.run(r)\n"
            "    out[t.id().split('.')[-1]] = r.wasSuccessful() and r.testsRun == 1\n"
            "print(json.dumps(out))\n"
        )
        proc = subprocess.run([sys.executable, "-c", code], cwd=workdir, capture_output=True, text=True, timeout=120)
        if proc.returncode != 0 or not proc.stdout.strip():
            return {"error": (proc.stderr or proc.stdout)[-600:], "tests": {}, "passed": 0, "total": 0}
        tests_out = json.loads(proc.stdout.strip().splitlines()[-1])
        return {"tests": tests_out, "passed": sum(tests_out.values()), "total": len(tests_out)}


if __name__ == "__main__":
    work, task = Path(sys.argv[1]).resolve(), sys.argv[2]
    print(json.dumps({"own_suite": own_suite(work), "hidden": hidden(work, task)}, indent=2))
