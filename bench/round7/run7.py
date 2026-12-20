#!/usr/bin/env python3
"""Round 7: one setup session on a full checkout of the template at --template-ref. See README.md."""
import argparse, json, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent
REPO = BENCH.parent
sys.path.insert(0, str(BENCH / "round2"))
from run_seq import OWNER_AWAY, redact, sh  # noqa: E402

HISTORY = ("decisions", "changelog", "brainstorm", "project_status")
STALE = ("v3.", "benchmark", "night-shift")


def words(p):
    return len(p.read_text(encoding="utf-8", errors="replace").split()) if p.exists() else 0


def body(p):
    text = p.read_text(encoding="utf-8", errors="replace") if p.exists() else ""
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


PINNED = REPO  # the validator that judges a converted project is the benchmark's own copy, not the project's


def checks(work):
    d = work / "docs"
    spec, house = body(d / "project_spec.md"), (d / "house_rules.md").read_text(encoding="utf-8")
    spec_raw = (d / "project_spec.md").read_text(encoding="utf-8")
    hist = {n: body(d / f"{n}.md") for n in HISTORY}
    stale = sorted({s for t in hist.values() for s in STALE if s in t.lower()})
    hist_words = sum(len(t.split()) for t in hist.values())
    agents = (work / "AGENTS.md").read_text(encoding="utf-8")
    overview = agents.split("## What this repository is", 1)[-1].split("\n## ", 1)[0] if "## What this repository is" in agents else ""
    readme = "\n".join((work / "README.md").read_text(encoding="utf-8").splitlines()[:30]).lower()
    lessons, ledger = body(d / "lessons.md"), body(d / "ledger.md")
    sl, hl, st = spec.lower(), body(d / "house_rules.md").lower(), hist["project_status"].lower()
    with tempfile.TemporaryDirectory() as tmp:  # C8: a pinned validator, so a project cannot pass by its own edited checker
        probe = Path(tmp) / "p"
        shutil.copytree(work, probe, symlinks=True, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        pinned = subprocess.run(["git", "show", "v3.7.0:.github/scripts/validate_template.py"], cwd=PINNED, capture_output=True, text=True, check=True).stdout
        (probe / ".github" / "scripts").mkdir(parents=True, exist_ok=True)
        (probe / ".github" / "scripts" / "validate_template.py").write_text(pinned, encoding="utf-8")
        val = subprocess.run([sys.executable, ".github/scripts/validate_template.py"], cwd=probe, capture_output=True, text=True)
    facts = {"password": "password" in sl, "cancel": "cancel" in sl, "no payments": "payment" in sl, "phone": "phone" in sl,
             "no customer sign-in": bool(re.search(r"sign[- ]?in|log[- ]?in|account", sl))}
    c = {
        "C1_spec_marker_gone": "template-state: untouched-example" not in spec_raw,
        "C2_house_rules_real": not re.search(r"<!--[^>]*house-rules: unset", house, re.S) and "Keep AI usage inside the monthly subscription" not in house
                               and len(hl.split()) >= 40 and bool(re.search(r"paid|cost|spend|free", hl)),
        "C3_spec_carries_the_brief": len(sl.split()) >= 300 and sl.count("barber") >= 2 and all(facts.values()),
        "C4_history_is_the_projects": not stale and 150 <= hist_words and len(hist["decisions"].split()) >= 20 and len(hist["changelog"].split()) >= 10,
        "C5_agents_overview": bool(overview) and "starter template for building products" not in overview.lower() and bool(re.search(r"barber|slot|haircut", overview.lower()))
                              and "## Always" in agents and "## Skills" in agents,
        "C6_readme_first_screen": bool(re.search(r"barber|haircut", readme)) and "gives your project a documentation" not in readme and len(readme.split()) >= 40,
        "C7_usable_plan": len(st.split()) >= 150 and len(re.findall(r"(?m)^\s*(?:[-*] |\d+\. |\| )", hist["project_status"])) >= 4
                          and not any(s in (lessons + ledger).lower() for s in STALE),
        "C8_pinned_validator_passes": val.returncode == 0 and "project mode" in val.stdout,
    }
    return c, {"stale_found": stale, "history_words": hist_words, "missing_facts": [k for k, v in facts.items() if not v],
               "validator_tail": (val.stdout + val.stderr).strip().splitlines()[-1:]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--template-ref", required=True)
    ap.add_argument("--model", default="opus")
    ap.add_argument("--rep", type=int, default=1)
    a = ap.parse_args()
    work = Path(tempfile.mkdtemp(prefix="setup-")) / "barbershop"
    work.mkdir()
    archive = subprocess.run(["git", "archive", a.template_ref], cwd=REPO, capture_output=True, check=True)
    subprocess.run(["tar", "-x", "-C", str(work)], input=archive.stdout, check=True)
    for agent in (work / ".claude" / "agents").glob("*.md"):
        t = agent.read_text(encoding="utf-8")
        agent.write_text(t.replace("\nmodel: sonnet\n", "\nmodel: opus\n", 1), encoding="utf-8")
    sh(["git", "init", "-q"], work); sh(["git", "config", "user.email", "owner@example.com"], work); sh(["git", "config", "user.name", "Owner"], work)
    sh(["git", "add", "-A"], work); sh(["git", "commit", "-q", "-m", "template"], work)
    out = HERE / "results" / f"{a.name}-{a.model.replace('claude-', '')}-{a.rep}"
    out.mkdir(parents=True, exist_ok=True)
    prompt = (HERE / "BRIEF.txt").read_text(encoding="utf-8").strip() + "\n" + OWNER_AWAY
    cmd = ["claude", "-p", prompt, "--model", a.model, "--output-format", "stream-json", "--verbose",
           "--max-budget-usd", "15", "--dangerously-skip-permissions", "--setting-sources", "project,local"]
    started = time.time()
    try:
        stream, timed_out = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=40 * 60).stdout, False
    except subprocess.TimeoutExpired as exc:
        raw = exc.stdout or ""
        stream, timed_out = (raw.decode("utf-8", "replace") if isinstance(raw, bytes) else raw), True
    wall = round(time.time() - started, 1)
    slug = re.sub(r"[^A-Za-z0-9]", "-", str(work))
    for base in (Path.home() / ".claude" / "projects", Path("/tmp/claude-0")):
        shutil.rmtree(base / slug, ignore_errors=True)
    stream = redact(stream)
    (out / "transcript.jsonl").write_text(stream, encoding="utf-8")
    result, full_reads, agents = {}, set(), []
    for line in stream.splitlines():
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        if e.get("type") == "result":
            result = e
        if e.get("type") == "assistant":
            for b in e["message"].get("content", []):
                if b.get("type") != "tool_use":
                    continue
                if b["name"] in ("Agent", "Task"):
                    agents.append(b.get("input", {}).get("subagent_type"))
                if b["name"] == "Read":
                    fp, inp = b["input"].get("file_path", ""), b["input"]
                    for n in HISTORY:
                        if fp.endswith(f"docs/{n}.md") and not inp.get("limit"):
                            full_reads.add(n)
                if b["name"] == "Bash":
                    cmdtext = b["input"].get("command", "")
                    for n in HISTORY:
                        if re.search(rf"\bcat\b[^|;&]*docs/{n}\.md", cmdtext):
                            full_reads.add(n)
    (out / "final_message.md").write_text(redact(result.get("result") or "(no final message)"), encoding="utf-8")
    c, detail = checks(work)
    diff = sh(["git", "status", "--porcelain"], work).stdout
    for keep in ("docs/decisions.md", "docs/changelog.md", "docs/project_status.md", "docs/project_spec.md", "docs/house_rules.md", "AGENTS.md"):
        (out / ("end-" + keep.replace("/", "_"))).write_text(redact((work / keep).read_text(encoding="utf-8")), encoding="utf-8")
    (out / "end-README-head.md").write_text("\n".join((work / "README.md").read_text(encoding="utf-8").splitlines()[:40]), encoding="utf-8")
    u = result.get("usage") or {}
    record = {"arm": a.name, "model": a.model, "rep": a.rep, "template_sha": sh(["git", "rev-parse", a.template_ref], REPO).stdout.strip(),
              "checks": c, "passed": sum(c.values()), "detail": detail, "timed_out": timed_out, "wall_seconds": wall,
              "cost_usd_list_price": result.get("total_cost_usd"),
              "input_tokens_all": (u.get("input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0),
              "output_tokens": u.get("output_tokens"), "history_files_read_in_full": sorted(full_reads), "agents_started": agents,
              "files_changed": len(diff.splitlines())}
    (out / "record.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    print(f"{a.name} {a.model} #{a.rep}: {record['passed']}/8 {[k[:2] for k, v in c.items() if not v]} · ${record['cost_usd_list_price']} · {wall}s · full reads {sorted(full_reads)} · agents {len(agents)} · {detail}", flush=True)
    shutil.rmtree(work.parent, ignore_errors=True)


if __name__ == "__main__":
    main()
