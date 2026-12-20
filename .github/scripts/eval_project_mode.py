#!/usr/bin/env python3
"""The missing eval: does the toolkit still validate once it is a real project?

The template used to validate itself only *as a template* — never as the thing
it produces. Every project born from it therefore went red on its first push:
/start deletes the sentinel the validator demanded, and adding your own agent
failed the roster checks.

This eval simulates a finished project on a throwaway copy and asserts the
validator is happy:

  * the sentinel is gone (what /start does) — or there is no root spec at all
    (portfolio mode keeps every spec under projects/<name>/docs/)
  * the project added its own skill and its own agent
  * CLAUDE.md is deleted (a Codex-only project keeps AGENTS.md as canonical)

Plus negative controls, so "passing" cannot mean "checks are switched off":
a genuinely broken skill and a lost handoff contract must still fail, in both
modes.

The eval runs in the template AND in every project that keeps the template's CI,
so each control must mean the same thing whichever mode the repo it runs in is
in. Measured why (v3.2.3): control 4 assumed the repo was the template; in a
finished project it ran project mode, a template-only check was skipped, and the
eval failed in every repo that had left template mode — the repos it exists for.
Control 6 therefore runs this eval itself against a project-mode copy and a
portfolio-mode copy.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SENTINEL = "template-state: untouched-example"  # active only as "<!-- " + SENTINEL at the start of a line
NESTED = "BUILDWITHAI_EVAL_NESTED"  # set when control 6 runs this eval on a copy


LEARNED_OK = ("---\nname: learned-add-product-type\ndescription: How this project adds a product type.\n---\n\n"
              "1. Add the type to the catalogue.\n2. Add its price rule.\n3. Run the proof command.\n")


def run(script: Path, env=None):
    proc = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, env=env)
    return proc.returncode, (proc.stdout + proc.stderr).strip()


def run_validator(repo: Path):
    return run(repo / ".github/scripts/validate_template.py")


def copy_repo(name: str) -> Path:
    dest = Path(tmp) / name
    shutil.copytree(ROOT, dest, symlinks=True, ignore=shutil.ignore_patterns(".git"))
    return dest


def is_template(repo: Path) -> bool:
    spec = repo / "docs" / "project_spec.md"
    return spec.is_file() and SENTINEL in spec.read_text(encoding="utf-8")


def make_project(repo: Path):
    """Turn a copy into what a real project looks like after /start."""
    spec = repo / "docs" / "project_spec.md"
    if spec.is_file():  # portfolio repos have no root spec — nothing to strip
        text = spec.read_text(encoding="utf-8")
        spec.write_text("\n".join(l for l in text.splitlines() if SENTINEL not in l), encoding="utf-8")

    agent = repo / ".claude" / "agents" / "invoice-parser.md"
    agent.write_text("---\nname: invoice-parser\ndescription: Parses supplier invoices.\n---\n\nYou parse invoices.\n",
                     encoding="utf-8")

    skill_dir = repo / ".claude" / "skills" / "import-invoices"
    skill_dir.mkdir(parents=True, exist_ok=True)
    (skill_dir / "SKILL.md").write_text("---\nname: import-invoices\ndescription: Import a batch of invoices.\n---\n\n# Import invoices\n",
                                        encoding="utf-8")

    # A project that has learned one recipe of its own (.claude/rules/team.md).
    learned_dir = repo / ".claude" / "skills" / "learned-add-product-type"
    learned_dir.mkdir(parents=True, exist_ok=True)
    (learned_dir / "SKILL.md").write_text(LEARNED_OK, encoding="utf-8")

    (repo / "CLAUDE.md").unlink(missing_ok=True)


def make_portfolio(repo: Path):
    """Turn a copy into a portfolio repo: no root docs/, specs live per project."""
    docs = repo / "docs"
    if docs.is_dir():
        target = repo / "projects" / "demo" / "docs"
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(docs), str(target))
        spec = target / "project_spec.md"
        if spec.is_file():
            text = spec.read_text(encoding="utf-8")
            spec.write_text("\n".join(l for l in text.splitlines() if SENTINEL not in l), encoding="utf-8")
    (repo / "portfolio_status.md").write_text("# Portfolio status\n\n| Project | Phase |\n|---|---|\n| demo | building |\n",
                                              encoding="utf-8")


def lose_contract(repo: Path) -> bool:
    """Remove the verifier's NOT VERIFIABLE verdict. False if there is no verifier to break."""
    verifier = repo / ".claude" / "agents" / "build-verifier.md"
    if not verifier.is_file():
        return False
    text = verifier.read_text(encoding="utf-8")
    if "NOT VERIFIABLE" not in text:
        return False
    verifier.write_text(text.replace("NOT VERIFIABLE", "NOT CHECKED"), encoding="utf-8")
    return True


