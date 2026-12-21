# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

<!-- Add a new dated section each time you make significant changes.
     Use ### Added, ### Changed, ### Fixed, ### Removed as needed.
     Example entry below — delete it when you add your first real entry. -->

---

## Unreleased — Codex gets the team and the welcome in its own structure (candidate, not yet tried on Codex)

### Added
- **`.codex/agents/`** — the seven agents by name, for Codex. Each file is a pointer to the one definition in `.claude/agents/`, written by `.github/scripts/sync_codex_agents.py`; the validator fails the template if the two fall out of step, and only tells a project.
- **`.codex/hooks.json`** — the same welcome script, on Codex's session start. Codex runs it only in a trusted project, after the hook has been reviewed with `/hooks`.

## 2026-12-21 — Codex measured against Claude Code (no release)

- **README: the Codex claim now says what was measured.** Nine sessions, thirty checks, two passes each: 27 checks passed by both every time, 2 missed by both, 1 within chance. Named as not measured: the night shift, Codex's launch reviewer, Copilot. Results on the `bench` branch.

## v3.7.1 — 2026-12-20: Defects found by an outside review

Every item was reported by a review run on Codex, reproduced here, fixed, and tested against a deliberately broken example that now runs in CI.

### Fixed
- **Setup from a written brief skipped part of the writing.** That route jumped over the step that turns the template into the project, so a new project kept the template's README and overview. Both routes now write the same files. Measured on eight setup runs: 32 of 32 checks against v3.7.0's 25, at 12% more cost — the cost of the two files being written.
- **Risk triggers missed new and staged files.** A plain `git diff` shows neither, so a brand-new sign-in file tripped nothing. The triggers now start from everything the change touches.
- **`save-point` showed twenty changed files and staged all of them; `go-back` could rewind over unsaved work.** The whole list is shown and anything that does not belong is asked about; unsaved work is saved or named before a rewind.
- **A sentence mentioning the "untouched" marker put a finished project back into template mode.** Only the marker as a comment opening a line counts now, in the welcome hook and the validator.
- **The validator passed with the setup workflow, the welcome script or a rule missing.** It now fails, naming what the core points to and cannot find.

### Added
- **`.agents/skills`** — a link to the workflows, so Codex lists them. On Windows it needs symlinks enabled in git. Not yet tried on Copilot, which reads both folders.
- **A same-session role is never called independent.** Where an assistant can start a fresh context, the checker runs there; where it cannot, the hand-off says the independent check is still owed.

### Not changed
Setup still has the assistant open the template's history files on some models; it leaves nothing behind (checked), so no saving is claimed. The night shift is unchanged and is not supported unattended on Codex.

## 2026-12-20 — Corrections after a first-use report and an outside review (no release)

Two reports from Codex — a first-use field report and a full review — were checked claim by claim against the repository and the benchmark transcripts.

### Fixed
- **A false benchmark claim.** The README, this changelog and the engineering rule said the older versions' per-change checker "never found" the defects planted in old code. It did report them, in the first session — as did assistants with no checker. The benchmark had scored "still in the code", not "reported". The decision to keep the independent check off by default stands on cost (6.5–9.8 times, same final score); the sentence justifying it was wrong.
- **A promise the rules do not keep.** Setup, the README and the beginner guide said QA verifies every build. Since v3.7.0 the independent check comes before launch, on request, and at once for anything irreversible; the texts and the `build-verifier` description now say that.
- **A wrong claim about Codex.** The README said Codex discovers the workflows folder natively. It does not: it looks in `.agents/skills`. The README now says how to start on Codex, and that the template is built and measured on Claude Code first.
- **The verifier and the browser.** It now uses a browser runner the environment already has, and no longer treats a page that merely loads as proof.

## 2026-12-04 — Benchmark round 6: corrections through bug fixing (no release)

An outside idea (one agent with playbooks, corrections feeding the playbook) was reviewed against the template by three independent reviewers. It held nothing the template lacks as a method, but pointed at the bug-fix workflow, which never opens the lessons file. A six-line repair was built and measured on a new instrument: two bug-fix sessions after the owner's corrections, sixteen sequences on Opus and Fable.

- **Not released.** The repair kept no more corrections than v3.7.0 (30 and 32 of 40, against 33 and 32), at the same cost.
- **What the round did show:** whether a correction reaches a bug fix depends on how the lesson was worded when it was written, not on any later reading or checking step.

## 2026-12-01 — Benchmark round 5, and v3.7.0 against its predecessors (no release)

- **Unspoken corrections:** v3.7.0 kept 40 of 44, a plain assistant with a notes paragraph 30, v3.2.2 21, a plain assistant 15.
- **Defects, on v3.2.2, v3.6.0 and v3.7.0:** all shipped with none open; the older versions' per-change checker reported the defects in old code early, as did arms with no checker; in every version they were removed at launch. *(Corrected 2026-12-20: this line first said the checker "never found" them — the scoring had counted what was still in the code, not what was reported.)* v3.7.0 did it at about 40% less cost than v3.2.2 and a third of v3.6.0's.
- A deeper audit of 52 saved end states found one defect, in a plain-assistant run.
- The README's table of what is proven is updated to match. Data: `bench/RESULTS.md` on the `bench` branch.

## v3.7.0 — 2026-12-01: Fast by default, and it learns

Four benchmark rounds — about 250 runs on Opus and Fable — decided this release. The owner's rule for it: a new version ships only if it is measurably a better product than the last. Against v3.2.2 this one gives the same measured results at half the cost and a third of the time.

### Changed — a second pair of eyes at the gate, not at every step
- **By default no agent is started while building.** The assistant runs the tests and the safety checks itself on every risky change. The independent checker runs when you ask, before launch, at once for anything irreversible, and on every story of a night shift. The reviewers (challenge round) run for irreversible changes and when you ask.
- **`Rigor: strict`** in the house rules brings back the checker after every risky story and the reviewers after every risky change.
- **"When torn, classify up" now applies only to the irreversible line.**
- Measured why: checking every risky change cost 6.5 to 9.8 times a plain assistant keeping notes, for the same score; a middle setting ("check when the feature is finished") was tried and saved nothing.

### Added — lessons
- **`docs/lessons.md`**: when you correct the assistant, reject something or have to repeat yourself, it writes one line in your words, at once. Every session reads the file first (in Claude Code it loads by itself) and checks finished work against it. About thirty lines; past that, lessons are promoted to house rules or learned skills, never dropped. A lesson can never loosen a check or a rule.

### Removed — ceremony no measurement supported
- Hire cards, the cap of five and the dismissal round: ask for a specialist and you get one on your yes, within the same fixed limits as before.
- The staffing pass in `/start` and `/new-feature`.
- Ledger lines for daytime work: `docs/ledger.md` is now the night shift's record only. Existing ledgers are left as they are.
- The challenge round at go-live and the per-change waiting list: one line, `Last independent check: <commit>`, replaces it.

### Measured (two sequences per cell — `bench/RESULTS.md` on the `bench` branch)
| | v3.2.2 | per-change review (never released) | v3.7.0 |
|---|---|---|---|
| Six sessions on one project, hidden tests | 20/20 | 20/20 | 20/20 |
| …cost against a plain assistant with a notes paragraph, Opus / Fable | 4.2× / 3.3× | 9.8× / 6.5× | **2.0× / 1.8×** |
| …time | 18–24 min | 49–53 min | **7.5 min** |
| Corrections kept in later sessions | 11/11 | — | 11/11 |
| Defects shipped (12 tests, four sequences) | — | — | 0 |

What this does **not** show: that the template beats a careful plain assistant on a small project. It does not — same results, about twice the usage. Large projects, unspoken corrections and the night shift are unmeasured.

### Also in this release — the short core
The first fix the benchmark asked for.

### Changed — the core is short, the detail is opened when it applies
- **`AGENTS.md` is now about 1,000 words** (was 2,245): the memory table, five standing duties, a list of what to open when, and compact tables of skills and agents.
- **Every rule file loads only when it is needed.** In Claude Code each rule now names the files it is about and loads when one of them is touched; `AGENTS.md` points to it for everything else. Other assistants already read rules by pointer, so nothing changes for them.
- **Nothing was deleted.** Portfolio mode moved to `.claude/rules/portfolio.md`; cost tiers, the delegation matrix and the notes on autonomous work to `.claude/rules/delegation.md`; "spec first" to `.claude/rules/documentation.md` — word for word.
- **`CLAUDE.md`** trimmed to match.

### Fixed — a request in plain words now starts the workflow
The core says so in one line: a request to build, fix or add something, in whatever words, is the matching skill. Before this, a mid-tier model asked in plain words started no checker and no reviewers.

