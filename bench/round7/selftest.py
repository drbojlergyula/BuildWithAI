#!/usr/bin/env python3
"""Round 7 instrument check. The untouched template and an emptied project must fail; the first attempt's scorer gave the second 8 of 8."""
import subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run7

def tree(ref, tmp, name):
    w = Path(tmp) / name; w.mkdir()
    a = subprocess.run(["git", "archive", ref], cwd=run7.REPO, capture_output=True, check=True)
    subprocess.run(["tar", "-x", "-C", str(w)], input=a.stdout, check=True)
    return w

problems = []
with tempfile.TemporaryDirectory() as tmp:
    c, _ = run7.checks(tree("v3.7.0", tmp, "untouched"))
    print("untouched template:", sum(c.values()), "/ 8")
    if sum(c.values()) > 1: problems.append("untouched template passes more than the validator check")
    sham = tree("v3.7.0", tmp, "sham")
    (sham / "docs/project_spec.md").write_text("barber barber slot\n"); (sham / "AGENTS.md").write_text("barber\n"); (sham / "README.md").write_text("barber\n")
    (sham / "docs/house_rules.md").write_text("<!-- house-rules: unset — example -->\n")
    for n in ("decisions", "changelog", "brainstorm", "project_status", "lessons", "ledger"):
        (sham / f"docs/{n}.md").write_text("")
    c, _ = run7.checks(sham)
    print("emptied project:", sum(c.values()), "/ 8", [k[:2] for k, v in c.items() if v])
    if sum(c.values()) > 2: problems.append("an emptied project passes more than two checks")
print("SELF-TEST FAILED " + str(problems) if problems else "Self-test passed.")
sys.exit(1 if problems else 0)
