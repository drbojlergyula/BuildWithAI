---
name: build-next
description: Build the next feature from the plan — picks the next not-started story from the project status, assembles everything needed, implements it, proves it works, and records the result — with an independent check when the feature is finished. Use when the user says "build the next thing", "keep going", or names a story to build.
argument-hint: [story or feature to build (optional — defaults to the next one in the plan)]
---

# /build-next — From Plan to Working, Verified Feature

The bridge between the spec and reality. One command takes the next planned story, builds it, proves it works, and saves the progress. This is the daily rhythm of the project.

## Steps

1. **Pick the work.** If the user named a story or feature, use that. Otherwise read `docs/project_status.md` and propose the next Not Started item in the active phase, respecting the order. Confirm in one line: "Next up: *[story]* — build it?" and wait for a yes.
   **A whole feature?** If the owner named a feature or a phase holding two or more stories, this becomes a coordinated run: open `orchestration.md` (beside this file) and follow Part 1 — run plan, one yes, then one builder at a time. A single story stays on the steps below.

2. **Assemble the context packet.** Before writing any code, gather — briefly, not exhaustively:
   - The user stories and acceptance criteria for this feature from `docs/project_spec.md`
   - The relevant constraints from `docs/architecture.md` (components, routes, data touched)
   - `docs/house_rules.md` — the non-negotiables
   - Any related entries in `docs/decisions.md`
   - The change's **tier** per `.claude/rules/engineering.md` — ROUTINE, LOAD-BEARING, or IRREVERSIBLE — decided by what it touches, with the deterministic path triggers as the floor. Routine stays free; load-bearing runs gates before it is done; irreversible needs the owner's approval before it is built.
   State the packet back in 3–5 bullet points ("Building X. It must do A and B. It touches C. House rules that apply: D. Tier: E."). This is the contract for the build.

3. **Build it.** Implement the smallest complete version that satisfies the stories. Match the existing code style. If a real decision comes up mid-build (a trade-off the owner should know about), make the sensible call, flag it, and append it to `docs/decisions.md`.

4. **Prove it — and know when the second pair of eyes is due.** Run what you built: exercise the real flow, not just the tests. For load-bearing and above, run the tier's **evidence gates** yourself (proof command, secret scan, lockfile, dependency audit, migration rehearsal — `.claude/rules/engineering.md`); a failed gate is a FAIL regardless of how the code looks. Do not loosen a test, the proof command, or CI config to get there — say so if one had to change.

   Then the independent check, by the rigor setting (`Rigor:` in `docs/house_rules.md`; no line means `standard` — the table is in `.claude/rules/engineering.md`):
   - **ROUTINE** — nothing more. No agent, no list.
   - **LOAD-BEARING, `standard`** — add the story and its commit under `## Awaiting independent check` in `docs/project_status.md`. If this story **finishes its feature or phase**, or the list now holds **five**, run the `build-verifier` once over everything on the list — the combined change since the last check — then replace the list with `Last independent check: <commit>, <date>`. Otherwise carry on; the check comes with the feature.
   - **LOAD-BEARING, `strict`** — run the `build-verifier` now, then the challenge round (`orchestration.md`, Part 2).
   - **LOAD-BEARING, `light`** — add it to the list; the check comes at go-live.
   - **IRREVERSIBLE, any setting** — the `build-verifier` now, then the challenge round, then the owner's approval before anything is applied.
   - **The owner asks for a check** — run it, at any setting.

   When the verifier runs: it returns PASS / FAIL with evidence, each line labelled by who ran it. A FAIL is fixed and re-verified; a lesson line from its report goes to the top of `docs/decisions.md`. `NOT VERIFIABLE` is not a pass: tell the owner exactly what to click or run, and leave the work on the list. An undeclared change to a test, the proof command, or CI config is a FAIL on its own.

   **First load-bearing change in a project with no CI running the proof command?** Offer to add a minimal CI workflow that runs it (owner's yes; make the offer and carry on — an unanswered offer is repeated once in the closing line). CI is the only executor the session cannot influence.

5. **Record the progress.** If this build handed work to an agent, append one ledger line for each to `docs/ledger.md`: agent, model, the tokens and time the tool reported (`not reported` if it gave none; never an estimate), what it was for, and the evidence it produced with who ran it (`.claude/rules/team.md`). Then mark the story done in `docs/project_status.md` and run the `/update-docs-and-commit` workflow to handle the changelog, decision log, and commit — do not re-derive those steps here; that skill owns them.

6. **Point forward.** Close with what is next in the plan, in one line: "Next in the plan: *[story]* — say `/build-next` when ready."

## Rules

- One story per invocation — unless the owner named a whole feature, which runs as a coordinated run under `orchestration.md`. If the story is too big to build in one go, say so and propose splitting it in the spec first.
- Running it is not optional. A feature that was never run is not done — and a load-bearing feature whose gates never ran is not checked, only described. Say in the closing message which of the two it got: the session's own check, or the independent one.
- A ROUTINE change never gets a gate, an agent or a question. If it does, that is a template bug — say so.
- Respect `docs/house_rules.md` as hard constraints — if a story conflicts with a house rule, stop and ask rather than quietly violating it.
- If the template is untouched (the `template-state: untouched-example` sentinel comment is present in `docs/project_spec.md`) or no plan exists in the status doc, suggest `/start` (new project) or `/adopt-project` (existing code) instead.