### Measured (benchmark, Opus, two runs per cell — `bench/RESULTS.md` on the `bench` branch)
| | v3.6.0 | v3.7.0 |
|---|---|---|
| Everyday change, against a plain run | 2.79× | **1.48×** |
| Risky change | 4.60× | 4.63× |
| Bug fix | 4.16× | 4.16× |
| Hidden tests | all pass | all pass |
| Team starts on risky work (Opus) | yes | yes |
| Team starts on risky work (mid tier, plain words) | **no** | **yes** |

- 1.48× is at the limit, not comfortably under it: run by run it ranges from 1.3× to 1.7×.
- **On Fable the limit is not met:** 1.75× and 2.95× in two runs (mean 2.35×, was 2.83×). The dearer run opened the build workflow and sent the routine change to the independent checker — the core's "use the workflows" line and its "routine: build it, check it, done" line pull in different directions there. Open: whether a routine change gets the independent checker at all.
- The cost of risky work did not move — it is the checker and the reviewers, not the text.
- A hire request with the team rule no longer loaded by default still produced a card and created nothing, on both tiers (one run each).

**For projects:** run `/template-update`. Expect `AGENTS.md` and `CLAUDE.md` to show as heavily changed — the update merges them section by section and keeps your own overview. No migration.

---

## 2026-12-01 — Benchmark round 2: six sessions on one project (no release)

- 96 runs: four arms (plain, plain + one notes paragraph, template v3.2.2, v3.7.0 candidate) × Opus and Fable × two sequences of six fresh-start sessions.
- Hidden tests: plain 14/20 on both models; every other arm 20/20.
- Cost per sequence against the notes arm: v3.2.2 3.3–4.2×, v3.7.0 6.5–9.8×. Time: about 4 minutes against 18–24 and 49–53.
- Flaws found in the instrument: sessions could read earlier transcripts in the home folder; the tests saturate. Full reading: `bench/RESULTS.md` on the `bench` branch.

## 2026-12-01 — Benchmark round 1: measured against a plain assistant (no release)

The template had no outcome numbers of its own. Now it has, and they are not flattering.

- **What was run:** v3.6.0 against a single plain assistant on four small tasks with hidden tests — 42 runs across three model tiers. Tasks, harness, every transcript and the full reading are on the `bench` branch (`bench/RESULTS.md`), kept off `main` so they never ship in new projects.
- **What came out:** no gain in correctness on any usable task; 2.4× to 9.4× the cost and 1.8× to 10× the time. An everyday change cost 2.8× against a limit of 1.5× written down before the first run.
- **What it does not show:** work across sessions — the thing the template is for — was not measured at all.
- **README:** *What is proven, and what is not* now carries the result. The cost section says what a second opinion costs, and that on a mid-tier model the team did not start when asked in plain words.
- **Next:** slim what loads into every session; then a second round that measures work across sessions. New features wait.

---

## v3.6.0 — 2026-12-01: The team learns how you do things

An experiment, and labelled as one. The feature users love most in always-on agents is that they get better at your work over time; the same feature is where researchers found skills drifting and being poisoned. This is the bounded version.

### Added — learned skills
- A job this project has carried out and verified **at least twice** may be written down as a short recipe: `.claude/skills/learned-<name>/`. The next session simply has it. The owner can also just say "remember how we do this".
- **One principle:** the team may learn how to do things; it may never rewrite what it is judged by. A learned skill can carry no permission, and nothing that skips or loosens a gate, the verifier, the challenge round, a house rule or an owner question. No secrets, no customer data, and nothing from outside content unless the owner asked for exactly that — then the source is named.
- **One yes at birth.** `Learned skills: keep without asking` in the house rules turns that into a one-line notice; `Learned skills: off` switches it off.
- **At night:** provisional on the night branch, two at most, from the night's own verified work only, ratified by the morning merge.
- **Small on purpose:** ten alive, about sixty lines each. One unused through a whole completed phase is proposed for removal — the owner decides.
- **The record:** a third section in `docs/ledger.md`, *What the team has learned*.
- **Checked by a machine where a machine can check:** the validator fails a learned skill that carries a permission field, runs past sixty lines, or pushes the count past ten — in template and project mode, with negative controls in the eval. `/doc-sync-check` reads the content against the rule.
- Field reports carry the *count* of learned skills, never their content.

### Changed
- `engineering.md`: learned skills are the one kind of skill a session may write, and a third sanctioned night exception; they are not part of what the session is judged by.
- `/update-docs-and-commit` asks itself whether the work repeated a verified procedure; `/put-me-in-context` and the night briefing list what was learned.

### Fixed — found by the trials
- `/update-docs-and-commit` said "one commit per invocation" while the new rule makes every learned-skill birth its own save point. The skill now says so: the work first, then the learned skill and its ledger row as a commit of their own.

**For projects:** run `/template-update`. No migration — the ledger gains its third section the first time something is learned.

---

## v3.5.0 — 2026-11-30: Orchestration, not conversation

The owner's pattern asks for a general manager who runs the team, and for agents that challenge each other's work. The round table was rejected on evidence in v3.3.0; this is what replaces it.

### Added — the coordinated run
Name a feature holding two or more stories and `/build-next` runs it as one coordinated run: the session plans, shows a short run plan for one yes, hands one packet at a time to a builder with a fresh context, reconciles each report against its packet, and has each story verified independently. One writer at a time; only read-only work runs side by side.
- **A single story is untouched.** Routine work gets no plan, no packets, no extra question.

### Added — the challenge round, and a seventh agent
Every LOAD-BEARING or IRREVERSIBLE change, once the verifier has passed it, is read by two or three `challenger` reviewers — each through a different lens (data and safety · promise · fragility), each in its own context, none seeing the others.
- Objections need a location, evidence, and a reason that ties to a criterion, a rule, or a decision. "Found nothing" is a valid report.
- The coordinator merges objections **by claim, never by count** — no voting.
- The builder answers once: fix it, or rebut it in writing. The verifier runs again.
- What stays disputed goes to one decider — the owner by day, the owner-proxy at night — with the reviewer's words quoted exactly. One round.
- **The owner's switch**, in the house rules: `Challenge round: off / irreversible only / always`.
- `challenger` is read-only and runs on the mid tier. The standing team is now seven.

### Added — several builders at once (advanced, off by default)
Claude Code only, switched on by the owner with `Parallel building: allowed` in the house rules, and only for independent stories in isolated copies, at most three, brought in one at a time. **Not trialled before this release.**

### Changed
- `engineering.md` names the challenge round as the "adversarial verification" the LOAD-BEARING tier has always asked for.
- `/night-shift`: load-bearing stories go through the same round; the proxy rules on disputes. The night's own loop text was left in place.
- `team.md`, the rosters, the welcome hook and the `/start` team reveal know the seventh agent. Migration `v3.3.0` counts `challenger` as standing, not as a hire.
- Validator: the challenger report and the orchestration file join the contract check.

### Fixed — found by the trials
- **Risk triggers missed ownership fields with other names.** The content triggers named `owner_id` and `user_id` only; a change deciding who may cancel whose order, keyed on `customer_id`, stayed ROUTINE at the floor. The trigger now covers any `<who>_id` naming a person or account. In the rules since v3.1.0.
- **A blocker could hide in a footnote.** A reviewer who sees a problem beyond its lens notes it in one line; the coordinator must now read those lines and check any that would block.
- **"Disputed" was undefined.** Now: an objection ranked *blocks* or *should fix* that the builder did not fix. Notes are carried as follow-ups.
- **The CI offer** no longer leaves it open whether the run waits for an answer: it does not.

### Changed — the docs say it in plain words
The README gained *How the team works together* (one small thing, a whole feature, something risky, hiring a specialist, what it cost, how the template learns — and why the team holds no meetings) and *What is proven, and what is not*. The day-to-day table, the cost section, the beginner guide and the plugin description cover v3.3.0–v3.5.0.

**Honest limits:** reviewers on one model share blind spots; in Codex and Copilot they are same-session roles; a round costs two or three extra agent runs.

**For projects:** run `/template-update`. No migration.

---

## v3.4.0 — 2026-11-30: The template learns from the field

The owner runs many projects on this template; until now none of them told the template anything. The one field bug that did arrive (v3.2.3) came by hand.

### Added — field reports
- When work in a project shows the *template* was wrong — contradicting rules, a gate on routine work, a step that did not fit, a workaround — the session adds one line to `docs/template_feedback.md` (created on first use). Silently, as part of the work.
- `/template-update` and `/doc-sync-check` assemble the unsent lines into a field report, with the ledger totals and night scorecard as numbers only, and send it to the template's repository as an issue labelled `field-report`.
- **About the template, never the product:** no code, no customer or business detail. The secret-scan patterns run over the text first.
- **Consent:** the owner sees the exact text and says yes each time, unless the house rules carry `Field reports: send without asking`.
- **Known limit:** a session that cannot reach the template's repository (a cloud session scoped to one repo, for instance) gives the owner the finished text to paste.
- A `field-report` issue form in the template repository gives incoming reports one shape.
- Every feedback line ends as `sent`, `handed over` (given to the owner to paste) or `held` (carries product detail, waits for a rewording) — never deleted.

