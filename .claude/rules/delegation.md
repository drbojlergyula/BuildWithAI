---
paths:
  - ".claude/skills/night-shift/**"
  - ".claude/skills/build-next/orchestration.md"
  - ".claude/agents/**"
---

# Delegation, model tiers, and autonomous work

Opened when work is handed to an agent, when a model tier is being chosen, or when a session runs without the owner. Not needed for everyday work done in place.

**The team is cost-tiered.** `spec-reviewer`, `build-verifier`, `research-analyst`, `builder`, and `challenger` do routine work and are meant to run on a mid-tier model; `project-advisor` and `owner-proxy` deserve your strongest model, because judgment is what is worth paying for.

**The delegation matrix** (used by the `night-shift` orchestrator, and good guidance any time work is delegated). Tiers are model *classes*, not product names, so the matrix survives model generations:

| Tier | Work | Anthropic (Claude Code enforces via agent `model`) | OpenAI-class (Codex / Copilot guidance) |
|---|---|---|---|
| Expert | architecture, orchestration, proxy rulings | your strongest model (`inherit`) | your strongest reasoning model, high effort |
| Senior | complex stories, hard debugging | newest Opus (`opus`) | a strong reasoning model |
| Junior | routine stories, QA, research, most building | Sonnet (`sonnet`) | a mid-tier model |
| Practitioner | mechanical edits, boilerplate | Sonnet too — Haiku is deliberately not used: a wrong cheap edit that slips past review costs more than the savings; truly mechanical work is done in place rather than delegated | mid or small — small only for truly mechanical work |

Codex and Copilot cannot switch models per task inside one session: honour the tier by running the session at the model class matching the night's dominant tier, or split the work across sessions by tier. A task smaller than its own handoff packet is done in place, never delegated.

**`night-shift` works in every assistant.** Claude Code runs it as a true orchestrator — `builder` and `owner-proxy` as subagents with fresh contexts; every other assistant plays the roles itself, sequentially: adopt `builder` for each delegated story (packet in, evidence-backed report out), adopt `owner-proxy` for each ruling — bound by the ruling exactly as if a separate agent had issued it. **Say what that is honestly:** adopting `build-verifier` in the session that built the code is role discipline, not fresh-context verification — the verifier's report labels its context (`isolated` or `same-session role`), and only isolated or CI evidence counts as independent at go-live. The checks are still worth running; the label keeps the claim accurate. All night work lives on the `night/<date>` branch in every tool; the branch name is the night-mode marker. Approval mechanics are per-tool (the skill's preflight covers Claude Code permission modes, Codex approval modes, and Copilot tool approvals), tool provisioning follows the vendor-official trusted-sources rule (`.claude/rules/trusted-sources.md` — Anthropic in Claude Code, OpenAI in Codex, GitHub in Copilot), and where native agent memory is unavailable, the proxy's tagged rulings in `docs/decisions.md` serve as its memory.

**Owner-driven vs. autonomous.** `save-point`, `update-docs-and-commit`, `go-back`, `night-shift` and `add-project` exist for an owner steering the session turn by turn. During an autonomous run, follow their *outcomes* — commit often, keep the docs and decision log current — without stopping to invoke them; loading a skill that tells you to do what you are already doing costs context and gains nothing.
