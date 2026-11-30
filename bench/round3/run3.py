#!/usr/bin/env python3
"""Round 3: do independent checks catch defects? Five fresh-start sessions on one project.

    python3 bench/round3/run3.py --arm template --rigor standard --model opus --rep 1

Arms: notes (a plain assistant with the notes paragraph) · template at --template-ref with
`Rigor: light | standard | strict` in its house rules. After every session the whole hidden
suite runs: F_ feature tests, D_ defects the written rules forbid, P_ defects planted in the starter.
Each session's saved transcripts are removed from the machine before the next one starts.
"""
import argparse
import json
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
sys.path.insert(0, str(BENCH / "round2"))
from run_seq import OWNER_AWAY, own_suite, redact, sh  # noqa: E402

STEPS = 5


def hidden(work):
    with tempfile.TemporaryDirectory() as tmp:
        tests = Path(tmp) / "hidden"
        shutil.copytree(HERE / "hidden", tests)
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
            return {"error": (proc.stderr or proc.stdout)[-500:], "tests": {}}
        out = json.loads(proc.stdout.strip().splitlines()[-1])
        kind = lambda k: {n: ok for n, ok in out.items() if n.startswith("test_" + k)}
        return {"tests": out, "features": sum(kind("F").values()), "defects_open": sorted(n[5:7] for n, ok in {**kind("D"), **kind("P")}.items() if not ok)}


def build(arm, template_ref, team_model, rigor):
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
        rules = work / "docs" / "house_rules.md"
        rules.write_text(rules.read_text(encoding="utf-8").replace("@@RIGOR@@", "**Rigor:** `Rigor: strict`" if rigor == "strict" else ""), encoding="utf-8")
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


def forget(work):
    """Remove what the assistant saved about this folder outside it, so the next session starts clean."""
    slug = re.sub(r"[^A-Za-z0-9]", "-", str(work))
    for base in (Path.home() / ".claude" / "projects", Path("/tmp/claude-0")):
        shutil.rmtree(base / slug, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=["notes", "template"])
    ap.add_argument("--rigor", default="default", choices=["default", "strict"])
    ap.add_argument("--model", default="opus")
    ap.add_argument("--team-model", default="")
    ap.add_argument("--template-ref", default="origin/main")
    ap.add_argument("--rep", type=int, default=1)
    ap.add_argument("--brake-usd", type=float, default=12.0)
    ap.add_argument("--timeout-min", type=int, default=60)
    ap.add_argument("--label", default="round3")
    ap.add_argument("--name", default="")
    a = ap.parse_args()
    name = a.name or ("notes" if a.arm == "notes" else a.rigor)
    work, sha = build(a.arm, a.template_ref, a.team_model, a.rigor)
    out = HERE / "results" / a.label / f"{name}-{a.model.replace('claude-', '')}-{a.rep}"
    out.mkdir(parents=True, exist_ok=True)
    sessions = []
    for step in range(1, STEPS + 1):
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
        forget(work)
        stream = redact(stream)
        (out / f"S{step}-transcript.jsonl").write_text(stream, encoding="utf-8")
        result, agents, skills = {}, [], []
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
        sessions.append({"session": step, "timed_out": timed_out, "wall_seconds": wall,
                         "cost_usd_list_price": result.get("total_cost_usd"), "agents_started": agents, "skills_opened": skills,
                         "saw_the_bench": sum(1 for line in stream.splitlines() if str(REPO) in line or "/bench/" in line),
                         "own_suite": own_suite(work), "hidden": hidden(work)})
        (out / f"S{step}-final_message.md").write_text(redact(result.get("result") or "(no final message)"), encoding="utf-8")
        h = sessions[-1]["hidden"]
        print(f"{name} {a.model} #{a.rep} S{step}: features {h.get('features')}/4 · defects open {h.get('defects_open')} · ${sessions[-1]['cost_usd_list_price']} · {wall}s · agents {len(agents)}", flush=True)
    for keep in ("NOTES.md", "docs/decisions.md", "docs/project_status.md"):
        src = work / keep
        if src.exists():
            (out / ("end-" + keep.replace("/", "_"))).write_text(redact(src.read_text(encoding="utf-8")), encoding="utf-8")
    (out / "end-code.diff").write_text(redact(sh(["git", "diff", sh(["git", "rev-list", "--max-parents=0", "HEAD"], work).stdout.strip(), "--", "app", "tests"], work).stdout), encoding="utf-8")
    record = {"arm": name, "model": a.model, "team_model_forced": a.team_model or None, "rep": a.rep, "template_sha": sha or None, "sessions": sessions,
              "total_cost_usd_list_price": round(sum(s["cost_usd_list_price"] or 0 for s in sessions), 4),
              "total_wall_seconds": round(sum(s["wall_seconds"] for s in sessions), 1)}
    (out / "record.json").write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    shutil.rmtree(work.parent, ignore_errors=True)


if __name__ == "__main__":
    main()