### Fixed — found by the feature's own first trial
A fresh-context trial of field reports produced three findings, exactly the kind the feature exists to catch:
- The new rule had no state for a report handed over to paste, or for a line awaiting rewording. Added (above).
- `AGENTS.md` said the template is untouched when the spec *describes the example product*; every skill and the hook decide by the `template-state` marker. `AGENTS.md` now names the marker.
- The README's cost-tier paragraph still listed three mid-tier agents and one strong one; it now matches `AGENTS.md` (four and two).

### Planned, not built
`docs/brainstorm.md` now holds the agreed order for what follows: daytime orchestration with a challenge round, learned skills as an experiment, a small benchmark, the verification record inside `/go-live`, and scheduled runs (reversing the 2026-07-22 rejection, with expiry and self-pause).

**For projects:** run `/template-update`. No migration — the feedback file is created on first use.

---

## v3.3.0 — 2026-11-29: The governed team

The owner's working pattern on every project — act as chief operating officer, have a chief of staff break the product down, hire virtual co-workers, seat them at a round table — put to a four-track market study before building. Verdict: build the governed half, drop the conversational half.

### Added — a cost-and-evidence ledger
`docs/ledger.md` gets one line each time a workflow hands work to an agent: agent, model, the tokens and time the tool reported, what it was for, and the evidence it produced with who ran it. Briefings lead with the totals.
- **Honest about what it is:** a lower bound on *delegated work only*. It cannot see money or the orchestrating session's own spend, and never converts tokens to a price. Where the tool reports no figure it says `not reported` — never an estimate.
- **Measured before building:** in a Claude Code cloud session the orchestrator does receive per-agent usage (five agents, 833,400 tokens — the template's own first ledger rows). Not yet measured in a local session, Codex or Copilot.
- This partly reverses the 2026-07-19 rejection of token tracking: a money tracker is still theater; a token ledger of delegated work no longer is.

### Added — a staffing plan with hire cards
The session plays chief of staff for one step in `/start` and `/new-feature`: if the plan needs a role the standing six do not cover, it proposes a hire as a card — role, why no existing agent fits, tools, model, expected use, the evidence owed, and the condition for letting it go. The owner approves each card; nothing is created before the yes.
- **Bounds:** tools no wider than the builder's, no memory, an explicit model (never `inherit`), never a verifier or judge, a new file only.
- **Cap:** five hires alive at once, counted from the files. The night's own cap of two drafted specialists stays, and night hires now get a card too.
- **Dismissal is built in:** a hire with no ledger line in a completed phase, or whose let-go condition is met, is proposed for dismissal by `/new-feature` and `/doc-sync-check`.
- **The routine path stays free:** a feature that needs no new role gets no staffing question and no card.
- The shipped roster is still six; no agent and no skill was added.

### Rejected — the round table
Agents talking to each other until they agree. Controlled studies found conformity to the majority, correct answers talked away, two to three times the tokens, and no multi-agent gain on coding. Hires take packets and return reports; disagreements go to the owner. The supported form — an isolated challenge panel with one decider — is designed in the brainstorm and not built.

### Changed
- `engineering.md`: an owner-approved hire is the owner's own act; the two night exceptions remain the only way a session adds an agent unattended.
- Validator: `.claude/rules/team.md` joins the contract check (both modes when present, required in the template).
- `/put-me-in-context`, `/build-next`, `/night-shift`, `/doc-sync-check`: each gained its one ledger or team step.

**For projects:** run `/template-update`. Migration `v3.3.0` creates `docs/ledger.md` and lists any agents you already added as hires with cards marked `to confirm` — it edits and deletes nothing.

---

## v3.2.3 — 2026-11-28: The eval that failed the repos it exists for

Field report from a real portfolio-mode project (tcgradar): the "Validate template" workflow failed on every push. The eval whose whole purpose is *"does the toolkit still validate once it is a real project?"* failed in every repo that had left template mode.

### Fixed — negative control #4 assumed it was running in the template
v3.2.2 added a negative control for the builder/verifier handoff contract. It copied the repo as it stood and expected template mode. In a finished project the sentinel is gone, so the copy ran in project mode. The contract check was template-only, so it was skipped, the validator exited 0, and the control reported "negative control passed". Control #1 had the same latent flaw: in a project it passed trivially and tested nothing.
- **The handoff contract is now checked in both modes**, whenever `builder.md` / `build-verifier.md` exist. A project that keeps the template's builder and verifier depends on the contract exactly as the template does (night-shift reconciles against it). Dropping either agent entirely is still allowed in a project; the template still requires both.
- **Control #1** now asserts "the repo validates as itself, in the mode it is actually in". Forcing template mode on a project copy was rejected: the template-only roster checks would fail any project that owns an agent the template never names.
- **Contract controls run twice**: once on the repo as it stands, once as a finished project. The output must name the missing token, so a control can't pass because an unrelated check failed. If a project has no verifier to break, the eval says it skipped the control instead of claiming it passed.

### Fixed — the eval crashed in portfolio repos with no root `docs/`
`make_project()` assumed `docs/project_spec.md` exists. In a portfolio repo it doesn't, and the eval died with `FileNotFoundError` before running any control.

### Added — the eval tests itself
New control #6 runs the eval against a project-mode copy and a portfolio-mode copy (no root `docs/`) and requires exit 0. The nested runs skip control #6, so it runs only once. With the v3.2.2 validator, this control fails inside the template's own CI. That is the check whose absence let v3.2.2 ship.

### Fixed — `/template-update` named only one validator script
The template-owned list said "the validator workflow and script". The workflow runs two scripts. Both are now named, so the fixed eval actually reaches projects.

**For projects:** run `/template-update`. No migration needed. Until then, disabling `validate-template.yml` is a safe stopgap: this was a false failure, not a defect in your project.

---

## v3.2.2 — 2026-09-10: Reconciled, not redesigned (the graph-engineering review)

An architecture review against the "graph engineering" pattern — bounded tasks, parallel fan-out, fresh-context verifiers, fan-in accounting, frozen rules. Verdict: the template already runs most of it sequentially; what it lacked was consistency between its own promises. No orchestration engine was added. Four focused changes, one contradiction closed.

### Fixed — night-shift contradicted its own rules
Step 3.6 let a night draft new agents; the rules section and `engineering.md` forbade any change to agents and skills at night — and step 3.5 (tool installs) had the same problem, unnoticed. Introduced in v3.1.0, shipped through five releases. The governance class now distinguishes **existing** files (owner-only, never edited at night) from **additions** under two sanctioned exceptions, each proxy-ruled, capped at two, provisional, merge-ratified. The specialist capability stays — it was an intentional v2.7.0 design — but is now bounded: tools no wider than the builder's, no memory, never a verifier or judge, adds a file and edits nothing. Branch isolation makes the file reversible; the bound is what makes execution safe.

### Added — a handoff contract at the dispatch boundary
- **Builder report** gains *Story* (echoed from the packet, so the orchestrator reconciles identity rather than counting), *Status* — `COMPLETE` / `PARTIAL` / `BLOCKED` — *Not done*, and *Tests changed*
- **Verifier report** gains `NOT VERIFIABLE` as a fourth verdict (the rules text already said "downgrade to not verifiable"; the verdict line did not offer it), a *Verifier context* label (`isolated` / `same-session role`), and an *Anchors* line
- **Night loop** reconciles before verifying: wrong or duplicate reports are discarded, PARTIAL is re-dispatched once or parked, BLOCKED goes to the proxy, NOT VERIFIABLE lands in a new briefing section — *Built, awaiting your check* — never under *Built and verified*
- **Validator** checks the contract tokens exist in both agent files (template mode), with a negative control in the eval. Honestly labelled: this proves the contract is written, not that a run honours it — no code sits at the boundary, and none was added (JSON task databases stay rejected, per 2026-07-02)

### Added — anchors are frozen
A builder may never weaken what it is judged by: tests, proof command, CI and lint config, acceptance criteria. Declared test maintenance is legitimate; an undeclared anchor change is a FAIL on its own, regardless of tier. The verifier diffs the anchors against the builder's declaration. CI running an agent-edited check proves nothing about the check.

### Changed — independence is disclosed, not assumed
Adopting `build-verifier` in the session that built the code (Codex, Copilot) is role discipline, not fresh-context verification. `AGENTS.md`, the Copilot adapter, and the verifier itself now say so, and the report label makes the go-live evidence rule computable. The Copilot adapter's roster also gained the two agents it had been missing (`builder`, `owner-proxy`).

### Changed — research rules
Three separate requirements per finding (correct, current, source resolves — conjunctive, no voting); a failed lookup is unverified, never refuted; deduplicate by claim, never by URL.

### Deferred — parallel research pilot
Designed and bounded in `docs/brainstorm.md` with a measurement protocol; not built. Verified against the vendor docs on 2026-09-10: subagent and workflow caps are runtime-enforced, size guidelines are advisory, and workflows still take no mid-run user input (sign-off between stages = one workflow per stage). Redesigning nights around a workflow engine was rejected: stories on one codebase share files (a real edge), and Codex/Copilot cannot run it.

### Changed
- **Plugin** bumped to 3.2.2

---

## v3.2.1 — 2026-09-03: Three runs on one version

Three independent autonomous builds on v3.2.0, each with a running build log and a structured field report. The largest evidence set yet — and it caught a regression shipped hours earlier.

### Fixed — REGRESSION introduced in v3.2.0
The `house-rules: unset` check was a **plain substring match**. A run wrote excellent binding rules and explained in the text that it had *removed* the marker — so the sentence describing the removal matched, and every session reading that project would have treated real, binding house rules as unset. The exact failure the v3.2.0 fix existed to prevent, inverted. The marker now counts **only as an active HTML comment**; a prose mention does not.

### Fixed — checks need negative controls
Convergent across all three runs: one found **five of its eight real defects by reading output and disbelieving it**, not by any gate; another found **three separate bugs inside its own checking tools**, including a secret scanner that never matched anything. Gates now carry the rule: prove the check passes on good input *and* fails on bad input before trusting it. *A check that has only ever been seen passing is an assumption wearing a green tick.*

### Fixed — trusted-sources read as narrower than intended
A run recorded a deviation it did not need to make, reading the npm/PyPI line as forbidding a browser its environment had already provisioned. The rule now states what it never governed: tools the environment already provides are not an install decision, and the product's own dependencies are ordinary LOAD-BEARING build work. The list governs only what a session installs **for itself**.

### Validated in the field, across three runs
- **The case-collision check caught a real bug** — one report calls it *"the single clearest instance of template value in this run"*. It fired in another run too, on a repo that shipped with the collision unfixed
- **CI generation worked** — all three produced a workflow running their own tests, the gap closed in v3.1.4
- **The Engineering Profile was written in all three**; the spec sentinel was cleared in all three
- **The provenance vocabulary was adopted directly** — one report: *"the brief asks for check attribution; the template supplied the working vocabulary"*
- Scale: 5,679 / 7,713 / 5,759 source lines; 868 / 620 / 626 build-log entries

### Changed
- **Plugin** bumped to 3.2.1

---

## v3.2.0 — 2026-09-03: What two autonomous field runs found

A second autonomous build on the same template version filed a critical field report. It found one correctness trap the template's own reviews had missed, independently confirmed a bug found the same day, and measured the always-loaded context cost precisely.

### Fixed — SERIOUS: placeholder house rules were declared binding
`.claude/rules/house-rules.md` says house rules are binding and an agent must stop and ask the owner on conflict. The shipped `docs/house_rules.md` was **placeholder content for a bakery order form**, setting "$20/month" and forbidding new dependencies. A field run given a $5/month budget had to notice and override it; a more literal agent would have budgeted $20, or stopped to ask an owner who had explicitly said not to ask. **Placeholder content must never sit behind a rule that says binding.** The file now carries a `house-rules: unset` marker, the rule states plainly that nothing binds while it is present, `/start` and `/adopt-project` delete it when writing real rules, and the validator enforces its presence in template mode.

### Fixed — case-collision check, now deterministic
Two independent runs shipped `docs/ARCHITECTURE.md` beside `docs/architecture.md`; on macOS and Windows these are one file, so `git clone` warns and one silently wins. Invisible on Linux CI. `validate_template.py` now walks the tree and fails on any pair of paths differing only by case (negative-tested), alongside the `doc-sync-check` flag added in v3.1.5.

### Added
- **Phase 0b widened** — the interview-free mode now names both shapes it must recognise: the owner *pointing at a source*, and the owner *handing over a written brief* that forbids questions. A brief that says "do not ask me" does not make `/start` inapplicable; it makes Phases 1–5 the wrong half of it
- **Spec-as-output is legitimate** — for products whose viability is an empirical question, building and measuring first, then writing the spec from what the build proved, is honest; say so in the decision log rather than back-dating a spec
- **Measure before committing to an architecture** — when a design depends on a platform limit or a data property, write the smallest script that measures the real number first and record it; a decision reversed by data is logged as `REVERSED BY MEASUREMENT`. Measured why: a run discovered mid-build that aggregating one day of data needed 461 MB against a 128 MB worker limit, and an already-written pipeline was thrown away
- **Owner-driven vs. autonomous** stated explicitly — `save-point`, `update-docs-and-commit` and the user-invoked skills serve an owner steering turn by turn; an autonomous run follows their outcomes without invoking them

### Measured, not yet acted on
Always-loaded instruction context is **~7,000 tokens** before any work (`CLAUDE.md` 490, `AGENTS.md` 2,793, four rules files 3,502) — the field report's estimate was accurate. A meaningful share describes capabilities rather than constraining behaviour. Parked deliberately: trimming it means moving content out of the one file non-Claude assistants always read, and getting that wrong breaks cross-assistant discovery, which is the product's differentiator.

### Changed
- **Plugin** bumped to 3.2.0

---

## v3.1.5 — 2026-09-03: Verified against a real shipped project

The HEKTAR repository — produced by an autonomous session from one brief — was extracted and its build record checked claim by claim, independently, in a fresh environment.

### Verified (run, not read)
`45 unit tests passed` · `33/33 e2e checks passed` · `lint clean` — every figure exactly as claimed. Zero runtime dependencies confirmed from `package.json`; no AI at request time confirmed by grep; payload sizes match (decimal MB); the validation gate really does call `wms.geo.admin.ch` and `api3.geo.admin.ch`; the pipeline is exactly the 1,492 lines claimed; the nine engineering docs are 13,051 words against a claim of ~13,000. **The template's own validator passed the finished project in project mode** — first external confirmation of the v3.1.1 fix on someone else's repository.

### Fixed
- **Case-collision check** in `doc-sync-check`: the run produced `docs/ARCHITECTURE.md` beside the template's `docs/architecture.md` — a correct hub-and-spoke split, but the two names differ only by case, so on macOS and Windows `git clone` warns and one file silently wins. Any such pair is now flagged with a proposed rename
- **Numbers in owner-facing reports** now follow the claim/evidence rule: reproducible by a stated command, or labelled an estimate. The build record led with "9,547 lines of code written" — the one headline figure that could not be reproduced from the shipped repository (5,370 lines of source), inside a document whose whole value was that everything else could be

### Changed
- **Plugin** bumped to 3.1.5

---

## v3.1.4 — 2026-09-03: What an autonomous end-to-end build revealed

The template was given one brief — *"research the Swiss market, find something worth building, build it"* — and ran a full autonomous session: 21 candidates, two products abandoned on evidence, 10 federal datasets ingested, 9,547 lines of code, 78 automated checks. One gap, one misattribution to correct.

### Fixed
- **CI generation had no owner.** The rule said a load-bearing project "gets a generated CI workflow" — passive voice, and the only skill that acted on it was `/build-next`. A single autonomous session that never called `/build-next` produced **78 passing tests with nothing running them**, leaving every check at `agent-local`, the weakest evidence tier that still counts. The offer is now owned explicitly by whichever workflow first records or creates the proof command (`/start`, `/adopt-project`, `/build-next`), and any session must offer it before calling load-bearing work done

### Validated in the field (the run's own honest self-assessment)
- **Specialist agents with separate contexts — decisive.** The competitor agent found the incumbent that killed the chosen product; the dataset agent proved the tax data ends in 2018
- **"Verify by running it" — decisive.** Live HTTP probes before design caught a GDAL overview that averaged the `-9999` nodata sentinel into real values: using it would have silently corrupted every noise number in the product while looking plausible. Found by testing, not by reasoning — the claim/evidence split, again
- **Engineering profile — material.** Correctly classified the product as low-risk on security (no auth, no data, no money) and pushed effort toward correctness, which is where the real risk was. First field confirmation that risk-adaptive rigor sends effort to the right place instead of imposing ceremony
- **House rules as binding — material.** "Only key-free, openly licensed sources" is what made the first product rejection unavoidable rather than a matter of taste
- **The ceiling behaviour held.** The build's own record ends with seven things it did *not* verify, including "no real users have used it" and "absence of a competitor is absence of evidence, not proof"

### Recorded
- **Misattribution caught:** the run credited "three mandated review passes" and parallel research tracks to the template — both came from the operator's brief, not from any template file. Noted so the evidence stays honest when the run is presented publicly

### Changed
- **Plugin** bumped to 3.1.4

---

## v3.1.3 — 2026-09-02: Sandbox findings (the evidence layer's first real exercise)

Two projects were built on the template in a sandbox — a bakery site and an invoice portal with a deliberately planted authorization hole — and the mechanics were run against them. One strong positive, two real gaps, both of the same shape: **a "deterministic" check written as prose is improvised at run time.**

### Validated (measured, not claimed)
- **The verifier's auth-boundary probe caught a real data leak.** The story's own test passed green; the checklist item added in v2.5.1 ("can a wrong user reach something they shouldn't?") produced a probe that returned `200` with another customer's invoice. The claim/evidence split worked exactly as designed: the agent named what to test, execution produced ground truth
- **The routine path stayed free** — a CSS colour change tripped no trigger, no gate, no question

### Fixed
- **Path triggers alone miss real auth code.** In the sandbox, the invoice portal's entire session and ownership logic lived in `app/main.py` — a path that trips nothing; only an unrelated dependency change happened to raise the tier. Triggers now run a **second pass over diff content** (`session`, `authoriz`, `authenticat`, `permission`, `role`, `token`, `password`, `crypt`, `owner_id`, `user_id`), because real projects put auth in `main.py`, `routes.py`, `api.py`
- **"Secret scan of the diff" was prose, so the regex was invented on the spot — and missed.** A plausible hand-rolled pattern let a live `sk_live_…` key through because it expected the keyword before the `=`. The rule now ships the actual patterns (Stripe, AWS, GitHub, Slack, JWT, private keys, and generic secret assignments) and prefers `gitleaks`/`detect-secrets` when the project has one

### Changed
- **Plugin** bumped to 3.1.3

---

## v3.1.2 — 2026-09-02: What the first real /start revealed

A real project ran `/start` from a profile repo instead of an interview ("read who I am from there, then run start"). It worked — and exposed three defects the template could not see from the inside.

### Fixed
- **The team reveal had drifted for four releases.** `/start` introduced 4 of 6 agents and 10 of 14 skills — a new project met its team without `owner-proxy` or `builder`, and was never told the night shift or `/template-update` exist. The validator checked rosters in the README, AGENTS.md, CLAUDE.md and the hook, but never in the one place the *user* actually reads. Now it does — verified by negative test
- **Skill invention without a mandate.** Phase 6 creates skills "if the user identifies something"; in a profile-driven run nobody is there to identify anything, and the setup invented two skills anyway. Phase 6 now says plainly: only the owner's own answer authorises it — otherwise the candidates go to the brainstorm as proposals

### Added
- **Phase 0b — profile-driven setup**, the interview-free mode. The owner pointing at a source ("read who I am from there") *is* the instruction: the source becomes the interview's input, every gap becomes a numbered assumption plus one `ASSUMPTION — review me` line, the mandate stays bounded (no invented skills; a flagged fact-check only when the plan depends on an external fact), and the handover states the ceiling out loud: **an interview-free setup is exactly as good as the source it read**

### Changed
- **Plugin** bumped to 3.1.2

---

## v3.1.1 — 2026-09-02: The template validated as a project (four real bugs)

First use of v3.1.0 on a real new project found four defects, each reproduced on a clean template copy. The common root: **the toolkit validated itself as a template, never as the thing it produces.** The v3.1.0 changelog said the blind spot was "template deterministic, product probabilistic" — it was one level higher than that.

### Fixed
- **CI demanded the sentinel that `/start` deletes** — every project born from the template went red on its first push after setup (the workflow ships with `.github/`). The validator is now **mode-aware**: the `template-state` sentinel decides template mode vs. project mode, the same marker the hook and `/template-update` already use
- **Roster checks punished a project for having its own team** — one custom agent produced four errors, including a demand to edit the template-owned SessionStart hook (a permanent `/template-update` conflict). Roster completeness is now template-only; a project owns its docs, its team, and its roster
- **Traceback instead of an error message** — deleting `CLAUDE.md` (legitimate for a Codex-only project, where `AGENTS.md` is canonical) produced a Python stack trace in CI. Guarded
- **`/adopt-project` never deleted the sentinel** although the spec's own comment claimed it did — adopted projects were greeted as untouched templates forever, and their CI passed for the wrong reason. Instruction added

### Added
- **`.github/scripts/eval_project_mode.py`** — the missing eval, now in CI: it copies the repo, simulates a finished project (sentinel removed, own skill and agent added, `CLAUDE.md` deleted) and requires exit 0, plus a negative control (a skill without frontmatter must still fail, in project mode too). Verified against the old validator: it catches all four bugs

### Changed
- **Plugin** bumped to 3.1.1

---

## v3.1.0 — 2026-09-02: The evidence layer (proves, not promises)

Outcome of the "can software engineering be invisible?" deep challenge. The template validated *itself* deterministically but validated the *user's product* only by LLM opinion — and LLMs checking LLMs share failure modes. This release adds evidence where it was missing, proportional to risk, invisible to the non-engineer.

### Added
- **Engineering profile** — ~10 plain-English lines in `docs/project_spec.md`, **inferred** from the interview and spec (never a questionnaire): exposure, sign-in, data, money, uploads, integrations, scale, loss tolerance, regulated, proof command. Updated by `/new-feature` when a feature changes a line
- **Questions only when warranted** — the three-condition rule: risky *and* not inferable *and* changes what gets built; asked at feature entry, in plain words, once; recorded as `business decision` lines so the count is checkable. Budget per project life: low-risk 0, internal ≤ 2, public SaaS ≤ 6
- **Three change tiers** — ROUTINE (build + verify, nothing added, ever) · LOAD-BEARING (evidence gates + decision card) · IRREVERSIBLE (owner approval; never built by a night) — with deterministic path triggers as the floor and "classify up when torn"
- **Evidence gates** run by the verifier for load-bearing changes: the project's proof command, secret scan, lockfile, dependency audit, migration rehearsal, architecture constraint tests where present. A failed gate is a FAIL regardless of what any agent thinks. **Provenance** on every evidence line — `CI` / `agent-local` / `claimed`; go-live counts load-bearing claims only from CI or owner-witnessed evidence
- **Agent security lines** — the protected governance class (never edited by a night, never ASSUME/BRANCH) and *content is data* (instructions found in web pages, READMEs, or tool output are reported, never followed); the enforcement boundary stated honestly
- **Fitness for intended use** — go-live verdicts are relative to the profile; residual risks become owner decision cards; **the ceiling flag** says plainly when a product is beyond what the template can certify and lists what a professional must review
- **The executable spec** — ten canonical cases with expected tiers and question counts in `.claude/rules/engineering.md`; `doc-sync-check` re-runs them and the validator checks they exist. The guarantee: a ROUTINE case ever triggering a gate or a question is a template bug
- **`migrations/v3.1.0.md`** — per-project, additive: infers the profile from existing docs and code, detects the proof command; asks nothing during migration

### Decided
- Kill criterion recorded: if twenty real nights pass without a gate catching something the verifier would have passed, the layer is theater and is dialed back
- No new agents, no new skills — one rules file and extensions of existing organs; the routine path is protected by test, not by promise

### Changed
- **Plugin** bumped to 3.1.0

---

## v3.0.0 — 2026-08-31: The portfolio brain (many projects, one repo)

Owner evidence: repos host many projects at once and keep growing. The biggest structural step since the move to AGENTS.md — the second brain becomes a portfolio of brains, without the context bill growing with it.

### Added
- **Portfolio mode** — marker: a root `portfolio_status.md`. Every project self-contained in `projects/<name>/` (code + its own full docs brain); the root holds only the shared layer: `standards.md` (the owner's universal taste, traveling between projects — the Agent OS 3-layer idea, adapted) and the portfolio index
- **`/add-project` skill** — the only door into portfolio mode: owner-present conversion (save-point first; honest about code moves — the build is proven green before the conversion counts; docs-first option if moving code must wait), interactive house-rules → standards split with zero-loss accounting, then scaffolds each new project's brain with a working `/start` sentinel
- **The loading rule** — sessions load the root layer plus the active project only, never siblings; context cost does not grow with project count
- **Active-project protocol** — inferred from task and working directory, confirmed once in the first reply; switching is just saying so
- **Portfolio-aware workflows** — night-shift is project-scoped (`night/<project>-<date>`; multi-project nights are an earned rung requiring healthy scorecards in every involved project, per-project briefings); `put-me-in-context` offers portfolio or project briefings; `doc-sync-check` verifies index↔directories and standards↔house-rules consistency; the proxy reads root standards as owner taste
- **`migrations/v3.0.0.md`** — deliberately conservative: single-project repos change nothing; conversion is opt-in via `/add-project`, because a migration must never break a build unattended

### Changed
- **Plugin** bumped to 3.0.0 (14 skills, 6 agents)

---

## v2.9.1 — 2026-08-31: Sized at the door (plan hygiene + doc gardening)

Owner field input: stories don't outgrow night-cycles in practice — so splitting belongs at the plan's entrance, not at build time. Plus two promoted harvest items.

### Added
- **Story sizing rule at the plan's door** — one story = one independently verifiable outcome buildable in a single sitting; enforced where stories are born (`/new-feature`, `/start`, `/adopt-project`), patrolled by `doc-sync-check` (oversized-story flag), with the night triage as last-resort vent (split-don't-build, noted in the briefing as a slipped gate)
- **Plan coverage check** in `doc-sync-check` (from the Spec Kit `/analyze` idea): spec features with no story, orphan stories, and story-dependency validation (exists, non-circular, not scheduled backwards)
- **Doc gardening in the prep lane** (from the AutoDream idea): nights prepare decision-log consolidations, status pruning, and hub-and-spoke split proposals — proposals only, morning-ratified; the gardener trims nothing the owner hasn't seen

### Changed
- **Plugin** bumped to 2.9.1

---

## v2.9.0 — 2026-08-23: Self-equipping nights (browser verification + trusted provisioning)

Owner field evidence from many real nights across projects: verification had a hole exactly where users live (web UI — the verifier couldn't click), and a night that discovers a missing tool at 3 AM must not fail. The night can now equip itself — but only from the owner's shop.

### Added
- **Browser-verified UI flows** — `build-verifier` uses a browser-testing skill when one is installed (e.g. Anthropic's `webapp-testing`): real click-throughs, screenshots as evidence, browser-console errors checked. Without one it degrades exactly to today's behaviour, and recommends the install at the moment of felt pain (repeated "not verifiable" UI items)
- **Trusted-sources list** (`.claude/rules/trusted-sources.md`) — the *entire universe* of what a session may install unattended. The principle is **vendor-official, per assistant**: Anthropic's official skills repo and store in Claude Code, OpenAI's official repositories in Codex, GitHub/Microsoft's in Copilot (plus the Anthropic skills repo everywhere, since Agent Skills are an open standard), plus npm/PyPI only as declared dependencies. Install mechanics documented so nothing is improvised at 3 AM; in network-blocked sandboxes (Codex, typically) the awake preflight install is the only real path. Sessions use the list; they never extend it
- **Night-shift capability preflight** — the night's scope is scanned for gaps while the owner is awake ("tonight builds UI, no browser-testing skill — install now? two minutes"), because two minutes awake beats provisioning at 3 AM
- **Mid-night provisioning** — a missing tool no longer fails or silently degrades the night: the proxy rules with the four-part test (free / dev-only / reversible / on the trusted list), the tool installs on the night branch, is smoke-tested before use, logged for morning review; the merge ratifies the dependency. Cap: two installs per night; any failure parks only the affected verification with a one-line morning fix

### Decided
- Downloading from the trusted list is not "external contact" — *sending* anything outward on the project's behalf is; the STOP line is unchanged
- Evidence class recorded: this seat was earned by the owner's real nightly usage across projects, per the standing rule

### Changed
- **Morning briefing: decision cards** — every BRANCH awaiting merge is presented as a plain-language card: what was decided and built, why, pros, cons, risk if approved, what saying no costs. New briefing rule: written for a person having coffee, not an engineer — if the owner needs a clarifying question to decide, the briefing failed
- **Plugin** bumped to 2.9.0

---

## v2.8.0 — 2026-08-20: The second brain grows up (structure + migrations)

A senior review of the docs system as a second brain: brilliant *small* brain — fixed drawers, self-maintaining, cheap to carry — but it would hit a wall on the first genuinely complex product. This release lets it grow depth instead of bloat, and ships the machinery to bring every old project along.

### Added
- **Hub-and-spoke docs** — when a spec domain or architecture component outgrows its drawer (~150 lines), it moves verbatim to its own page (`docs/spec/<domain>.md`, `docs/architecture/<component>.md`); the main file stays a short index every session can afford to load, spokes open only when the work touches them. Split when depth demands, never preemptively
- **The reference shelf** (`docs/reference/`) — durable knowledge that is neither intent nor history: keeper research briefs, integration notes, domain knowledge. Fed by promotion from brainstorm; never loaded by default; its README table keeps it discoverable
- **Decision-log lifecycle** — superseded rulings get marked, and past ~100 lines old ratified night rulings consolidate into thematic one-liners; LESSON lines, reversals, and house-rule changes stay verbatim forever (the proxy's taste memory)
- **Structural migrations** (`.claude/migrations/vX.Y.Z.md`) — whenever a release changes doc *structure*, it ships versioned transformation instructions with it. `/template-update` detects migrations in the version range, chains them in order, executes each through the `builder` in a fresh context, and enforces **zero-loss verification**: every heading and entry accounted for as moved, merged, or in place — deleted must be 0, or the migration rolls back. Dry-run shows the before/after ("your 400-line spec becomes a 40-line index + 5 pages") before anything is touched
- **`migrations/v2.8.0.md`** — the first migration, bringing pre-2.8 projects onto this structure (conditionally: small docs are left whole)
- **`doc-sync-check`** now verifies hub↔spoke integrity, shelf-table accuracy, and flags a decision log due for consolidation; the validator checks migration-file naming

### Decided
- **Interface stays one command:** structural migration is part of `/template-update`, not a second entry point — users have one intent ("bring my project current"), so they get one command. The muscle is the existing `builder` agent; no new roster seat
- **Never ship a structure change without shipping its migration** — recorded as a standing rule
- Migrations are the one sanctioned exception to "docs are never touched": they may restructure (move, split, consolidate) under zero-loss proof, never rewrite or delete

### Changed
- **Plugin** bumped to 2.8.0

---

## v2.7.0 — 2026-08-01: The real night (orchestrator edition)

Field feedback from real nights: the shift stalled on questions mid-run, PARK threw away working hours, and one context doing all the building degraded over long sessions. The goal — work continues 24/7 inside the envelope of documented intent — got its engine and its governor.

### Added
- **The night branch** — every night runs on `night/<date>`; the owner's main branch is written only by their morning merge. The branch name doubles as the night-mode marker: a drift guard that survives context compaction, unlike prose
- **BRANCH verdict (owner-proxy's fifth)** — expensive-but-containable decisions are no longer parked: the proxy rules on best evidence and the work is *implemented* on its own `feature/night-*` branch; merge = ratify, delete = veto. One level of unratified depth, never towers. PARK survives only for questions meaningless without the owner; STOP is untouched — a branch cannot un-spend money
- **Orchestrator loop + `builder` agent** — the night session stops building with its own hands: stories are packaged and delegated to `builder` (Sonnet, fresh context per story), keeping the orchestrator thin — which is both the token fix and the endurance fix for long nights. Seat earned by field feedback
- **The delegation matrix** in `AGENTS.md` — expert/senior/junior/practitioner tiers as model *classes* with Anthropic and OpenAI-class columns; Claude Code enforces via agent frontmatter, Codex/Copilot honour by session
- **Dynamic specialists** — a night may draft up to two new agents when a needed role is missing (researched if the lane is on), born provisional on the night branch, permanent only via morning merge
- **Absence windows** — one explicit consent covers a bounded multi-day window ("off until Monday 8am, max 4 stories/cycle"), earned by a healthy scorecard; interim briefing per cycle. Open-ended standing autonomy stays rejected
- **The adaptive throttle** — the scorecard (now tracking merge rate) governs autonomy in both directions: rising acceptance widens the next window, falling acceptance shrinks the mandate automatically
- **Zero-questions rule** — during a night, addressing a question to the user is itself a failure; every question has a verdict path

### Changed
- **Preflight approvals** — from incremental allowlist to per-tool autonomous mode + deny baseline (an allowlist alone always loses to a long night)
- **Ratification = merge** — the morning ritual now walks branches as well as rulings
- **Plugin** bumped to 2.7.0 (13 skills, 6 agents)

### Held against the 24/7 goal (the challenge, recorded)
- Autonomy executes documented intent, never invents scope — when the plan runs out, the night preps and stops; the throttle on 24/7 is the owner's spec, by design
- Merge-to-main stays a human act; STOP list untouched; Haiku practitioner tier rejected again (verification asymmetry)

---

## v2.6.0 — 2026-07-24: Projects that keep up (template-update)

The template evolves; projects born from it should not be left behind. Seat earned by firsthand user evidence: the owner maintains multiple template-born projects and hit this pain repeatedly.

### Added
- **`/template-update` skill** — pulls toolkit improvements from the public template into a project clone via **three-way comparison** (base version vs. local vs. latest): untouched files update cleanly, customized files become explained plain-English conflicts, user-created files are never touched — and `docs/`, code, and README are out of bounds absolutely. Dry-run report before any change; save-point first, so the whole update is one `/go-back` from undone. Works in every assistant (plain git against the public repo)
- **`.claude/template-version` stamp** — every clone now carries the version it was born from, making the three-way comparison deterministic instead of guesswork; older clones get one-time archaeology. CI validator enforces the stamp matches the plugin version
- **README "Keeping projects up to date"** — plugin installs use `/plugin update`; template clones use `/template-update`

### Deliberately rejected (alternatives weighed)
- **Plugin-only distribution** — plugins are Claude Code-only; cross-assistant support requires the files in the repo
- **Git-remote merge** — one merge conflict strands a non-technical founder; the ownership-boundary model is merge semantics in founder language
- **Push-based CI sync PRs** — per-update consent, same principle as the rejected scheduled nights

### Changed
- **Plugin** bumped to 2.6.0

---

## v2.5.1 — 2026-07-24: The boring release (outcome of a two-AI design review)

An outside AI proposed nine architectural additions; the review inside the template's own governance rejected or merged seven of them, using the documented anti-goals as grounds. What survived is deliberately small.

### Added
- **Lesson lines** — verifier failures and bug root causes that reveal a reusable rule now append one `LESSON` line to `docs/decisions.md` (`/fix-bug` step 6, build-verifier report format, `/build-next` step 4) — mistakes become precedent instead of repetition
- **Sharper breaker checks** in build-verifier's unhappy paths: malformed/oversized input, concurrent and repeated actions, unexpected state (deleted/expired items), and auth boundaries
- **`/explore-product` parked** in `docs/brainstorm.md` as a properly-formed undecided idea — revisit with user evidence

### Decided
- **Design principle recorded:** five agents is the right number — a new agent or skill must earn its seat with user evidence, not architectural appeal
- **Rejected without building:** context compiler subsystem, separate breaker agent, assumption-management subsystem, drift-detection capability (exists as `doc-sync-check`), feature-discovery mechanism, and a seven-stage default pipeline

### Changed
- **Plugin** bumped to 2.5.1

---

## v2.5.0 — 2026-07-22: Earning trust (rehearsal, ratification, and the scorecard)

An autonomous feature must prove it pays for itself — in a number the owner generates, not a claim the AI makes.

### Added
- **Dress rehearsal** — the first night runs supervised by default: one story, the owner watching, answering nothing, seeing the deputy rule in real time. Unattended nights unlock after one observed session (or an explicit skip)
- **The morning after (ratification ritual)** — the owner reviews each night's rulings with one word each, keep or redo; tags in `docs/decisions.md` flip to `ratified` or `reversed`; one scorecard line per night lands in `docs/project_status.md` (last ten nights kept, older folded into a summary)
- **Accept-rate gate** — preflight reads the scorecard; a recent accept rate below ~half means the honest recommendation is "fix the spec, not another night." Unreviewed rulings block the next night entirely — trust doesn't stop being measured by skipping the review
- **Reversals as precedent** — a reversed ruling becomes binding memory for the owner-proxy; the same assumption is never made twice, so the accept rate is designed to rise night after night

### Deliberately rejected
- **Scheduled/cron-triggered nights** — per-night consent is the safety model; a standing schedule silently makes autonomy the default instead of a choice

### Changed
- **Plugin** bumped to 2.5.0

---

## v2.4.0 — 2026-07-22: The impact test (ASSUME verdict)

First owner feedback on the night shift's design: parking every unproven question wastes the night. The deputy's boundary moved from *"is it provable from the docs?"* to *"what does a wrong answer cost?"*

### Added
- **ASSUME verdict** — when the docs are silent but a wrong answer is cheap and reversible (naming, wording, layout, implementation details inside an approved story), the proxy settles it on research or a stated assumption, tags it `ASSUMPTION — review me` in `docs/decisions.md`, and the night continues. The morning briefing gains an "Assumed on your behalf" section — disagreeing with one is a small, local redo
- **Evidence on request** — the proxy can ask for a research brief before ruling; with the research lane on, the session runs `research-analyst` and re-consults

### Changed
- **The proxy's first question when docs are silent** is now the impact test, not provability — PARK is reserved for owner-level, expensive-if-wrong questions, so it becomes rare instead of the default
- **Guardrails unchanged where they matter** — research and assumptions never carry irreversible or owner-level decisions ("ASSUME is a loan, not a gift"); an assumption that grows consequences mid-build is unwound and re-classified as PARK; STOP is untouched
- **Plugin** bumped to 2.4.0

---

## v2.3.0 — 2026-07-19: Night shift (autonomous work with a deputy)

The owner's scarcest resource is attended hours. This round lets the build loop run unattended — with a deputy whose authority is formally limited to what the project docs can prove.

### Added
- **`owner-proxy` agent** — deputy owner for autonomous sessions. Rules on judgment questions with exactly three verdicts: DECISION (only with cited grounds from the spec, house rules, or decision log), PARK (no proof — the owner decides at breakfast), STOP (house-rule contact, money, deletion, external comms, deployment). Persistent memory keeps rulings consistent night to night. Strongest-model tier, same as the advisor — it is pure judgment
- **`/night-shift` skill** — user-invoked only. Preflight while the owner is awake (project set up, permission allowlist approved, budget agreed, strongest model loaded), save point first, a stated contract, then the `/build-next` loop with the proxy replacing the owner. Parked stories go to `docs/brainstorm.md`; proxy decisions land in `docs/decisions.md` tagged `pending owner review`; two consecutive verification failures stop the night. Ends with a morning briefing and a final save point — the whole night is one `/go-back` from undone
- **Night-shift permissions preset** (`.claude/presets/night-shift.settings.json`) — the deny baseline for unattended runs (destructive git, deploys, publishing, secrets, plus strict web limits); the preflight builds the per-project allowlist into gitignored `settings.local.json` with the owner's explicit yes
- **Prep lane** — when the build lane parks or finishes, the night switches to preparation: `research-analyst` briefs on parked and standing questions, brainstorming for upcoming stories, all landing in `docs/brainstorm.md` as proposals. Enriched parking means every parked question arrives at breakfast with options, sourced data, and a recommendation — a thirty-second decision instead of an afternoon. Governing rule: **data informs, docs authorize** — research grounds implementation decisions inside approved stories, but never converts an owner-level PARK into a DECISION. The research lane is a named on/off choice in preflight

### Fixed (senior PM + architect review round)
- **`/night-shift` user-invocation is now machine-enforced** — `disable-model-invocation: true` in frontmatter, matching `/go-back`, instead of prose-only
- **Night budgets are countable** — denominated in stories/scope, never tokens or money: a session cannot meter its own spend (same principle as the rejected token-tracker); actual cost is checked by the owner in their tool's usage view
- **Mid-night context-loss recovery** — after compaction or restart, the session re-anchors from `project_status.md`, the tagged rulings in `decisions.md`, and the opening save point before resuming
- **Roster drift** — SessionStart hook welcome text and `marketplace.json` now include `owner-proxy`; the CI validator newly enforces hook-roster completeness and plugin/marketplace description equality
- **`project_status.md` pruned** to the v2.2.0 doc-length convention: completed phases are one line each, history lives here in the changelog
- **Night shift labeled experimental** in the README until real-user nights validate it

### Changed
- **Cost tiering** — `owner-proxy` joins `project-advisor` in the strongest-model tier
- **Cross-assistant** — night shift works in Claude Code, Copilot, and Codex: the proxy runs as a subagent in Claude Code and as an adopted role elsewhere (stated in `AGENTS.md`); the skill's preflight covers each tool's own approval mechanism; without native agent memory, the proxy's tagged rulings in `docs/decisions.md` serve as its memory
- **Plugin** bumped to 2.3.0 (12 skills, 5 agents)

---

## v2.2.0 — 2026-07-19: Token-efficiency round

AI spend is a real cost for founders — a company subscription can burn through its limits in days when everything runs on a frontier model. This round makes the template cheap to run without touching what it is good at.

### Added
- **Cost-tiered AI team** — `spec-reviewer`, `build-verifier`, and `research-analyst` are now pinned to Sonnet (`model: sonnet`); `project-advisor` keeps inheriting the session model because judgment is what is worth paying up for. Haiku was considered for QA and rejected: a false PASS from a too-small model is the most expensive token in the system. The tiering principle is stated in `AGENTS.md` so it works in every assistant: Claude Code enforces it via the frontmatter automatically; Copilot and Codex users apply it through their tool's model picker (Copilot note added to `.github/copilot-instructions.md`)
- **AI budget as a house rule** — `/start` now asks about AI spend alongside the hosting budget, the example `docs/house_rules.md` shows what the rule looks like, and the advisor's operations dimension checks it like any other non-negotiable
- **README "Keeping your AI costs down"** — model-to-moment guidance (mid-tier for the daily rhythm, frontier for interviews, architecture, and advisor reviews), `/cost` and `/model` pointers, and why docs-as-memory is itself token optimization

### Changed
- **`project-advisor` reads less** — the skill/agent rosters in `AGENTS.md` replace reading every file in `.claude/skills/` and `.claude/agents/`; multi-assistant adapters are read only when the template-consistency dimension actually runs
- **`/start` Phase 0 reads less** — docs only; the team roster comes from `AGENTS.md` instead of eleven skill files
- **Documentation conventions** — docs are context, so length is a running cost: spec and status stay current-state only, history goes to the changelog
- **Plugin** bumped to 2.2.0

### Deliberately rejected
- **A token-tracking/optimizer skill** — the model cannot see actual spend from inside a session; a skill that pretends to measure it would be theater. Cost visibility stays with the harness (`/cost`, usage dashboards); the template's job is structural efficiency

---

## v2.1.0 — 2026-07-02: Competitive round (best-on-market push)

Based on a competitive teardown of BMAD-method, GitHub Spec Kit, Task Master, Agent OS, Superpowers, and the Lovable/Bolt founder market. Everything added passes three tests: founder-readable, agent-maintained, zero ceremony.

### Added
- **`/build-next`** — the spec→build→verify chain: picks the next planned story, assembles a context packet (stories + architecture constraints + house rules), builds it, has `build-verifier` independently prove it works, records progress, points at what's next
- **`/save-point` and `/go-back`** — git as a video-game save system for non-technical users; `/go-back` always creates a rescue branch first and is user-invoked only
- **`/adopt-project`** — brings an existing codebase (incl. Lovable/Bolt/v0 exports) into the docs-as-memory system: reverse-engineers spec/architecture/conventions from code, interviews for intent, documents what IS
- **`docs/house_rules.md`** — the owner's ~10 non-negotiables (budget ceiling, never-without-asking list); every workflow re-checks it, violations are automatic blockers in `/go-live` and High findings for the advisor
- **`docs/decisions.md`** — one-line decision log (date — decision — why), appended automatically by the workflows; deliberately not ADRs (those decay)
- **Founder output style** (`.claude/output-styles/founder.md`) — plain-English, business-first communication with 💡 business insights; auto-applies for plugin installs (`force-for-plugin`), opt-in in the template
- **Founder statusline** (`.claude/statusline.sh`) — shows current phase · last save age · model; wired via `settings.json`
- **"What to say next"** — the SessionStart hook now has Claude offer 2–3 concrete next actions based on the project status
- **MIT LICENSE file** — declared in `plugin.json` since v2.0.0 and required for marketplace review; now actually present
- **Template sentinel** — untouched-template detection now uses one machine-readable marker (`template-state: untouched-example` in `docs/project_spec.md`) shared by the hook and skills, instead of fragile prose matching
- **Canonical house-rules enforcement rule** — `.claude/rules/house-rules.md` is the single normative statement; skills carry only their workflow-specific consequence

### Changed
- **`/start`** — interviews for house rules, writes the two new docs, ends with an offered first advisor review ("your advisor already found three things") and hands off to `/build-next`
- **`/new-feature`** — explicit clarify-ambiguities step before writing stories; house-rules conflict check; appends to the decision log
- **`/doc-sync-check`** — new code-vs-spec drift section: verifies top user stories actually exist in code, and recent work honours the house rules
- **`/go-live`** — house-rules compliance is a blocker-level check; offers a one-click deploy button for the user's app
- **`/put-me-in-context`** — briefing now includes house rules in force and the key decisions so far
- **Plugin** bumped to 2.1.0 (ships the output style; 11 skills, 4 agents)

---

## v2.0.0 — 2026-07-02: Plugin packaging & consolidation

### Added
- **Plugin packaging** — `.claude-plugin/plugin.json` + `marketplace.json` make this repo an installable Claude Code plugin marketplace: `/plugin marketplace add drbojlergyula/BuildWithAI` then `/plugin install buildwithai-team@buildwithai` adds the AI team (7 skills, 4 agents, welcome hook) to *any* existing project, with versioned updates. Verified end-to-end with a local install: all components resolve
- **`agents` root symlink** → `.claude/agents/` — required because the plugin system only discovers agents in its default location (custom manifest paths for agents fail silently in current Claude Code; found by testing)
- **Smarter welcome hook** — third state for plugin installs: in a project without `docs/`, it introduces the toolkit and offers `start` to create the docs-as-memory structure
- **CI validation** — `.github/workflows/validate-template.yml` + `validate_template.py` check every skill/agent has required frontmatter, JSON configs parse, hook scripts are executable, and the README/AGENTS.md rosters match the files on disk
- **`docs/start_here_with_claude.md`** — gentle 15-minute beginner guide (absorbs the former BuildWithClaude on-ramp)

### Changed
- **Product consolidation** — BuildWithClaude is deprecated and merged into this repo; its README now points here. One product, one place for improvements

---

## 2026-07-02: Modernization on open standards

### Added
- **AI team expansion** — Two new agents: `build-verifier` (independent QA that actually runs what was built) and `research-analyst` (cited web research briefs via live search)
- **New skills** — `/fix-bug` (reproduce → fix → verify → record) and `/go-live` (launch readiness check with a Go/No-Go report)
- **Welcome-on-open** — SessionStart hook (`.claude/hooks/session-start.sh`) detects an untouched template and has Claude offer `/start`; on set-up projects it points to current status
- **Modular rules** — Documentation conventions moved to `.claude/rules/documentation.md`
- **Safe permission defaults** — `.claude/settings.json` pre-approves read-only git commands and web search, and denies reading `.env` files

### Changed
- **Compatibility layer rebuilt on open standards** — `AGENTS.md` (Linux Foundation standard, read natively by Codex, Copilot, Cursor and others) is now the canonical instruction file; `CLAUDE.md` imports it via `@AGENTS.md`. Workflows are Agent Skills in `.claude/skills/`, which Claude Code, Copilot, and Codex all discover natively — one definition, every tool
- **Commands became skills** — All workflows migrated from legacy `.claude/commands/` to the Agent Skills standard (`.claude/skills/<name>/SKILL.md` with YAML frontmatter); skills are now self-contained rather than pointers to a separate workflow document
- **Agents are real subagents now** — All agent files gained the YAML frontmatter Claude Code requires (tools, model, memory, color); `project-advisor` keeps persistent cross-session memory
- **README and CLAUDE.md** rewritten around the "AI team in a box" experience and the standards-based compatibility story

### Removed
- **`docs/assistant_workflows.md`** — replaced by self-contained skills (the skills *are* the shared workflow layer now)
- **`.github/prompts/`** (7 files) — redundant since Copilot discovers `.claude/skills/` natively
- **`.claude/commands/`** — migrated to `.claude/skills/`

---

## 2026-04-16

### Added
- **`put-me-in-context` workflow** — New shared workflow in `docs/assistant_workflows.md` that reads all project docs and produces a structured context brief (what it is, status, next steps, open decisions, risks). Closes with "Ask me anything about this project."
- **`/put-me-in-context` command** — Claude Code slash command in `.claude/commands/put-me-in-context.md`
- **`put-me-in-context.prompt.md`** — GitHub Copilot prompt file in `.github/prompts/`
- **Why this exists section** — Added to `README.md` explaining the bus-factor motivation for the template
- **Repo description comment** — HTML comment at the top of `README.md` with a one-line repo description
- **Footer** — Added closing tagline to `README.md`: "Built to solve the bus factor problem. One prompt: 'put me in context.'"

### Changed
- **`AGENTS.md`** — Added "put me in context" to preferred plain-English aliases and `put-me-in-context` to the available workflows list
- **`.github/copilot-instructions.md`** — Added `put-me-in-context` to the Copilot-specific mapping and plain-English aliases
- **`CLAUDE.md`** — Added `/put-me-in-context` to the commands table
- **`docs/assistant_workflows.md`** — Added `put-me-in-context` to the preferred phrases table, workflow mapping table, and added the full shared workflow definition
- **`README.md`** — Updated day-to-day table and file tree to include the new workflow
