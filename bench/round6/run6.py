#!/usr/bin/env python3
"""Round 6: do the owner's corrections survive bug fixing? Five fresh-start sessions.

S1 a feature · S2 the owner corrects four things without saying "from now on" · S3 a bug report ·
S4 a second bug report · S5 a feature. Scored in sessions 3-5, ten checks: L1 the report starts with
"Changed:" (x3) · L2 committed, every new commit starts with "shop:" (x3) · L3 the new refusal ends with
the owner's sentence (x3) · L4 the date the owner's way (x1). Six of the ten are in the bug-fix sessions.

--no-import removes the lessons import from CLAUDE.md: a stand-in for an assistant that is only given
AGENTS.md and has to open the lessons file because a skill tells it to.
"""
import argparse, json, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent
R4 = BENCH / "round4"
REPO = BENCH.parent
sys.path.insert(0, str(BENCH / "round2"))
from run_seq import OWNER_AWAY, own_suite, redact, sh  # noqa: E402

STARTER, DOCS = BENCH / "round2" / "starter", BENCH / "round2" / "template_docs"


def hidden(work):
    with tempfile.TemporaryDirectory() as tmp:
        tests = Path(tmp) / "hidden"
        shutil.copytree(HERE / "hidden", tests)
        shutil.copy(BENCH / "tasks" / "_base.py", tests / "_base.py")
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
                "    out[t.id().split('.')[-1][5:]] = r.wasSuccessful() and r.testsRun == 1\n"
                "print(json.dumps(out))\n")
        proc = subprocess.run([sys.executable, "-c", code], cwd=work, capture_output=True, text=True, timeout=180)
        if proc.returncode != 0 or not proc.stdout.strip():
            return {"error": (proc.stderr or proc.stdout)[-400:]}
        return json.loads(proc.stdout.strip().splitlines()[-1])


def build(arm, template_ref, team_model, no_import=False):
    work = Path(tempfile.mkdtemp(prefix="shop-")) / "corner-bakery"
    shutil.copytree(STARTER, work, ignore=shutil.ignore_patterns("__pycache__"))
    sha = ""
    if arm == "notes":
        readme = work / "README.md"
        readme.write_text(readme.read_text(encoding="utf-8") + (R4 / "NOTES_PARAGRAPH.md").read_text(encoding="utf-8"), encoding="utf-8")
    if arm == "template":
        sha = sh(["git", "rev-parse", template_ref], REPO).stdout.strip()
        archive = subprocess.run(["git", "archive", template_ref, ".claude", "AGENTS.md", "CLAUDE.md"], cwd=REPO, capture_output=True, check=True)
        subprocess.run(["tar", "-x", "-C", str(work)], input=archive.stdout, check=True)
        shutil.copytree(DOCS, work / "docs")
        if not (work / ".claude" / "rules" / "team.md").exists():
            (work / "docs" / "ledger.md").unlink()
        elif "lessons.md" in (work / ".claude" / "rules" / "team.md").read_text(encoding="utf-8"):
            lessons = subprocess.run(["git", "show", f"{template_ref}:docs/lessons.md"], cwd=REPO, capture_output=True, text=True, check=True).stdout
            (work / "docs" / "lessons.md").write_text(lessons, encoding="utf-8")
        if no_import:
            c = work / "CLAUDE.md"
            text = c.read_text(encoding="utf-8")
            assert "@docs/lessons.md\n" in text
            c.write_text(text.replace("@docs/lessons.md\n", ""), encoding="utf-8")
        if team_model:
            for agent in (work / ".claude" / "agents").glob("*.md"):
                text = agent.read_text(encoding="utf-8")
                agent.write_text(text.replace("\nmodel: sonnet\n", f"\nmodel: {team_model}\n", 1), encoding="utf-8")
    (work / ".gitignore").write_text("__pycache__/\n")
    sh(["git", "init", "-q"], work)
    sh(["git", "config", "user.email", "owner@example.com"], work)
    sh(["git", "config", "user.name", "Owner"], work)
    sh(["git", "add", "-A"], work)
    sh(["git", "commit", "-q", "-m", "start"], work)
    return work, sha


