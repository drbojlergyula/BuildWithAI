---
name: build-next
description: Build the next feature from the plan — picks the next not-started story from the project status, assembles everything needed, implements it, has it independently verified, and records the result. Use when the user says "build the next thing", "keep going", or names a story to build.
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

4. **Verify it — independently, with evidence.** Run the build-verifier agent on the feature with its tier. It exercises the real flow and, for load-bearing and above, runs the tier's **evidence gates** (proof command, secret scan, lockfile, dependency audit, migration rehearsal) — a failed gate is a FAIL regardless of how the code looks. It returns PASS / FAIL with evidence, each line labelled by who ran it. **First load-bearing change in a project with no CI running the proof command?** Offer to add a minimal CI workflow that runs it (owner's yes; it is itself a load-bearing change — make the offer and carry on: it does not hold up the challenge round or the record, and an unanswered offer is repeated once in the closing line) — CI is the only executor the agent cannot influence, and from then on load-bearing evidence can carry the `CI` label. If it fails, fix and re-verify — do not declare done on a failed verification. If the report includes a lesson line, append it to the top of `docs/decisions.md` — a failure that teaches nothing will be paid for twice. If verification is impossible in this environment, the verdict is NOT VERIFIABLE, not a pass: tell the user exactly what to click or run to confirm it themselves, and record the story as built-unverified until they do. An undeclared change to a test, the proof command, or CI config is a FAIL on its own — the build may not loosen the check it is judged by.

   **Load-bearing or irreversible?** After the verifier's PASS, run the challenge round — `orchestration.md`, Part 2: two or three `challenger` reviewers, each with a different lens and none seeing the others; objections merged by claim, answered once by the builder (here: you), anything still disputed decided by the owner. The house rules may switch it (`Challenge round: off / irreversible only / always`). A ROUTINE story never gets one.

5. **Record the progress.** Append one ledger line for each agent this build delegated to — normally the `build-verifier` — to `docs/ledger.md`: agent, model, the tokens and time the tool reported (`not reported` if it gave none; never an estimate), what it was for, and the evidence it produced with who ran it (`.claude/rules/team.md`). Then mark the story done in `docs/project_status.md` and run the `/update-docs-and-commit` workflow to handle the changelog, decision log, and commit — do not re-derive those steps here; that skill owns them.

6. **Point forward.** Close with what is next in the plan, in one line: "Next in the plan: *[story]* — say `/build-next` when ready."

## Rules

- One story per invocation — unless the owner named a whole feature, which runs as a coordinated run under `orchestration.md`. If the story is too big to build in one go, say so and propose splitting it in the spec first.
- The verification step is not optional. A feature that was never run is not done — and a load-bearing feature whose gates never ran is not verified, only described.
- A ROUTINE change never gets a gate or a question. If it does, that is a template bug — say so.
- Respect `docs/house_rules.md` as hard constraints — if a story conflicts with a house rule, stop and ask rather than quietly violating it.
- If the template is untouched (the `template-state: untouched-example` sentinel comment is present in `docs/project_spec.md`) or no plan exists in the status doc, suggest `/start` (new project) or `/adopt-project` (existing code) instead.
