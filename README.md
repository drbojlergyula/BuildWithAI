<!-- repo-description: A starter template that gives your project an AI team that builds, checks and challenges its own work, and keeps every decision in plain documents — works with Claude Code, Codex, and GitHub Copilot from one set of files. -->

# BuildWithAI

**One project brain. One AI team. Every assistant.**

A starter template for building software with AI coding assistants. It gives your project a documentation "brain" that any assistant can read, plus a pre-built team of AI specialists — and thanks to the open standards the industry converged on ([AGENTS.md](https://agents.md), [Agent Skills](https://agentskills.io), both under the Linux Foundation), the *same files* work in **Claude Code, OpenAI Codex, and GitHub Copilot**. No adapters, no duplication, no drift.

> **New to all of this?** Read the [gentle start-here guide](docs/start_here_with_claude.md) — zero to a set-up project in 15 minutes, no experience needed. (It replaces the former BuildWithClaude repo, which has merged into this one.)
>
> **Already have a project?** You don't need the template — install the AI team as a plugin:
>
> ```
> /plugin marketplace add drbojlergyula/BuildWithAI
> /plugin install buildwithai-team@buildwithai
> ```

---

## Why this exists

Most project knowledge lives in one place: someone's head. When they are sick, you call them. When they leave, it is gone. Documentation is a snapshot — accurate the day it was written, stale the day after.

This template gives every project a brain. Every decision, idea, and change lives in AI-readable Markdown, structured from day one. The result is one prompt that answers everything: **"put me in context."**

And because your team may not all use the same AI tool, everything here is built on the open standards all major assistants now share:

| Standard | What it does here | Who reads it |
|---|---|---|
| **AGENTS.md** | The project's canonical instructions | Codex, Copilot, Cursor, Zed, Jules, … (Claude Code via `CLAUDE.md` import) |
| **Agent Skills** (`.claude/skills/`) | The guided workflows — one definition, every tool | Claude Code, Copilot, Codex natively |
| **Subagents** (`.claude/agents/`) | The AI team — native in Claude Code, role instructions everywhere else | All, per AGENTS.md |

Clone it. Say hello. See what happens.

---

## What makes it different

Most templates give you empty folders. This one gives you **staff**:

| Your team member | What they do |
|---|---|
| 🧭 **project-advisor** | Senior advisor. Reviews everything, surfaces blind spots, tells you what to focus on next — and remembers its advice between sessions. |
| 🔍 **spec-reviewer** | Requirements analyst. Catches gaps in your plan on paper, where they are cheap to fix. |
| ✅ **build-verifier** | QA engineer. After a feature is built, independently runs it and proves it works. |
| 🌐 **research-analyst** | Market researcher. Investigates competitors, pricing, and technology choices on the live web and files a cited brief. |
| 🌙 **owner-proxy** | Your deputy. During a `night-shift` it decides what your docs prove, settles cheap questions with research or a flagged assumption, implements the expensive-but-containable calls on their own branches for your morning merge — and parks only what truly needs you. |
| 🥊 **challenger** | Devil's advocate. When a change touches sign-in, people's data, or money, two or three of these review it from different angles without seeing each other's notes — objections need evidence, and you decide what is left disputed. |
| 🔨 **builder** | Implementation specialist. Takes a packaged story and builds it in a fresh context with evidence to show — the workhorse the night-shift orchestrator delegates to. |

And underneath, invisibly: **it proves, not promises.** Every change is weighed by risk — a pink button stays a two-second change forever, while a login, an upload, or a payment triggers real checks (tests, secret scan, dependency audit, migration rehearsal) before "done" is allowed — and the launch report tells you honestly what the product is fit for, and when it's time to bring a professional.

Plus guided workflows for the whole life of the project — including `build-next`, the daily rhythm that builds the next planned feature and has QA verify it, and `save-point`/`go-back`, git wrapped in video-game language:

`start` (or `adopt-project`) → `build-next` → `save-point` → `new-feature` → `fix-bug` → `put-me-in-context` → `doc-sync-check` → `go-live`

And when the day runs out: **`night-shift`** *(experimental — share your first morning briefing!)* keeps the project moving while you're off. It runs as an **orchestrator on its own night branch**: stories are packaged and delegated to tiered builders (your strongest model only where judgment lives — the matrix in `AGENTS.md` keeps the rest cheap), an independent verifier proves each one, and the owner-proxy rules on every question so nothing waits for you: what your docs prove gets decided, what's cheap gets assumed with a flag, and the expensive-but-containable calls get **implemented on their own feature branches** — merging is your morning ratification, deleting is your veto. Your main branch is untouched until you merge. Autonomy is earned, not switched on: the first night is supervised, every night is scored on how much you actually keep, healthy scorecards unlock multi-day **absence windows** ("off until Monday"), and falling scores shrink the mandate automatically — the honest fix is always your spec, not a longer night. When the plan runs out, the night preps your next decisions and stops: it executes your documented intent, never invents scope. Every night starts with a save point and ends one `go-back` from undone.

---

## How the team works together

You are the boss. The assistant you talk to is your general manager: it breaks the work down, hands it out, checks what comes back, and brings you the decisions that are yours. Here is what that looks like in practice.

**One small thing?** Say what you want. It gets built and checked. Nothing else happens — no meeting, no paperwork.

**A whole feature?** Say "build the checkout feature". You get a short plan first — what gets built in which order, and by whom — and you say yes once. Then one builder at a time does the work, each starting with a clean head and a written brief, and an independent checker runs every piece before it counts as done.

**Something risky?** When a change touches sign-in, people's data, or money, passing the tests is not enough. Two or three reviewers read it, each looking for a different kind of trouble: *could the wrong person get at this? does it do what was promised? will it break next month?* They work separately and never see each other's notes, so they cannot talk each other into agreeing. Every objection must point at the exact place and say why it matters. The builder fixes it or explains why not. If they still disagree, **you** decide — and you see both sides in their own words.

**Need a specialist?** Say "hire me someone for the Hungarian help texts". Before anything is created you get a one-paragraph card: what the hire is for, why your existing team is not enough (sometimes the honest answer is "it is"), what it may touch, and when it gets let go. You approve it. At most five hires at once — and anyone who stops being useful is proposed for dismissal.

**Want to know what it cost?** Every job handed to a team member leaves one line in a ledger: who did it, on which model, how much AI usage the tool reported, and what proof came back. It is a floor, not a bill — it counts the team's work, not the general manager's own, and never pretends to know your invoice.

**It remembers how you do things.** The second time your project does the same kind of job — adding a product type, publishing a preview — the assistant offers to write the steps down as a short recipe, so the next session simply knows them. You say yes once. A recipe can describe *how to do* a job and nothing more: it can never give the assistant new permissions, and never tell it to skip a check. Ten at most; the ones nobody uses are offered up for removal.

**The template gets better because you use it.** When your project trips over a mistake in the template itself, the assistant notes it. With your yes, that note goes back to the template's makers — about the template only, never your product, your code, or your customers.

**What the team deliberately does not do:** hold meetings. Agents here do not chat with each other until they agree. Studies of that pattern found that agents drift toward whatever the majority says, talk each other out of right answers, and use two to three times as much doing it. Here work goes out as a brief and comes back as a report, and disagreements come to you.

---

## Quick start

**1. Get the tools**

- [Git](https://git-scm.com) and [VS Code](https://code.visualstudio.com)
- One (or more) AI coding assistants: [Claude Code](https://claude.com/claude-code), [Codex](https://developers.openai.com/codex), or [GitHub Copilot](https://github.com/features/copilot)
- A free account at [github.com](https://github.com)

**2. Copy this template**

On the GitHub page, click **"Use this template" → "Create a new repository"**, name it, and click Create.

**3. Download it**

```
git clone https://github.com/YOUR-USERNAME/YOUR-PROJECT-NAME.git
```

Open the folder in VS Code (**File → Open Folder**).

**4. Start the setup interview**

| Tool | Do this |
|---|---|
| Claude Code | Just open it — the template greets you and offers `/start` |
| Codex | Run the `start` skill, or say "start project setup" |
| GitHub Copilot | Run the `start` skill, or say "start project setup" |

Your assistant interviews you about your idea (5–10 minutes), fills in every project document, proposes a stack and an MVP plan, then introduces your AI team.

**5. Build — one verified feature at a time**

> `/build-next`

Your assistant picks the next story from the plan, builds it, has the QA agent independently verify it works, records the progress, and tells you what's next. That's the daily rhythm.

**Already have code?** (Including a Lovable / Bolt / v0 export that hit the wall.) Run `adopt-project` instead of `start` — it reverse-engineers the docs from your codebase and sets up the memory system around what exists.

---

## Day to day

Skills answer to slash commands, their names, or plain English — whichever your tool supports:

| When | Workflow | Plain English |
|---|---|---|
| Build the next thing in the plan | `build-next` | "build the next feature" |
| Build a whole feature in one go | `build-next` | "build the whole checkout feature" |
| A risky change needs a second opinion | automatic for sign-in, data, money · agent: `challenger` | "challenge this change" |
| You need a specialist on the team | — | "hire me someone for X" |
| Teach the team a job it keeps repeating | — | "remember how we do this" |
| See who is on the team and what their work cost | `put-me-in-context` · `docs/ledger.md` | "who is on the team, and what has it cost?" |
| Save your progress (like a game) | `save-point` | "save my progress" |
| Something went wrong — rewind | `go-back` | "go back to before X" |
| Need a full project summary | `put-me-in-context` | "put me in context" |
| Adding something new | `new-feature` | "add a feature to the spec" |
| Something is broken | `fix-bug` | "fix this bug" |
| Finished a piece of work | `update-docs-and-commit` | "update docs and commit" |
| Bringing existing code in | `adopt-project` | "adopt this project" |
| Feeling stuck or unsure | agent: `project-advisor` | "run the project advisor" |
| About to build from the spec | agent: `spec-reviewer` | "review the spec" |
| Just built a feature | agent: `build-verifier` | "verify the build" |
| Need outside facts | agent: `research-analyst` | "research what competitors charge" |
| Docs feel stale | `doc-sync-check` | "check the docs for consistency" |
| Ready to launch | `go-live` | "are we ready to go live?" — a fitness report for *your* product's intended use |
| Leaving for the night | `night-shift` | "do the night shift" / "work autonomously until morning" |
| The template has new features | `template-update` | "update my project to the latest template" |
| The repo will host more projects | `add-project` | "add a new project to this repo" |

---

## Keeping your AI costs down

AI assistants bill by the token, and the fastest way to burn a monthly budget is running every small task on a frontier model. This template is built to be cheap to run:

- **The team is cost-tiered.** `spec-reviewer`, `build-verifier`, `research-analyst`, `builder`, and `challenger` do routine work — checklist reviews, QA runs, web research, building well-specified stories, reviewing risky changes — and are meant to run on a mid-tier model; `project-advisor` and `owner-proxy` deserve your strongest one, because judgment is what is worth paying for. Claude Code enforces this automatically (the agents are pinned to Sonnet); in Copilot or Codex, honour the tier with your tool's model picker — the rule is stated in `AGENTS.md`, which every assistant reads. (We deliberately skipped Haiku for QA: a false "PASS" is the most expensive token in the system.)
- **The docs brain is itself the token saver.** A tight `project_status.md` read at session start replaces re-explaining your project in chat every day. Keep the docs pruned — the conventions in `.claude/rules/documentation.md` enforce this.
- **Match the model to the moment.** Up to v3.6.0, a mid-tier model asked in plain words did not start the team at all — no independent checker, no reviewers. Since v3.7.0 it does (measured on one task, two runs). Run the daily `/build-next` rhythm on a mid-tier model; switch up for the `/start` interview, architecture decisions, and advisor reviews. Every tool has a switch: `/model` in Claude Code (`/cost` shows session usage), the model picker in Copilot, `/model` in Codex.
- **You can see where the team's usage went.** `docs/ledger.md` records, per job, which team member ran, on which model, and how much usage the tool reported. It counts handed-out work only, so treat it as a floor — and nobody has to guess a number: where the tool reports nothing, the ledger says so.
- **Second opinions are for risky changes only — and they are not cheap.** Reviewers run when a change touches sign-in, data, money, or anything that cannot be undone — never for everyday work. In our benchmark a risky change with a checker and two reviewers cost four to five times what a plain assistant spent on the same task, and more than that when the reviewers ran on a stronger model. Too much for your project? One line in your house rules turns it down or off: `Challenge round: irreversible only` or `Challenge round: off`.
- **AI spend is a house rule.** The `/start` interview asks for your AI budget alongside hosting, it lands in `docs/house_rules.md`, and the advisor checks it like any other non-negotiable.

---

## The architecture — how the pieces fit together

Everything in this template is a standard agentic-AI building block — memory, orchestration, subagents, guardrails, verification — already wired together. The whole system is one chain, from where your information lives to the decision that stays with you:

```mermaid
flowchart LR
    A["Your real data<br/>mail · calendar · docs<br/>code · issues · the web"]
    B["MCP<br/>one open standard<br/>connects them all"]
    C["Project memory<br/>the seven docs:<br/>spec · architecture · rules<br/>decisions · status"]
    D["The AI team<br/>plans · builds<br/>verifies · researches"]
    E["You decide<br/>you approve the plan,<br/>the AI does the labour"]
    A --> B --> C --> D --> E
```

**Grounding, built in:** answers come from your sources, not from guesses. Your data reaches the assistant through [MCP](https://modelcontextprotocol.io) (the Model Context Protocol — no custom integration per source), lands in the seven-document project memory, the AI team works on top of that grounded memory, and judgment stays human at the end of the chain.

Each part of the template maps to one of those agentic concepts:

| Building block | Agentic concept | What it does here |
|---|---|---|
| Docs as memory | Memory · context window | Seven living documents are the project's long-term memory. Every session starts fully briefed instead of from zero. |
| An AI project lead | Orchestrator | The main assistant takes your goal, breaks it into tasks, hands each one to a specialist with a written brief, checks every report against what was asked, and coordinates everything to done. It substitutes your labour, never your judgment. |
| An AI team | Subagents · multi-agent | Seven specialists on call: senior advisor, spec reviewer, independent QA verifier, web researcher, the night-shift deputy, a builder for delegated stories, and a challenger who reviews risky changes. |
| Guided workflows | Agent loop | One command runs a whole loop: `build-next` picks the next story, builds it, has QA prove it works, and records progress. |
| House rules | Guardrails | Your non-negotiables, written once and re-read before every action. Breaking one blocks the launch. |
| You stay in charge | Human-in-the-loop | Decisions are made on paper before code is written, and the AI asks before crossing any line that matters. |
| Proof, not promises | Verification | Nothing is "done" because it was written. An independent verifier runs what was built and reports pass or fail with evidence. |
| Second opinions | Adversarial review | Risky changes are read by separate reviewers who cannot see each other. Objections need evidence; nobody votes; you settle what is left. |
| A team you can grow | Dynamic agents, governed | Hire a specialist by approving a one-paragraph card; five at most; the ones that stop earning their place are proposed for dismissal. |
| A record of the work | Observability | One line per delegated job: who, which model, how much usage, what proof. |
| Recipes it writes itself | Procedural memory, bounded | A job done and verified twice can become a learned skill — with your yes, never with permissions, never touching a check. |
| A template that learns | Feedback loop | Projects report what the template got wrong — with your yes, and never anything about your product. |
| Save points | Safety net | Progress saves like a video game: `save-point` keeps any moment, `go-back` rewinds safely when something goes wrong. |
| Works everywhere | Open standards | One template, every assistant: AGENTS.md and Agent Skills mean the same files work in Claude Code, Copilot, and Codex. |

---

## What's in the box

```
BuildWithAI/
├── AGENTS.md                    ← Canonical instructions (open standard — Codex, Copilot, Cursor, …)
├── CLAUDE.md                    ← Claude Code entry point; imports AGENTS.md
├── docs/                        ← Your project's long-term memory
│   ├── start_here_with_claude.md ← Gentle 15-minute guide for beginners
│   ├── project_spec.md          ← What you are building and why
│   ├── architecture.md          ← How it is structured
│   ├── house_rules.md           ← Your non-negotiables — every workflow re-checks them
│   ├── decisions.md             ← One-line decision log, maintained by the AI automatically
│   ├── ledger.md                ← Who is on the team beyond the standing agents, what delegated work cost and proved
│   ├── template_feedback.md     ← What your project learned about the template (appears on first use)
│   ├── brainstorm.md            ← Ideas before they are decisions
│   ├── project_status.md        ← Progress and milestones
│   └── changelog.md             ← History of changes
├── .claude/
│   ├── skills/                  ← Guided workflows (Agent Skills standard — read by all three tools)
│   ├── agents/                  ← Your AI team (native subagents in Claude Code)
│   ├── output-styles/           ← "Founder" style — plain-English, business-first communication
│   ├── rules/                   ← Modular conventions
│   ├── hooks/                   ← Welcome-on-open magic (Claude Code)
│   ├── statusline.sh            ← Statusline: current phase · last save · model
│   └── settings.json            ← Safe permission defaults + statusline + hook wiring
├── .claude-plugin/              ← Makes this repo installable as a Claude Code plugin
├── agents → .claude/agents      ← Symlink so the plugin finds the team in its standard location
└── .github/
    ├── copilot-instructions.md  ← Copilot-specific notes (points to AGENTS.md)
    └── workflows/               ← CI that validates every skill/agent on each push
```

### Two ways to use it

| You have | Do this |
|---|---|
| **A new project** | Use this repo as a template (button above) — you get the docs brain *and* the AI team |
| **An existing project** | Install the plugin (commands at the top) — you get the AI team and can run `start` to add the docs brain |

### Many projects, one repo

Repos grow. When yours starts hosting more than one project, **`/add-project`** converts it into a **portfolio**: every project self-contained in `projects/<name>/` with its own full brain (spec, status, decisions, scorecard), and one shared root layer — your `standards.md` (the taste that travels with you) and a `portfolio_status.md` index. Sessions load the root plus the *active* project only, so context cost never grows with project count. Night shifts stay project-scoped; multi-project nights are an earned rung, like everything else. The conversion is opt-in, owner-present, and honest about the one hard part: moving code can break builds, so the build is proven green before the conversion counts as done.

The plugin is versioned (currently `3.7.0`); when you update this repo and bump the version, everyone who installed it gets the update via `/plugin update`.

### Keeping projects up to date

The template keeps improving after your project is born — and your project can follow, whichever way it was created:

- **Installed as a plugin?** `/plugin update` — done.
- **Created from the template?** Run **`/template-update`** inside your project. It compares your toolkit against the exact version you started from (stamped in `.claude/template-version`), shows you what's new in plain English, updates only template-owned files, and asks before touching anything you customized. When a release changes the *structure* of the docs themselves, the update runs the template's versioned **migrations**: your project brain is restructured to the newest layout — every line accounted for as moved, merged, or kept, zero deleted, verified — and the before/after is shown for your yes first ("your 400-line spec becomes a 40-line index + 5 domain pages; every session loads less"). Your code and the files you created are never touched, and the whole update starts with a save point — one `/go-back` from undone.

---

## How it compares

Honest positioning — these are all good tools; they solve different problems:

| | BuildWithAI | BMAD-method | GitHub Spec Kit | Task Master | Lovable / Bolt |
|---|---|---|---|---|---|
| Built for | **Founders & business owners** | Dev teams | Dev teams | Devs with a PRD | Anyone (hosted) |
| Process weight | Light — 7 docs, no ceremony | Heavy (12+ personas) | Heavy (spec pipeline) | Medium | None |
| Project memory | **Docs + decision log + agent memory, maintained automatically** | Story files | Specs | tasks.json | Weak — the famous "wall" |
| Verification | Independent QA agent runs your feature; risky changes get separate reviewers | QA persona | — | — | You click around |
| Works in | Claude Code, Codex, Copilot, Cursor… | Multiple | 30+ agents | Multiple | Their platform only |
| Best at | **Week 2 and beyond** — still remembering your project | Big planned builds | Greenfield specs | Task plumbing | Minute 5 — instant demo |

The honest pitch: prototype in Lovable if you like — then `adopt-project` here when it stops remembering what you built. This is the tool for the long haul.

All files are pre-filled with a working example. The `start` workflow replaces the example with your actual project.

## What is proven, and what is not

We would rather tell you than have you find out.

- **Checked automatically on every change to this template:** that every skill, agent and rule file is present and well-formed, and that the template still validates after it becomes a real project.
- **Checked by trial runs** (an AI following the instructions on a practice project, one run per case): the hiring cards, the cap on hires, the ledger, the reports back to the template, the learned recipes, and the reviewers — including a planted security mistake that the tests missed and a reviewer caught.
- **Measured against a plain assistant — and it did not win.** We ran the template (v3.6.0) against a single plain assistant on four small tasks with hidden tests, 42 runs across three model tiers ([tasks, harness and every transcript](https://github.com/drbojlergyula/BuildWithAI/blob/bench/bench/RESULTS.md)).

  | | Plain assistant | With this template |
  |---|---|---|
  | Hidden tests passed (three usable tasks) | all, in every run | all, in every run |
  | Cost of an everyday change | 1× | **2.8×** — in v3.7.0: **1.5×** on Opus, **2.4×** on Fable |
  | Cost of a risky change or a bug fix | 1× | **2.4× to 9.4×** — lowest on the mid tier, where the team never started; highest with reviewers on a strong model |
  | Time | 1× | 1.8× to 10× |

  Read it plainly: on small, single-sitting tasks, a strong plain assistant already gets everything right, and the template adds cost without adding correctness. The everyday-change figure broke our own limit (1.5×), so v3.7.0 cut what the template loads into every session from about 6,900 words to about 1,150; re-measured, an everyday change now costs 1.48× a plain run on Opus — at the limit, not comfortably under it — and 2.35× on Fable, still over it (two runs each; the dearer Fable run sent a routine change to the independent checker). The cost of a risky change did not move: that cost is the checker and the reviewers. One of the four tasks had to be withdrawn — it contained a real security hole, and the tests punished the runs that closed it; that was our mistake, not theirs. Two runs per cell: this is a direction, not proof.
- **Not measured at all yet:** the thing this template is built for — a project that still makes sense in week two, across many sessions, when no single session can see everything. Every benchmark run was one sitting on a tiny codebase. Until that is measured, we do not claim the template produces a better product. What it does produce, visibly, is a record: what was decided, what was checked and by whom, and what is waiting for you.
- **Also not proven:** several builders working at the same time (an advanced option, never trialled). And outside Claude Code, the reviewers are the same assistant wearing different hats — still useful, but less independent, and the reports say so.

## How compatibility works now

Earlier versions of this template kept a hand-written workflow document plus per-tool adapter files. The industry has since standardized, so this template now has **one definition of everything**:

- `AGENTS.md` is the single source of project instructions — most assistants read it natively; Claude Code imports it via `CLAUDE.md`.
- Workflows are **skills** in `.claude/skills/` — Claude Code, Copilot, and Codex all discover that folder natively.
- The AI team lives in `.claude/agents/` — Claude Code runs them as true subagents (own context, scoped tools, persistent memory); other assistants adopt them as role instructions, as directed by `AGENTS.md`.

Same behavior, a fraction of the files, and nothing to keep in sync by hand.

---

## Questions or issues?

Describe what you expected and what happened instead — any supported assistant can diagnose and fix most problems directly. If the docs ever drift from reality, run `doc-sync-check`.

---
*Built to solve the bus-factor problem. One prompt: "put me in context."*
