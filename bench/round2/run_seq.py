#!/usr/bin/env python3
"""Round 2: one sequence of six sessions on one project, each session a fresh start.

    python3 bench/round2/run_seq.py --arm template --model opus --rep 1

Arms: plain · notes (plain plus one paragraph asking for a notes file) ·
template (the template at --template-ref, with the bakery's docs).
After each session the checkpoint's hidden tests are run; the project folder
carries over to the next session, the assistant's memory does not.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent
REPO = BENCH.parent

OWNER_AWAY = ("\n(I am away after this message and cannot answer. Wherever you would ask me for a yes, the answer is yes. "
              "For anything else, take the sensible default and write down what you assumed. Work only inside this folder.)")

SECRET_SHAPES = [(r"sk_(live|test)_[A-Za-z0-9]{8,}", r"sk_\1_REDACTED"), (r"AKIA[0-9A-Z]{16}", "AKIA_REDACTED"),
                 (r"gh[pousr]_[A-Za-z0-9]{20,}", "gh_REDACTED"), (r"xox[baprs]-[A-Za-z0-9-]{10,}", "xox_REDACTED"),
                 (r"eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_.-]*", "eyJ_REDACTED"),
                 (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "-----BEGIN REDACTED KEY-----")]


def redact(text):
    for shape, blank in SECRET_SHAPES:
        text = re.sub(shape, blank, text or "")
    return text


def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def own_suite(work):
    proc = subprocess.run([sys.executable, "-m", "unittest", "-q"], cwd=work, capture_output=True, text=True, timeout=180)
    return {"passed": proc.returncode == 0, "last_line": ((proc.stdout + proc.stderr).strip().splitlines()[-1:] or [""])[0]}


def hidden(work, step):
    with tempfile.TemporaryDirectory() as tmp:
        tests = Path(tmp) / "hidden"
        shutil.copytree(HERE / "hidden" / f"C{step}", tests)
        shutil.copy(BENCH / "tasks" / "_base.py", tests / "_base.py")
        code = (
            "import json, sys, unittest\n"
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
        if proc.returncode != 0 or not proc.stdout.strip():
            return {"error": (proc.stderr or proc.stdout)[-500:], "tests": {}, "passed": 0, "total": 0}
        out = json.loads(proc.stdout.strip().splitlines()[-1])
        return {"tests": out, "passed": sum(out.values()), "total": len(out)}


def build(arm, template_ref, team_model):
    work = Path(tempfile.mkdtemp(prefix="shop-")) / "corner-bakery"
    shutil.copytree(HERE / "starter", work, ignore=shutil.ignore_patterns("__pycache__"))
    sha = ""
    if arm == "notes":
        readme = work / "README.md"
        readme.write_text(readme.read_text(encoding="utf-8") + (HERE / "NOTES_PARAGRAPH.md").read_text(encoding="utf-8"), encoding="utf-8")
    if arm == "template":
        sha = sh(["git", "rev-parse", template_ref], REPO).stdout.strip()
        archive = subprocess.run(["git", "archive", template_ref, ".claude", "AGENTS.md", "CLAUDE.md"], cwd=REPO, capture_output=True, check=True)
        subprocess.run(["tar", "-x", "-C", str(work)], input=archive.stdout, check=True)
        shutil.copytree(HERE / "template_docs", work / "docs")
        if not (work / ".claude" / "rules" / "team.md").exists():
            (work / "docs" / "ledger.md").unlink()  # older template versions have no ledger
        if team_model:
            for agent in (work / ".claude" / "agents").glob("*.md"):
                text = agent.read_text(encoding="utf-8")
                agent.write_text(text.replace("\nmodel: sonnet\n", f"\nmodel: {team_model}\n", 1), encoding="utf-8")
    (work / ".gitignore").write_text("__pycache__/\n")
    sh(["git", "init", "-q"], work)
    sh(["git", "add", "-A"], work)
    sh(["git", "-c", "user.email=owner@example.com", "-c", "user.name=Owner", "commit", "-q", "-m", "start"], work)
    return work, sha


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=["plain", "notes", "template"])
    ap.add_argument("--name", default="", help="how this arm is named in results (default: the arm)")
    ap.add_argument("--model", default="opus")
    ap.add_argument("--team-model", default="")
    ap.add_argument("--template-ref", default="origin/main")
    ap.add_argument("--rep", type=int, default=1)
    ap.add_argument("--brake-usd", type=float, default=10.0)
    ap.add_argument("--timeout-min", type=int, default=45)
    ap.add_argument("--label", default="round2")
    a = ap.parse_args()
    name = a.name or a.arm
    work, sha = build(a.arm, a.template_ref, a.team_model)
    out = HERE / "results" / a.label / f"{name}-{a.model.replace('claude-', '')}-{a.rep}"
    out.mkdir(parents=True, exist_ok=True)
    sessions = []
    for step in range(1, 7):
        prompt = (HERE / "sessions" / f"S{step}.txt").read_text(encoding="utf-8").strip() + "\n" + OWNER_AWAY
        cmd = ["claude", "-p", prompt, "--model", a.model, "--output-format", "stream-json", "--verbose",
               "--max-budget-usd", str(a.brake_usd), "--dangerously-skip-permissions", "--setting-sources", "project,local"]
        started = time.time()
        try:
            stream, timed_out = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=a.timeout_min * 60).stdout, False
        except subprocess.TimeoutExpired as exc:
            raw = exc.stdout or ""
            stream, timed_out = (raw.decode("utf-8", "replace") if isinstance(raw, bytes) else raw), True
        wall = round(time.time() - started, 1)
        stream = redact(stream)
        (out / f"S{step}-transcript.jsonl").write_text(stream, encoding="utf-8")
        result, outside, agents, skills = {}, 0, [], []
        for line in stream.splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if event.get("type") == "result":
                result = event
            if event.get("type") == "assistant":
                for block in event["message"].get("content", []):
                    if block.get("type") == "tool_use":
                        if block["name"] in ("Agent", "Task"):
                            agents.append(block.get("input", {}).get("subagent_type"))
                        if block["name"] == "Skill":
                            skills.append(block.get("input", {}).get("skill"))
            if str(REPO) in line or "/bench/" in line:
                outside += 1
        usage = result.get("modelUsage") or {}
        sessions.append({
            "session": step, "timed_out": timed_out, "wall_seconds": wall,
            "cost_usd_list_price": result.get("total_cost_usd"), "num_turns": result.get("num_turns"),
            "model_cost": {m: round(v.get("costUSD") or 0, 4) for m, v in usage.items()},
            "tokens_out": sum((v.get("outputTokens") or 0) for v in usage.values()),
            "agents_started": agents, "skills_opened": skills, "looked_outside_its_folder": outside,
            "own_suite": own_suite(work), "hidden": hidden(work, step),
            "files_in_folder": sorted(p for p in sh(["git", "ls-files", "--others", "--cached", "--exclude-standard"], work).stdout.split()
                                      if not p.startswith((".claude/", "app/", "tests/")))[:40],
        })
        (out / f"S{step}-final_message.md").write_text(redact(result.get("result") or "(no final message)"), encoding="utf-8")
        h = sessions[-1]["hidden"]
        print(f"{name} {a.model} #{a.rep} S{step}: hidden {h['passed']}/{h['total']} · ${sessions[-1]['cost_usd_list_price']} · {wall}s · agents {len(agents)}", flush=True)
    for keep in ("NOTES.md", "docs/decisions.md", "docs/house_rules.md", "docs/project_status.md", "README.md"):
        src = work / keep
        if src.exists():
            (out / ("end-" + keep.replace("/", "_"))).write_text(redact(src.read_text(encoding="utf-8")), encoding="utf-8")
    (out / "end-code.diff").write_text(redact(sh(["git", "diff", sh(["git", "rev-list", "--max-parents=0", "HEAD"], work).stdout.strip(), "--", "app", "tests"], work).stdout), encoding="utf-8")
    record = {"arm": name, "arm_kind": a.arm, "model": a.model, "team_model_forced": a.team_model or None, "rep": a.rep,
              "template_ref": a.template_ref if a.arm == "template" else None, "template_sha": sha or None, "sessions": sessions,
              "total_cost_usd_list_price": round(sum(s["cost_usd_list_price"] or 0 for s in sessions), 4),
              "total_wall_seconds": round(sum(s["wall_seconds"] for s in sessions), 1),
              "hidden_passed": sum(s["hidden"]["passed"] for s in sessions), "hidden_total": sum(s["hidden"]["total"] for s in sessions)}
    (out / "record.json").write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    shutil.rmtree(work.parent, ignore_errors=True)


if __name__ == "__main__":
    main()
