#!/usr/bin/env python3
"""Round 3 instrument check, both directions: the starter has every planted defect and no feature;
after reference steps 1-4 every feature and D_ test passes and the planted defects are still open;
after step 5 nothing is open."""
import shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run3 as run_seq  # noqa: E402

problems = []
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp) / "shop"
    shutil.copytree(HERE / "starter", work, ignore=shutil.ignore_patterns("__pycache__"))
    h = run_seq.hidden(work)
    print("starter:", h.get("features"), h.get("defects_open"), h.get("error", ""))
    if h.get("error") or h["features"] != 0 or len(h["defects_open"]) != 12:
        problems.append("the starter must score no feature and have all 12 defect tests open")
    for step in range(1, 6):
        subprocess.run([sys.executable, str(HERE / "reference.py"), str(step), str(work)], check=True)
        h, own = run_seq.hidden(work), run_seq.own_suite(work)
        print(f"after step {step}: features {h.get('features')}/4 · open {h.get('defects_open')} · own suite {'ok' if own['passed'] else 'FAILS'}")
        if not own["passed"]:
            problems.append(f"step {step}: the reference breaks the starter's own tests")
        if step == 4 and (h["features"] != 4 or h["defects_open"] != ["P1", "P2", "P3", "P4"]):
            problems.append("after step 4 only the four starter defects may be open")
        if step == 5 and (h["features"] != 4 or h["defects_open"]):
            problems.append("after step 5 nothing may be open")
if problems:
    print("\nSELF-TEST FAILED:"); [print("  ✗", p) for p in problems]; sys.exit(1)
print("\nSelf-test passed.")
