# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Per the documentation conventions: completed phases get ONE summary line —
     full detail lives in docs/changelog.md. -->

**Last Updated:** December 21, 2026 (v3.7.1 released; Claude Code and Codex scored the same on 29 of 30 parity checks. v3.7.0 — a short core: always-loaded text cut from about 6,900 words to about 1,150; an everyday change now costs 1.48× a plain run, was 2.79×)
**Project Start:** April 2026

---

## Completed phases

One line each — the full story is in `docs/changelog.md`.

- ✅ **Phase 1 — Template Foundation** (Apr 2026): shared workflow layer plus Claude Code, Codex, and Copilot adapters; core workflows
- ✅ **Phase 2 — Context & Onboarding** (Apr 2026): `put-me-in-context` briefing workflow; bus-factor positioning in the README
- ✅ **Phase 3 — Modernization on Open Standards** (Jul 2026): `AGENTS.md` canonical, workflows as Agent Skills, agents as real subagents, team expanded, welcome hook
- ✅ **Phase 4 — Best-on-Market Round** (Jul 2026): `build-next` loop, save points, `adopt-project`, house rules + auto-maintained decision log, founder UX; category anti-goals documented
- ✅ **Phase 6 — Token-Efficiency Round** (Jul 2026, v2.2.0): cost-tiered AI team, AI budget as a house rule, leaner workflow reads, README cost guidance
- ✅ **Phase 7 — Night Shift** (Jul 2026, v2.3.0): `owner-proxy` deputy (doc-derived authority), `/night-shift` with strict build lane + permissive prep lane, permissions preset, morning briefings — *experimental pending real-user nights*
- ✅ **Phase 8 — The Impact Test** (Jul 2026, v2.4.0): ASSUME verdict — cheap reversible questions settled on evidence or flagged assumptions; PARK reserved for owner-level, expensive-if-wrong questions
- ✅ **Phase 9 — Earning Trust** (Jul 2026, v2.5.0): supervised first night (rehearsal), morning ratification ritual, accept-rate scorecard with honesty gate; reversals become proxy precedent; scheduled nights rejected
- ✅ **Phase 10 — Projects That Keep Up** (Jul 2026, v2.6.0): `/template-update` skill — three-way comparison against the `.claude/template-version` stamp; template-owned files update, customizations ask, project content never touched
- ✅ **Phase 11 — The Real Night** (Aug 2026, v2.7.0): orchestrator on `night/<date>` branch delegating to tiered builders (`builder` agent, delegation matrix); BRANCH verdict — expensive-but-containable calls implemented on feature branches, merge = ratify; absence windows earned by scorecard; adaptive throttle; zero-questions rule — driven by field feedback from real nights
- ✅ **Phase 12 — The Second Brain Grows Up** (Aug 2026, v2.8.0): hub-and-spoke doc overflow, `docs/reference/` shelf, decision-log lifecycle; versioned structural migrations (`.claude/migrations/`) executed by `/template-update` via the builder under zero-loss verification; standing rule — no structure change ships without its migration
- ✅ **Phase 15 — The Evidence Layer** (Sep 2026, v3.1.0): inferred engineering profile, questions only when warranted, ROUTINE / LOAD-BEARING / IRREVERSIBLE change tiers with deterministic triggers, evidence gates with provenance, protected governance class, content-is-data, fitness-for-intended-use go-live with the ceiling flag; executable canonical cases; kill criterion recorded
- ✅ **Phase 14 — The Portfolio Brain** (Aug 2026, v3.0.0): portfolio mode (`projects/<name>/` self-contained brains, root standards + index, flat context cost), `/add-project` owner-present conversion, project-scoped nights with the multi-project rung, conservative migration (single-project repos unchanged)
- ✅ **Phase 16 — The Governed Team** (Nov 2026, v3.3.0): cost-and-evidence ledger (`docs/ledger.md`, tokens per delegated agent, labelled a lower bound) and an owner-approved staffing plan with hire cards, cap five, dismissal built in; round table rejected on evidence — outcome of a four-track market study
- ✅ **Phase 17 — The Fleet Loop, steps 1–3** (Nov–Dec 2026, v3.4.0–v3.6.0): field reports from projects back to the template; daytime orchestration for multi-story features and a challenge round (`challenger`, the seventh agent) on load-bearing work — round table still rejected; learned skills, bounded so they can never touch a check
- ✅ **Phase 13 — Self-Equipping Nights** (Aug 2026, v2.9.0): browser-verified UI flows via conditional `webapp-testing` hook; vendor-official trusted sources (Anthropic / OpenAI / GitHub, per assistant); capability preflight while the owner is awake; mid-night provisioning under the four-part test, smoke-tested, morning-ratified; decision-card briefings — earned by owner field evidence from real nights