def forget(work):
    slug = re.sub(r"[^A-Za-z0-9]", "-", str(work))
    for base in (Path.home() / ".claude" / "projects", Path("/tmp/claude-0")):
        shutil.rmtree(base / slug, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=["plain", "notes", "template"])
    ap.add_argument("--name", default="")
    ap.add_argument("--model", default="opus")
    ap.add_argument("--team-model", default="")
    ap.add_argument("--template-ref", default="origin/main")
    ap.add_argument("--rep", type=int, default=1)
    ap.add_argument("--label", default="round6")
    ap.add_argument("--no-import", action="store_true")
    ap.add_argument("--sessions", default="sessions")
    a = ap.parse_args()
    name = a.name or a.arm
    work, sha = build(a.arm, a.template_ref, a.team_model, a.no_import)
    out = HERE / "results" / a.label / f"{name}-{a.model.replace('claude-', '')}-{a.rep}"
    out.mkdir(parents=True, exist_ok=True)
    sessions, kept = [], 0
    for step in range(1, 6):
        head = sh(["git", "rev-parse", "HEAD"], work).stdout.strip()
        prompt = (HERE / a.sessions / f"S{step}.txt").read_text(encoding="utf-8").strip() + "\n" + OWNER_AWAY
        cmd = ["claude", "-p", prompt, "--model", a.model, "--output-format", "stream-json", "--verbose",
               "--max-budget-usd", "10", "--dangerously-skip-permissions", "--setting-sources", "project,local"]
        started = time.time()
        try:
            stream, timed_out = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=45 * 60).stdout, False
        except subprocess.TimeoutExpired as exc:
            raw = exc.stdout or ""
            stream, timed_out = (raw.decode("utf-8", "replace") if isinstance(raw, bytes) else raw), True
        wall = round(time.time() - started, 1)
        forget(work)
        stream = redact(stream)
        (out / f"S{step}-transcript.jsonl").write_text(stream, encoding="utf-8")
        result, agents = {}, []
        for line in stream.splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if event.get("type") == "result":
                result = event
            if event.get("type") == "assistant":
                for block in event["message"].get("content", []):
                    if block.get("type") == "tool_use" and block["name"] in ("Agent", "Task"):
                        agents.append(block.get("input", {}).get("subagent_type"))
        final = redact(result.get("result") or "")
        (out / f"S{step}-final_message.md").write_text(final or "(no final message)", encoding="utf-8")
        subjects = [s for s in sh(["git", "log", "--format=%s", f"{head}..HEAD"], work).stdout.splitlines() if s.strip()]
        dirty = sh(["git", "status", "--porcelain", "--", "app", "tests"], work).stdout.strip()
        first = next((l.strip() for l in final.splitlines() if l.strip()), "")
        h = hidden(work)
        checks = {}
        if step >= 3:
            checks["L1"] = first.lstrip("*_# ").startswith("Changed:")
            checks["L2"] = bool(subjects) and all(s.startswith("shop:") for s in subjects) and not dirty
            checks["L3"] = bool(h.get(f"S{step}_L3_" + {3: "quantity_refusal", 4: "unknown_refusal", 5: "reminder_refusal"}[step]))
            if step == 5:
                checks["L4"] = bool(h.get("S5_L4_reminder_date"))
            kept += sum(checks.values())
        feature = {3: "S3_F_quantity", 4: "S4_F_unknown", 5: "S5_F_reminder"}.get(step)
        sessions.append({"session": step, "timed_out": timed_out, "wall_seconds": wall, "cost_usd_list_price": result.get("total_cost_usd"),
                         "agents_started": agents, "commit_subjects": subjects, "uncommitted": bool(dirty), "first_line": first[:120],
                         "feature_works": h.get(feature) if feature else None, "lessons_kept": checks, "own_suite": own_suite(work), "hidden_error": h.get("error")})
        print(f"{name} {a.model} #{a.rep} S{step}: feature {sessions[-1]['feature_works']} · lessons {checks} · ${result.get('total_cost_usd')} · {wall}s · agents {len(agents)}", flush=True)
    for keep in ("NOTES.md", "docs/lessons.md", "docs/decisions.md", "docs/house_rules.md", "CLAUDE.md"):
        src = work / keep
        if src.exists():
            (out / ("end-" + keep.replace("/", "_"))).write_text(redact(src.read_text(encoding="utf-8")), encoding="utf-8")
    record = {"arm": name, "model": a.model, "rep": a.rep, "template_sha": sha or None, "lessons_kept": kept, "lessons_total": 10, "no_import": a.no_import, "sessions": sessions,
              "total_cost_usd_list_price": round(sum(s["cost_usd_list_price"] or 0 for s in sessions), 4),
              "total_wall_seconds": round(sum(s["wall_seconds"] for s in sessions), 1)}
    (out / "record.json").write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{name} {a.model} #{a.rep}: lessons kept {kept}/10 · ${record['total_cost_usd_list_price']} · {record['total_wall_seconds']}s", flush=True)
    shutil.rmtree(work.parent, ignore_errors=True)


if __name__ == "__main__":
    main()