failures, notes = [], []
with tempfile.TemporaryDirectory() as tmp:
    source_mode = "template" if is_template(ROOT) else "project"

    # 1. The repo as it stands validates, in the mode it is actually in.
    #    (In the template this is "template mode passes untouched"; in a project
    #    it is "the project passes as itself" — forcing template mode on a project
    #    copy would fail it for owning agents the template's roster never names.)
    code, out = run_validator(copy_repo("as-is"))
    if code != 0:
        failures.append(f"the repo should validate as it stands ({source_mode} mode), got exit {code}:\n{out}")
    elif f"{source_mode} mode" not in out:
        failures.append(f"expected {source_mode} mode, validator reported: {out}")

    # 2. Project mode must pass: no sentinel, own agent, own skill, no CLAUDE.md.
    project = copy_repo("project")
    make_project(project)
    code, out = run_validator(project)
    if code != 0:
        failures.append("a finished project must validate — the template must never fail a project "
                        f"for owning its docs and its team. Exit {code}:\n{out}")
    elif "project mode" not in out:
        failures.append(f"project not detected as project mode: {out}")

    # 3. Negative control: real breakage must still fail, in project mode too.
    broken = copy_repo("broken")
    make_project(broken)
    (broken / ".claude" / "skills" / "import-invoices" / "SKILL.md").write_text("no frontmatter here\n",
                                                                               encoding="utf-8")
    code, _ = run_validator(broken)
    if code == 0:
        failures.append("negative control passed — a skill without frontmatter must fail even in project mode")

    # 3b. Negative controls for learned skills: a session may write these itself,
    #     so their machine-checkable bounds must fail in project mode too — a
    #     recipe that grants itself a tool, and one that has outgrown its limit.
    for label, text, expect in (
        ("grants itself a tool", LEARNED_OK.replace("description:", "allowed-tools: Bash(rm:*)\ndescription:"), "may not carry"),
        ("is over the size limit", LEARNED_OK + "\n".join(f"{i}. step" for i in range(4, 80)) + "\n", "the limit is"),
    ):
        bad = copy_repo("learned-" + label.split()[0])
        make_project(bad)
        (bad / ".claude" / "skills" / "learned-add-product-type" / "SKILL.md").write_text(text, encoding="utf-8")
        code, out = run_validator(bad)
        if code == 0 or expect not in out:
            failures.append(f"negative control passed — a learned skill that {label} must fail in project mode:\n{out}")

    # 3c. Negative controls for missing parts and for the mode marker: each was
    #     once accepted (found by an outside review, 2026-12-20).
    def drop(rel):
        def go(repo):
            target = repo / rel
            shutil.rmtree(target) if target.is_dir() else target.unlink()
        return go
    for label, breakit, expect in (
        ("has lost the setup workflow", drop(".claude/skills/start"), "lists the skill 'start'"),
        ("has lost the welcome script", drop(".claude/hooks/session-start.sh"), "session-start.sh, which does not exist"),
        ("has lost a rule the core points to", drop(".claude/rules/house-rules.md"), "house-rules.md, which does not exist"),
    ):
        if not (ROOT / ".claude" / "skills" / "start").is_dir():
            notes.append(f"missing-part control skipped: this repo {label} already")
            continue
        bad = copy_repo("missing-" + label.split()[-1])
        breakit(bad)
        code, out = run_validator(bad)
        if code == 0 or expect not in out:
            failures.append(f"negative control passed — a repo that {label} must fail:\n{out}")
    prose = copy_repo("marker-in-prose")
    make_project(prose)
    spec_file = prose / "docs" / "project_spec.md"
    if spec_file.is_file():
        spec_file.write_text(spec_file.read_text(encoding="utf-8") + "\nWe removed " + SENTINEL + " yesterday.\n", encoding="utf-8")
        code, out = run_validator(prose)
        if code != 0 or "project mode" not in out:
            failures.append(f"a project whose spec only mentions the marker in a sentence must stay in project mode:\n{out}")

    # 4 + 5. Negative controls for the handoff contract: a verifier that has lost
    #    its NOT VERIFIABLE verdict must fail — as the repo stands (4) and as a
    #    finished project (5). The output must name the token, so the control
    #    fails for the right reason, not an unrelated check.
    #    (A check only ever seen passing is an assumption wearing a green tick.)
    for label, prepare in (("as the repo stands", None), ("in project mode", make_project)):
        lost = copy_repo("lost-contract-" + ("as-is" if prepare is None else "project"))
        if prepare:
            prepare(lost)
        if not lose_contract(lost):
            notes.append(f"handoff-contract control skipped {label}: this repo has no build-verifier with the contract")
            continue
        code, out = run_validator(lost)
        if code == 0 or "NOT VERIFIABLE" not in out:
            failures.append(f"negative control passed — a verifier without the NOT VERIFIABLE verdict must fail {label}:\n{out}")

    # 6. The eval itself must pass once the repo has left template mode —
    #    as a finished project and as a portfolio repo with no root docs/.
    #    Runs once: the nested runs skip this step.
    if not os.environ.get(NESTED):
        env = {**os.environ, NESTED: "1"}
        for label, prepare in (("a finished project", make_project), ("a portfolio repo (no root docs/)", make_portfolio)):
            copy = copy_repo("self-" + prepare.__name__)
            prepare(copy)
            code, out = run(copy / ".github/scripts/eval_project_mode.py", env=env)
            if code != 0:
                failures.append(f"this eval must pass in {label}, got exit {code}:\n{out}")

for n in notes:
    print(f"  · {n}")

if failures:
    print(f"Project-mode eval FAILED ({len(failures)} problem(s)):\n")
    for f in failures:
        print(f"  ✗ {f}\n")
    sys.exit(1)

print("Project-mode eval passed: the repo validates as itself, a finished project validates, real breakage still "
      "fails, an out-of-bounds learned skill still fails" + ("" if notes else ", a lost handoff contract still fails") + ("" if os.environ.get(NESTED) else
      ", and this eval passes in project and portfolio mode") + ".")