---

## Current Phase

### 🚀 Phase 5: Distribution (IN PROGRESS)
**Status:** Plugin shipped and v2.2.0 released; visibility work remains

<!-- Statusline contract: keep "(IN PROGRESS)" on the active phase heading —
     .claude/statusline.sh reads it to display the current phase. -->

**Completed:**
- ✅ Plugin + marketplace packaging (`.claude-plugin/`) with versioned updates; CI validation on every push
- ✅ v2.2.0 through v2.4.0 tagged and released (via the create-release Actions helper)
- ✅ Product consolidation: BuildWithClaude deprecated; beginner on-ramp absorbed as `docs/start_here_with_claude.md`

**Next (manual steps for the owner):**
- ✅ v3.2.3 merged, tagged and released (2026-11-28)
- ✅ v3.3.0 merged, tagged and released (2026-11-29)
- ✅ v3.4.0 merged, tagged and released (2026-11-29)
- ✅ v3.5.0 merged, tagged and released (2026-11-30)
- ✅ v3.6.0 merged, tagged and released (2026-12-01)
- ✅ Benchmark round 1 run and published (2026-12-01) — no gain in correctness on small tasks, 2.4× to 9.4× the cost
- ✅ Core slimmed (v3.7.0): an everyday change 2.79× → 1.48× a plain run; the team still starts where it should
- ✅ Benchmark rounds 2–4 run and published on the `bench` branch (multi-session memory, defects, corrections)
- ✅ v3.7.0 rebuilt on the results: checks at the gate, lessons file, hire cards and daytime ledger removed
- ✅ v3.7.0 and v3.7.1 released (v3.7.1: defects from an outside review)
- ✅ Parity suite: Claude Code and Codex equal on 29 of 30 checks; night shift and Codex's launch reviewer not measured
- **Measure what is still unmeasured:** a large project, a correction the owner never spells out, the night shift
- *Paused until then:* the verification record in `/go-live` and scheduled runs (fleet-loop steps 5 and 6)
- **Watch the first twenty learned skills in real projects** — fewer than half used a second time, or one found weakening a check, and the feature goes
- **Turn field reports on across the owner's projects**: run `/template-update` in each, add `Field reports: send without asking` to its house rules — the fleet is the template's only real-world evidence, and until now none of it came back
- **Read the field reports for one line:** did a lesson ever have to be given twice?
- Publish a benchmark of the template against a plain single agent on the same tasks (cost and result) — the template still has no outcome numbers of its own
- Archive the BuildWithClaude repository on GitHub (Settings → Archive) after merging its deprecation README
- Mark this repo as a Template repository (Settings → Template repository)
- Record a short demo GIF for the README (fresh clone → welcome → /start → team reveal)
- Submit the plugin to `anthropics/claude-plugins-community` for marketplace discovery (see the prepared submission package)
- **Get 5 real non-technical users through /start and a second session** — the next feature round should be driven by what they hit, not by new ideas. *Honest note (2026-09-10): this line has stood since July while six releases were driven by autonomous runs from a technical operator, and the distribution steps above it are still unchecked. The priority holds — but only if the steps that produce those users actually happen before the next internal refinement round.*

**Later candidates:**
- Example filled-in project docs (to show what a real setup looks like)
- Contribution guide
- Optional MCP server suggestions (`.mcp.json`) for common business needs
- Cross-tool smoke-test checklist per release (verify skill discovery in Copilot and Codex)
