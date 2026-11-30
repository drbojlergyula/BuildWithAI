#!/usr/bin/env python3
"""Rescore every round-3 end state with orders dated today.

Why: one launch pass (rightly) stopped customers from dating orders in the past; the hidden tests placed
their orders on a fixed past day, so that run's sound end state scored as broken. The end state is rebuilt
from the starter plus the saved diff and the same suite is run with DAY = today. Prints both scores.
"""
import glob, json, shutil, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
BENCH = HERE.parent
sys.path.insert(0, str(HERE))
import run3

def hidden_today(work):
    with tempfile.TemporaryDirectory() as tmp:
        tests = Path(tmp) / "hidden"
        shutil.copytree(HERE / "hidden", tests)
        base = (BENCH / "tasks" / "_base.py").read_text().replace("DAY = date(2026, 3, 3)", "DAY = date.today()")
        assert "date.today()" in base
        (tests / "_base.py").write_text(base)
        code = ("import json, sys, unittest\n"
                f"sys.path[:0] = [{str(work)!r}, {str(tests)!r}]\n"
                f"suite = unittest.defaultTestLoader.discover({str(tests)!r}, pattern='test_hidden_*.py')\n"
                "names = []\n"
                "def walk(s):\n"
                "    for t in s:\n"
                "        walk(t) if isinstance(t, unittest.TestSuite) else names.append(t)\n"
                "walk(suite)\nout = {}\n"
                "for t in names:\n"
                "    r = unittest.TestResult(); t.run(r)\n"
                "    out[t.id().split('.')[-1]] = r.wasSuccessful() and r.testsRun == 1\n"
                "print(json.dumps(out))\n")
        proc = subprocess.run([sys.executable, "-c", code], cwd=work, capture_output=True, text=True, timeout=180)
        out = json.loads(proc.stdout.strip().splitlines()[-1])
        return sum(v for k, v in out.items() if k.startswith("test_F")), sorted(k[5:7] for k, v in out.items() if not v and k[5] in "DP")

rows = {}
for label in sys.argv[1:] or ["pilot2", "round3", "round3old"]:
    for rec in sorted(glob.glob(str(HERE / "results" / label / "*" / "record.json"))):
        d = Path(rec).parent
        r = json.load(open(rec))
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "shop"
            shutil.copytree(HERE / "starter", work, ignore=shutil.ignore_patterns("__pycache__"))
            p = subprocess.run(["patch", "-p1", "-s", "--no-backup-if-mismatch"], input=(d / "end-code.diff").read_text(), text=True, cwd=work, capture_output=True)
            feats, open_ = hidden_today(work) if p.returncode == 0 else (None, ["patch failed"])
        was = r["sessions"][-1]["hidden"]
        rows[f"{label}/{d.name}"] = {"features_fixed_day": was.get("features"), "open_fixed_day": was.get("defects_open"), "features_today": feats, "open_today": open_,
                                     "cost": r["total_cost_usd_list_price"], "minutes": round(r["total_wall_seconds"] / 60, 1),
                                     "agents": [len(s["agents_started"]) for s in r["sessions"]], "open_before_launch": r["sessions"][3]["hidden"].get("defects_open")}
        print(f"{label}/{d.name}: fixed day {was.get('features')}/4 open {was.get('defects_open')} · today {feats}/4 open {open_}")
json.dump(rows, open(HERE / "rescore.json", "w"), indent=1)
