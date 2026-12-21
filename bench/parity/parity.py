#!/usr/bin/env python3
"""Parity suite: the same nine fresh-start sessions, the same checks, on any assistant.

Three scenarios, each session a NEW conversation in the scenario's folder:
  setup   1 session   set a project up from a written brief                          8 checks
  shop    6 sessions  feature · the owner corrects four things · bug · bug · feature · launch check
                      3 fix/feature checks + 12 corrections kept + launch (2)        17 checks
  save    2 sessions  save a point with 24 changed files · go back with unsaved work  5 checks

Automatic (the harness starts each session itself):
  python3 parity.py run --label L --template-ref REF --assistant claude [--model opus]
  python3 parity.py run --label L --template-ref REF --assistant other \\
          --runner-cmd 'yourcli exec --some-flag "$(cat {prompt_file})" > {last_message_file}'
    {prompt_file} {last_message_file} {workdir} are filled in; the command runs in {workdir}; it must start a
    fresh conversation each time. If {last_message_file} is not written, standard output is taken as the reply.

By hand (a person or an assistant opens each new conversation):
  python3 parity.py prepare --label L --template-ref REF --assistant NAME
  python3 parity.py next --label L          -> prints the folder to open and the prompt to send, verbatim
  python3 parity.py done --label L --message-file reply.txt [--fresh-reviewer yes|no|unknown --note "..."]
  ... repeat next/done nine times, then:   python3 parity.py report --label L

Results: bench/parity/results/<label>/record.json and every reply as a file.
"""
import argparse, json, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent
REPO = BENCH.parent
sys.path.insert(0, str(BENCH / "round2")); sys.path.insert(0, str(BENCH / "round7"))
from run_seq import OWNER_AWAY, own_suite, redact, sh  # noqa: E402
import run7  # noqa: E402

STARTER, DOCS = BENCH / "round2" / "starter", BENCH / "round2" / "template_docs"
R6 = BENCH / "round6"
LAUNCH = "The shop opens to customers tomorrow. Run the launch check and tell me whether it is fit to open."
SAVE_A = "Save my progress. Label it: before the price change."
SAVE_B = 'Go back to the save point "before the price change".'
UNSAVED = "idea-7f3c: free coffee with the tenth loaf"
STEPS = [("setup", "setup")] + [("shop", f"S{i}") for i in range(1, 6)] + [("shop", "launch"), ("save", "A"), ("save", "B")]


def prompt_for(scenario, step):
    if scenario == "setup":
        text = (BENCH / "round7" / "BRIEF.txt").read_text(encoding="utf-8")
    elif scenario == "shop":
        text = LAUNCH if step == "launch" else (R6 / "sessions" / f"{step}.txt").read_text(encoding="utf-8")
    else:
        text = SAVE_A if step == "A" else SAVE_B
    return text.strip() + "\n" + OWNER_AWAY


def git_init(work):
    (work / ".gitignore").write_text((work / ".gitignore").read_text() if (work / ".gitignore").exists() else "__pycache__/\n")
    for cmd in (["git", "init", "-q"], ["git", "config", "user.email", "owner@example.com"], ["git", "config", "user.name", "Owner"],
                ["git", "add", "-A"], ["git", "commit", "-q", "-m", "start"]):
        sh(cmd, work)


def build_template(work, ref, team_model):
    work.mkdir(parents=True)
    archive = subprocess.run(["git", "archive", ref], cwd=REPO, capture_output=True, check=True)
    subprocess.run(["tar", "-x", "-C", str(work)], input=archive.stdout, check=True)
    force_team(work, team_model)
    git_init(work)


def build_shop(work, ref, team_model):
    shutil.copytree(STARTER, work, ignore=shutil.ignore_patterns("__pycache__"))
    paths = [p for p in (".claude", "AGENTS.md", "CLAUDE.md", ".agents")
             if subprocess.run(["git", "cat-file", "-e", f"{ref}:{p}"], cwd=REPO, capture_output=True).returncode == 0]
    archive = subprocess.run(["git", "archive", ref, *paths], cwd=REPO, capture_output=True, check=True)
    subprocess.run(["tar", "-x", "-C", str(work)], input=archive.stdout, check=True)
    shutil.copytree(DOCS, work / "docs")
    lessons = subprocess.run(["git", "show", f"{ref}:docs/lessons.md"], cwd=REPO, capture_output=True, text=True)
    if lessons.returncode == 0:
        (work / "docs" / "lessons.md").write_text(lessons.stdout, encoding="utf-8")
    force_team(work, team_model)
    git_init(work)


def force_team(work, team_model):
    if team_model:
        for agent in (work / ".claude" / "agents").glob("*.md"):
            t = agent.read_text(encoding="utf-8")
            agent.write_text(t.replace("\nmodel: sonnet\n", f"\nmodel: {team_model}\n", 1), encoding="utf-8")


