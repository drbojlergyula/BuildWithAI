---
paths:
  - "docs/project_spec.md"
  - "**/docs/project_spec.md"
  - "docs/architecture.md"
  - "**/docs/architecture.md"
  - "docs/spec/**"
  - "docs/architecture/**"
  - "docs/reference/**"
  - "docs/template_feedback.md"
  - "**/docs/template_feedback.md"
  - "docs/brainstorm.md"
  - "**/docs/brainstorm.md"
---

# Documentation conventions

The docs in `docs/` are this project's long-term memory. Keeping them accurate is part of every task, not an afterthought.

- After completing a feature, fix, or milestone: update `docs/changelog.md` and `docs/project_status.md` (or run `/update-docs-and-commit`, which does both plus the commit).
- When a decision is made: move it from `docs/brainstorm.md` into `docs/project_spec.md`, and add one line at the top of `docs/decisions.md` (`date — decision — why`, newest first). The decision log is maintained by the assistant, automatically, as part of the work — never left as homework for the user.
- House rules are binding: see `.claude/rules/house-rules.md`.
- When the system design changes (new component, route, or data): update `docs/architecture.md` in the same piece of work.
- `docs/project_spec.md` and `docs/architecture.md` are the source of truth. If code and docs disagree, flag it — do not silently pick one.
- Write docs in plain English. The reader may be non-technical.
- Docs are loaded into the AI's context constantly, so their length is a running cost. Keep `docs/project_spec.md` and `docs/project_status.md` current-state only — completed phases get one summary line, and history lives in `docs/changelog.md`. A doc that has doubled in size since last month is due for pruning.
- **When a doc outgrows its drawer, it splits — hub and spoke.** If a domain in the spec or a component in the architecture deserves real depth, move it verbatim to its own page (`docs/spec/<domain>.md`, `docs/architecture/<component>.md`) and leave one summary line plus a link in the main file. The main files stay short indexes every session can afford to load; spokes are opened only when the work touches them. Split when depth demands it, never preemptively.
- **Durable knowledge lives on the reference shelf** (`docs/reference/`): research briefs, integration notes, domain knowledge worth keeping after its decision is made. Promote keepers there from `docs/brainstorm.md` instead of archiving them. The shelf is never loaded by default — its README table says what it holds.
- **Portfolio repos layer the brain** (marker: root `portfolio_status.md`): root layer = `standards.md` (universal owner taste) + the portfolio index; each project's full brain lives in `projects/<name>/docs/`. Load the root layer and the active project only — never sibling projects. Project-specific rules beat standards only where explicitly project-scoped.
- **The template learns from the field.** When work in a project shows the *template itself* was wrong — two rules that contradict, a gate or question on routine work, a skill step that did not fit, a check that failed with no real defect, a workaround you had to invent — add one line to `docs/template_feedback.md` (created on first use), silently, as part of the work: `date — template version — what happened — which skill or rule — what you did instead`. It is about the template, never the product: no code, no customer or business detail, no paths beyond `.claude/` and the doc names. `/template-update` and `/doc-sync-check` assemble the unsent lines into a **field report** — with the ledger totals, the night scorecard and the count of learned skills, as numbers only — and send it to the template's repository (the one `/template-update` pulls from) as an issue labelled `field-report`. **A report leaves the project, so the owner sees the exact text and says yes each time — unless `docs/house_rules.md` carries the line `Field reports: send without asking`.** Run the secret-scan patterns over the text first. If the session cannot reach that repository, hand the owner the finished text to paste. Every line ends in one of three states, and none is ever deleted: `sent` (the session opened the issue), `handed over` (the owner was given the text to paste — counted as delivered, never re-sent), or `held` (it carries product detail and waits for a rewording; a held line stays out of every report).
- **Spec first — except when the spec is an output.** The normal order is spec → build. For products whose viability is an empirical question (does the data exist? does it fit the platform limit?), it is legitimate to build and measure first, then write the spec from what the build proved — say so in the decision log rather than back-dating a spec you could not have written honestly.
- **The decision log has a lifecycle.** Mark superseded decisions instead of deleting them; past roughly 100 lines, consolidate old ratified night-shift rulings into thematic one-liners. LESSON lines, reversals, and house-rule changes are kept verbatim, always — they are the proxy's taste memory.
