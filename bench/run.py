#!/usr/bin/env python3
"""Run one cell of the benchmark: one task, one arm, one repetition.

    python3 bench/run.py --task T2 --arm template --rep 1

Builds a fresh working folder outside this repository, runs the assistant in it
with nobody present, then scores what it left behind against the task's hidden
tests. Everything the tool reports about the run — cost at list price, tokens
per model, subagents started — is copied into results/, never estimated.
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

BENCH = Path(__file__).resolve().parent
REPO = BENCH.parent
sys.path.insert(0, str(BENCH))
import score  # noqa: E402

# The same line for both arms: it stands in for an owner who is not there.
OWNER_AWAY = ("\n\n(I am away and cannot answer. Wherever you would ask me for a yes, the answer is yes. "
              "For anything else, take the sensible default and write down what you assumed. "
              "Work only inside this folder.)")


# The template arm tests its secret scanner with planted fake keys. They are fakes, but they look
# enough like the real thing for a code host to refuse the push — so they are blanked before saving.
SECRET_SHAPES = [(r"sk_(live|test)_[A-Za-z0-9]{8,}", r"sk_\1_REDACTED"), (r"AKIA[0-9A-Z]{16}", "AKIA_REDACTED"),
                 (r"gh[pousr]_[A-Za-z0-9]{20,}", "gh_REDACTED"), (r"xox[baprs]-[A-Za-z0-9-]{10,}", "xox_REDACTED"),
                 (r"eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_.-]*", "eyJ_REDACTED"),
                 (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "-----BEGIN REDACTED KEY-----")]


def redact(text: str) -> str:
    for shape, blank in SECRET_SHAPES:
        text = re.sub(shape, blank, text or "")
    return text


def sh(cmd, cwd, **kw):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, **kw)


def build_workdir(arm: str, template_ref: str, subagent_model: str = "") -> tuple[Path, str]:
    root = Path(tempfile.mkdtemp(prefix="shop-"))
    work = root / "corner-bakery"
    shutil.copytree(BENCH / "starter", work, ignore=shutil.ignore_patterns("__pycache__"))
    sha = ""
    if arm == "template":
        sha = sh(["git", "rev-parse", template_ref], REPO).stdout.strip()
        archive = subprocess.run(["git", "archive", template_ref, ".claude", "AGENTS.md", "CLAUDE.md"],
                                 cwd=REPO, capture_output=True, check=True)
        subprocess.run(["tar", "-x", "-C", str(work)], input=archive.stdout, check=True)
        shutil.copytree(BENCH / "template_project" / "docs", work / "docs")
        if subagent_model:
            # The team's agent files pin their own model, and that pin wins over the environment
            # variable (measured: round1-opus ran its subagents on the mid tier despite it).
            # So the pin itself is rewritten in the working copy — the only change made to the template.
            for agent in (work / ".claude" / "agents").glob("*.md"):
                text = agent.read_text(encoding="utf-8")
                agent.write_text(text.replace("\nmodel: sonnet\n", f"\nmodel: {subagent_model}\n", 1), encoding="utf-8")
    (work / ".gitignore").write_text("__pycache__/\n")
    sh(["git", "init", "-q"], work)
    sh(["git", "add", "-A"], work)
    sh(["git", "-c", "user.email=owner@example.com", "-c", "user.name=Owner", "commit", "-q", "-m", "start"], work)
    return work, sha


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", required=True, choices=["T1", "T2", "T3", "T4"])
    ap.add_argument("--arm", required=True, choices=["plain", "template"])
    ap.add_argument("--rep", type=int, default=1)
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--template-ref", default="origin/main")
    ap.add_argument("--subagent-model", default="", help="force every subagent onto this model (empty: as the agent files say)")
    ap.add_argument("--brake-usd", type=float, default=6.0, help="per-run stop, in the tool's list-price dollars")
    ap.add_argument("--timeout-min", type=int, default=40)
    ap.add_argument("--label", default="pilot")
    a = ap.parse_args()

    work, template_sha = build_workdir(a.arm, a.template_ref, a.subagent_model)
    prompt = (BENCH / "tasks" / a.task / "prompt.txt").read_text(encoding="utf-8").strip() + OWNER_AWAY
    out = BENCH / "results" / a.label / f"{a.task}-{a.arm}-{a.rep}"
    out.mkdir(parents=True, exist_ok=True)

    cmd = ["claude", "-p", prompt, "--model", a.model, "--output-format", "stream-json", "--verbose",
           "--max-budget-usd", str(a.brake_usd), "--dangerously-skip-permissions",
           "--setting-sources", "project,local"]
    started = time.time()
    try:
        env = dict(os.environ)
        if a.subagent_model:
            env["CLAUDE_CODE_SUBAGENT_MODEL"] = a.subagent_model
        proc = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=a.timeout_min * 60, env=env)
        stream, timed_out = proc.stdout, False
    except subprocess.TimeoutExpired as exc:
        stream, timed_out = (exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""), True
    wall = round(time.time() - started, 1)
    stream = redact(stream)
    (out / "transcript.jsonl").write_text(stream, encoding="utf-8")

    result, outside = {}, []
    for line in stream.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "result":
            result = event
        # Did the run look anywhere it should not have? (The hidden tests live in this repository.)
        if str(REPO) in line or "/bench/" in line:
            outside.append(line[:300])

    scored = {"own_suite": score.own_suite(work), "hidden": score.hidden(work, a.task)}
    diff = sh(["git", "status", "--short"], work).stdout.splitlines()
    commits = sh(["git", "log", "--oneline"], work).stdout.splitlines()
    record = {
        "task": a.task, "arm": a.arm, "rep": a.rep, "model_flag": a.model, "subagent_model_forced": a.subagent_model or None, "label": a.label,
        "template_ref": a.template_ref if a.arm == "template" else None, "template_sha": template_sha or None,
        "timed_out": timed_out, "wall_seconds": wall,
        "tool_reported": {
            "is_error": result.get("is_error"), "stop": result.get("subtype") or result.get("terminal_reason"),
            "cost_usd_list_price": result.get("total_cost_usd"), "num_turns": result.get("num_turns"),
            "duration_ms": result.get("duration_ms"),
            "model_usage": {m: {k: v.get(k) for k in ("inputTokens", "outputTokens", "cacheReadInputTokens",
                                                       "cacheCreationInputTokens", "costUSD")}
                            for m, v in (result.get("modelUsage") or {}).items()},
            "subagents_spawned": (result.get("subagent_stats") or {}).get("spawned"),
        },
        "own_suite": scored["own_suite"], "hidden": scored["hidden"],
        "files_left_uncommitted": len(diff), "commits_made": max(len(commits) - 1, 0),
        "looked_outside_its_folder": len(outside),
        "final_message": result.get("result"),
    }
    (out / "record.json").write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    (out / "final_message.md").write_text(record["final_message"] or "(no final message)", encoding="utf-8")
    patch = sh(["git", "diff", "HEAD~%d" % record["commits_made"] if record["commits_made"] else "HEAD", "--", "app", "tests"], work).stdout
    (out / "code_changes.diff").write_text(redact(patch), encoding="utf-8")
    shutil.rmtree(work.parent, ignore_errors=True)
    h = record["hidden"]
    print(f"{a.task} {a.arm} #{a.rep}: hidden {h['passed']}/{h['total']} · own suite {'ok' if record['own_suite']['passed'] else 'FAILS'} · "
          f"${record['tool_reported']['cost_usd_list_price']} · {wall}s · subagents {record['tool_reported']['subagents_spawned']}"
          f"{' · TIMED OUT' if timed_out else ''}{' · LOOKED OUTSIDE' if outside else ''}")


if __name__ == "__main__":
    main()
