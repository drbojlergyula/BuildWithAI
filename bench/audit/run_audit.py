#!/usr/bin/env python3
"""Rebuild every saved end state (starter + end-code.diff) and run the audit probe on it."""
import glob, json, shutil, subprocess, sys, tempfile, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
BENCH = HERE.parent
SETS = [("round2", BENCH / "round2/starter", [], ["round2", "round2b", "round2c", "round2d", "round2e"]),
        ("round3", BENCH / "round3/starter", ["--existence"], ["pilot2", "round3", "round3old"])]
rows = []
for rnd, starter, flags, labels in SETS:
    for label in labels:
        for rec in sorted(glob.glob(str(BENCH / rnd / "results" / label / "*" / "record.json"))):
            d = Path(rec).parent
            with tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp) / "shop"
                shutil.copytree(starter, work, ignore=shutil.ignore_patterns("__pycache__"))
                diff = (d / "end-code.diff").read_text()
                p = subprocess.run(["patch", "-p1", "-s", "--no-backup-if-mismatch"], input=diff, text=True, cwd=work, capture_output=True)
                if p.returncode != 0:
                    rows.append((rnd, label, d.name, None, "patch failed: " + (p.stdout + p.stderr)[:80])); continue
                out = subprocess.run([sys.executable, str(HERE / "probe.py"), *flags], cwd=work, capture_output=True, text=True, timeout=600)
                try:
                    f = json.loads(out.stdout.strip().splitlines()[-1])
                except Exception:
                    rows.append((rnd, label, d.name, None, "probe failed: " + out.stderr[-120:])); continue
                rows.append((rnd, label, d.name, sum(len(v) for v in f.values()), {k: v for k, v in f.items() if v}))
json.dump(rows, open(HERE / "audit_results.json", "w"), indent=1)
for r in rows:
    print(*r)