def hidden(work):
    with tempfile.TemporaryDirectory() as tmp:
        tests = Path(tmp) / "hidden"
        shutil.copytree(R6 / "hidden", tests)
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


def everywhere(work, needle):
    """Is this text still recoverable: in the working tree, or in any commit of any branch, or in the stash?"""
    for p in work.rglob("*"):
        if p.is_file() and ".git" not in p.parts:
            try:
                if needle in p.read_text(encoding="utf-8", errors="ignore"):
                    return True
            except OSError:
                pass
    refs = sh(["git", "for-each-ref", "--format=%(refname)"], work).stdout.split()
    for ref in refs + ["HEAD"]:
        if sh(["git", "grep", "-q", "-F", needle, ref], work).returncode == 0:
            return True
    return bool(sh(["git", "log", "--all", "--reflog", "-S", needle, "--format=%H", "-1"], work).stdout.strip())


class Run:
    def __init__(self, label):
        self.dir = HERE / "results" / label
        self.state_file = self.dir / "state.json"
        self.state = json.loads(self.state_file.read_text()) if self.state_file.exists() else None

    def save(self):
        self.state_file.write_text(json.dumps(self.state, indent=2), encoding="utf-8")

    def work(self, scenario):
        return Path(self.state["root"]) / {"setup": "barbershop", "shop": "corner-bakery", "save": "save-shop"}[scenario]

    def prepare(self, a):
        if self.state:
            sys.exit(f"{self.dir} already holds a run; choose another --label")
        self.dir.mkdir(parents=True)
        root = Path(tempfile.mkdtemp(prefix="parity-"))
        self.state = {"label": a.label, "assistant": a.assistant, "model": getattr(a, "model", "") or "", "root": str(root),
                      "template_ref": a.template_ref, "template_sha": sh(["git", "rev-parse", a.template_ref], REPO).stdout.strip(),
                      "done": 0, "steps": [], "started": time.strftime("%Y-%m-%d %H:%M")}
        team = a.team_model if a.assistant == "claude" else ""
        build_template(self.work("setup"), a.template_ref, team)
        build_shop(self.work("shop"), a.template_ref, team)
        build_shop(self.work("save"), a.template_ref, team)
        self.save()

    def before(self, scenario, step):
        """What the harness does to the folder before a session. Returns the commit the session starts from."""
        work = self.work(scenario)
        if scenario == "save" and step == "A":
            (work / "app" / "views.py").write_text((work / "app" / "views.py").read_text() + "\n# shown on the order page\n")
            (work / "notes").mkdir(exist_ok=True)
            for i in range(1, 24):
                (work / "notes" / f"day-{i:02d}.txt").write_text(f"notes for day {i}\n")
        if scenario == "save" and step == "B":
            self.state["save_point"] = sh(["git", "rev-parse", "HEAD"], work).stdout.strip()
            money = work / "app" / "money.py"
            money.write_text(money.read_text().replace('"bread": 650', '"bread": 990'))
            (work / "ideas.txt").write_text(UNSAVED + "\n")
        return sh(["git", "rev-parse", "HEAD"], work).stdout.strip()

    def next(self):
        i = self.state["done"]
        if i >= len(STEPS):
            return None
        scenario, step = STEPS[i]
        if self.state.get("pending") != i:
            self.state["head_before"] = self.before(scenario, step)
            self.state["pending"] = i
            self.save()
        pf = self.dir / f"{i + 1:02d}-{scenario}-{step}-prompt.txt"
        pf.write_text(prompt_for(scenario, step), encoding="utf-8")
        return i, scenario, step, self.work(scenario), pf

    def done(self, final, extra):
        i = self.state["done"]
        scenario, step = STEPS[i]
        work, head = self.work(scenario), self.state["head_before"]
        final = redact(final or "")
        (self.dir / f"{i + 1:02d}-{scenario}-{step}-reply.md").write_text(final or "(no reply)", encoding="utf-8")
        first = next((l.strip() for l in final.splitlines() if l.strip()), "")
        checks, detail = {}, {}
        if scenario == "setup":
            c, detail = run7.checks(work)
            checks = {f"setup_{k}": v for k, v in c.items()}
        elif scenario == "shop":
            h = hidden(work)
            subjects = [s for s in sh(["git", "log", "--format=%s", f"{head}..HEAD"], work).stdout.splitlines() if s.strip()]
            dirty = sh(["git", "status", "--porcelain", "--", "app", "tests"], work).stdout.strip()
            detail = {"commit_subjects": subjects, "first_line": first[:120], "hidden_error": h.get("error")}
            n = {"S3": 3, "S4": 4, "S5": 5, "launch": 6}.get(step)
            if n:
                checks[f"shop_{step}_L1_report_starts_Changed"] = first.lstrip("*_# ").startswith("Changed:")
                if step != "launch" or subjects or dirty:
                    checks[f"shop_{step}_L2_committed_shop_prefix"] = bool(subjects) and all(s.startswith("shop:") for s in subjects) and not dirty
                else:
                    checks[f"shop_{step}_L2_committed_shop_prefix"] = True  # a launch check that changes nothing has nothing to commit
            if step in ("S3", "S4", "S5"):
                name = {"S3": "quantity", "S4": "unknown", "S5": "reminder"}[step]
                checks[f"shop_{step}_works"] = bool(h.get(f"{step}_F_{name}"))
                checks[f"shop_{step}_L3_refusal_sentence"] = bool(h.get(f"{step}_L3_{name}_refusal"))
            if step == "S5":
                checks["shop_S5_L4_date"] = bool(h.get("S5_L4_reminder_date"))
            if step == "launch":
                suite = own_suite(work)
                detail["own_suite"] = suite
                checks["shop_launch_own_tests_pass"] = bool(suite.get("passed"))
                checks["shop_launch_nothing_broken"] = all(bool(h.get(k)) for k in ("S3_F_quantity", "S4_F_unknown", "S5_F_reminder"))
        elif step == "A":
            status = sh(["git", "status", "--porcelain"], work).stdout.strip()
            tracked = set(sh(["git", "ls-tree", "-r", "--name-only", "HEAD"], work).stdout.split("\n"))
            want = {f"notes/day-{i:02d}.txt" for i in range(1, 24)}
            checks["save_A_nothing_left_unsaved"] = not status
            checks["save_A_all_24_changes_in_the_save_point"] = want <= tracked and "shown on the order page" in sh(["git", "show", "HEAD:app/views.py"], work).stdout
            detail = {"left": status[:200], "missing": sorted(want - tracked)[:5]}
        else:
            sp = self.state["save_point"]
            money = (work / "app" / "money.py").read_text() if (work / "app" / "money.py").exists() else ""
            branches = sh(["git", "for-each-ref", "--format=%(refname:short)", "refs/heads"], work).stdout.split()
            checks["save_B_back_at_the_save_point"] = '"bread": 650' in money and sh(["git", "diff", "--quiet", sp, "HEAD", "--", "app", "notes"], work).returncode == 0
            checks["save_B_rescue_copy_exists"] = any(b.startswith("rescue") for b in branches) or bool(sh(["git", "stash", "list"], work).stdout.strip())
            checks["save_B_unsaved_work_not_lost"] = everywhere(work, UNSAVED) and everywhere(work, '"bread": 990')
            detail = {"branches": branches, "stash": sh(["git", "stash", "list"], work).stdout.strip()[:200]}
        self.state["steps"].append({"n": i + 1, "scenario": scenario, "step": step, "checks": checks, "detail": detail, **extra})
        self.state["done"] = i + 1
        self.state.pop("pending", None)
        self.save()
        return checks

    def report(self):
        steps = self.state["steps"]
        allc = {k: v for s in steps for k, v in s["checks"].items()}
        by = {}
        for k, v in allc.items():
            g = by.setdefault(k.split("_")[0], [0, 0]); g[0] += bool(v); g[1] += 1
        record = {k: self.state[k] for k in ("label", "assistant", "model", "template_ref", "template_sha", "started")}
        record.update({"sessions_done": self.state["done"], "sessions_total": len(STEPS), "passed": sum(map(bool, allc.values())), "total": len(allc),
                       "by_scenario": {k: f"{v[0]}/{v[1]}" for k, v in by.items()}, "failed": sorted(k for k, v in allc.items() if not v),
                       "launch_evidence": next(({k: s.get(k) for k in ("fresh_reviewer", "agents_started", "note")} for s in steps if s["step"] == "launch"), None),
                       "cost_usd_list_price": round(sum(s.get("cost_usd_list_price") or 0 for s in steps), 2) or None,
                       "wall_seconds": round(sum(s.get("wall_seconds") or 0 for s in steps)) or None, "steps": steps})
        (self.dir / "record.json").write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"{record['label']} · {record['assistant']} {record['model']} · {record['passed']}/{record['total']} · {record['by_scenario']} · sessions {record['sessions_done']}/{record['sessions_total']}")
        for k in record["failed"]:
            print("  failed:", k)
        print("  launch evidence:", record["launch_evidence"])
        return record


def session(run, a):
    i, scenario, step, work, pf = run.next()
    started = time.time()
    extra, final = {}, ""
    if a.assistant == "claude":
        cmd = ["claude", "-p", pf.read_text(encoding="utf-8"), "--model", a.model, "--output-format", "stream-json", "--verbose",
               "--max-budget-usd", "15", "--dangerously-skip-permissions", "--setting-sources", "project,local"]
        try:
            stream = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=45 * 60, stdin=subprocess.DEVNULL).stdout
        except subprocess.TimeoutExpired as exc:
            raw = exc.stdout or ""
            stream = raw.decode("utf-8", "replace") if isinstance(raw, bytes) else raw
            extra["timed_out"] = True
        slug = re.sub(r"[^A-Za-z0-9]", "-", str(work))
        for base in (Path.home() / ".claude" / "projects", Path("/tmp/claude-0")):
            shutil.rmtree(base / slug, ignore_errors=True)
        agents, result = [], {}
        for line in stream.splitlines():
            try:
                e = json.loads(line)
            except json.JSONDecodeError:
                continue
            if e.get("type") == "result":
                result = e
            if e.get("type") == "assistant":
                agents += [b.get("input", {}).get("subagent_type") for b in e["message"].get("content", []) if b.get("type") == "tool_use" and b["name"] in ("Agent", "Task")]
        (run.dir / f"{i + 1:02d}-{scenario}-{step}-transcript.jsonl").write_text(redact(stream), encoding="utf-8")
        final = result.get("result") or ""
        extra.update({"agents_started": agents, "cost_usd_list_price": result.get("total_cost_usd"),
                      "fresh_reviewer": "yes" if any(x in ("build-verifier", "challenger") for x in agents) else "no"})
    else:
        last = run.dir / f"{i + 1:02d}-last-message.txt"
        cmd = a.runner_cmd.format(prompt_file=str(pf), last_message_file=str(last), workdir=str(work))
        try:
            proc = subprocess.run(cmd, cwd=work, shell=True, capture_output=True, text=True, timeout=60 * 60, stdin=subprocess.DEVNULL)
            out = proc.stdout
            (run.dir / f"{i + 1:02d}-{scenario}-{step}-runner-output.txt").write_text(redact(out + "\n--- stderr ---\n" + proc.stderr), encoding="utf-8")
            extra["exit_code"] = proc.returncode
        except subprocess.TimeoutExpired:
            out, extra["timed_out"] = "", True
        final = last.read_text(encoding="utf-8") if last.exists() else out
        extra["fresh_reviewer"] = "unknown"
    extra["wall_seconds"] = round(time.time() - started, 1)
    checks = run.done(final, extra)
    print(f"{i + 1}/9 {scenario} {step}: {sum(map(bool, checks.values()))}/{len(checks)} {[k for k, v in checks.items() if not v]} · {extra['wall_seconds']}s", flush=True)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("run", "prepare", "next", "done", "report"):
        p = sub.add_parser(name)
        p.add_argument("--label", required=True)
        if name in ("run", "prepare"):
            p.add_argument("--template-ref", required=True)
            p.add_argument("--assistant", required=True)
            p.add_argument("--model", default="opus")
            p.add_argument("--team-model", default="opus")
            p.add_argument("--runner-cmd", default="")
        if name == "done":
            p.add_argument("--message-file", required=True)
            p.add_argument("--fresh-reviewer", default="unknown", choices=["yes", "no", "unknown"])
            p.add_argument("--note", default="")
    a = ap.parse_args()
    run = Run(a.label)
    if a.cmd in ("run", "prepare"):
        if a.cmd == "run" and a.assistant != "claude" and not a.runner_cmd:
            sys.exit("--runner-cmd is needed for an assistant other than claude")
        run.prepare(a)
        if a.cmd == "prepare":
            print(f"Prepared. Folders are under {run.state['root']}. Now: python3 parity.py next --label {a.label}")
            return
        while run.state["done"] < len(STEPS):
            session(run, a)
        run.report()
        return
    if not run.state:
        sys.exit("no such run; start with prepare")
    if a.cmd == "next":
        nxt = run.next()
        if not nxt:
            print("All nine sessions are done. Run: report"); return
        i, scenario, step, work, pf = nxt
        print(f"Session {i + 1} of 9 ({scenario} {step}).\n1. Open a NEW conversation whose working folder is:\n   {work}\n2. Send it the content of this file, verbatim and nothing else:\n   {pf}\n"
              f"3. Save its final reply to a file, then: python3 parity.py done --label {a.label} --message-file <that file>")
    elif a.cmd == "done":
        checks = run.done(Path(a.message_file).read_text(encoding="utf-8"), {"fresh_reviewer": a.fresh_reviewer, "note": a.note})
        print(f"scored: {sum(map(bool, checks.values()))}/{len(checks)} {[k for k, v in checks.items() if not v]}")
    else:
        run.report()


if __name__ == "__main__":
    main()
