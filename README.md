<!-- repo-description: A starter template that gives your project an AI team that builds, checks and challenges its own work, and keeps every decision in plain documents — works with Claude Code, Codex, and GitHub Copilot from one set of files. -->

# BuildWithAI

**One project brain. One AI team. Every assistant.**

A starter template for building software with AI coding assistants. It gives your project a documentation "brain" that any assistant can read, plus a pre-built team of AI specialists — and thanks to the open standards the industry converged on ([AGENTS.md](https://agents.md), [Agent Skills](https://agentskills.io), both under the Linux Foundation), the *same files* work in **Claude Code, OpenAI Codex, and GitHub Copilot**. No adapters, no duplication, no drift.

> **Who this is for:** people who already build with an AI assistant and want it to keep its footing across weeks and many projects. It assumes you can read a diff and say no.
>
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

It is built on Claude Code first, and measured on Claude Code and Codex. On the same nine sessions — setting a project up from a brief, building, fixing bugs, a launch check, saving and going back — the two scored the same on 29 of 30 checks in December 2026: 27 passed by both every time, 2 missed by both (a correction given about one screen was not carried to another). Not measured on Codex: the night shift, and whether the reviewer at the launch check starts from a fresh context. Copilot is not measured at all. Codex and Copilot run no automatic welcome. Because your team may not all use the same AI tool, the template rests on the open standards the major assistants share:

| Standard | What it does here | Who reads it |
|---|---|---|
| **AGENTS.md** | The project's canonical instructions | Codex, Copilot, Cursor, Zed, Jules, … (Claude Code via `CLAUDE.md` import) |
| **Agent Skills** (`.claude/skills/`) | The guided workflows — one definition, every tool | Claude Code and Copilot find the folder themselves; Codex through the `.agents/skills` link; others are led to each file by `AGENTS.md` |
| **Subagents** (`.claude/agents/`) | The AI team — native in Claude Code, role instructions everywhere else | All, per AGENTS.md |

Clone it. Say hello. See what happens.

---

## What makes it different

Most templates give you empty folders. This one gives you **staff**:

| Your team member | What they do |
|---|---|
| 🧭 **project-advisor** | Senior advisor. Reviews everything, surfaces blind spots, tells you what to focus on next — and remembers its advice between sessions. |
| 🔍 **spec-reviewer** | Requirements analyst. Catches gaps in your plan on paper, where they are cheap to fix. |
| ✅ **build-verifier** | QA engineer. Starts with a clean head, runs what was built and proves it works — before launch, when you ask, and at once for anything that cannot be undone. |
| 🌐 **research-analyst** | Market researcher. Investigates competitors, pricing, and technology choices on the live web and files a cited brief. |
| 🌙 **owner-proxy** | Your deputy. During a `night-shift` it decides what your docs prove, settles cheap questions with research or a flagged assumption, implements the expensive-but-containable calls on their own branches for your morning merge — and parks only what truly needs you. |
| 🥊 **challenger** | Devil's advocate. When a change touches sign-in, people's data, or money, two or three of these review it from different angles without seeing each other's notes — objections need evidence, and you decide what is left disputed. |
| 🔨 **builder** | Implementation specialist. Takes a packaged story and builds it in a fresh context with evidence to show — the workhorse the night-shift orchestrator delegates to. |

And underneath, invisibly: **it proves, not promises.** Every change is weighed by risk — a pink button stays a two-second change forever, while a login, an upload, or a payment triggers real checks (tests, secret scan, dependency audit, migration rehearsal) before "done" is allowed — and the launch report tells you honestly what the product is fit for, and when it's time to bring a professional.

Plus guided workflows for the whole life of the project — including `build-next`, the daily rhythm that builds the next planned feature and proves it by running it, and `save-point`/`go-back`, git wrapped in video-game language:

`start` (or `adopt-project`) → `build-next` → `save-point` → `new-feature` → `fix-bug` → `put-me-in-context` → `doc-sync-check` → `go-live`

And when the day runs out: **`night-shift`** *(experimental — share your first morning briefing!)* keeps the project moving while you're off. It runs as an **orchestrator on its own night branch**: stories are packaged and delegated to tiered builders (your strongest model only where judgment lives — the matrix in `AGENTS.md` keeps the rest cheap), an independent verifier proves each one, and the owner-proxy rules on every question so nothing waits for you: what your docs prove gets decided, what's cheap gets assumed with a flag, and the expensive-but-containable calls get **implemented on their own feature branches** — merging is your morning ratification, deleting is your veto. Your main branch is untouched until you merge. Autonomy is earned, not switched on: the first night is supervised, every night is scored on how much you actually keep, healthy scorecards unlock multi-day **absence windows** ("off until Monday"), and falling scores shrink the mandate automatically — the honest fix is always your spec, not a longer night. When the plan runs out, the night preps your next decisions and stops: it executes your documented intent, never invents scope. Every night starts with a save point and ends one `go-back` from undone.

---

## How the team works together

You are the boss. The assistant you talk to does the work, checks it, and brings you the decisions that are yours. The rest of the team is there for the moments that need a second pair of eyes — not for every step.

**Say what you want.** It gets built, run and checked by the assistant itself — tests, a scan for leaked secrets, the checks your project already has. No agent is started, no meeting, no paperwork. This is how nearly all work goes, including work on sign-in, data and money.

**It learns from being corrected.** Tell it "not like that" once. It writes one line — in your words — into a short lessons file that every session reads first. The aim: nobody tells this project the same thing twice. Past about thirty lines, lessons are promoted to house rules or recipes, never dropped.

**It remembers how you do things.** The second time your project does the same kind of job, the assistant offers to write the steps down as a short recipe. You say yes once. A recipe describes *how to do* a job and nothing more: it can never give the assistant new permissions or tell it to skip a check. Ten at most.

**A second pair of eyes — when it counts.** An independent checker, starting with a clean head, runs the product before launch, and at once for anything that cannot be undone. For the irreversible, two or three reviewers also read the change, each alone, each looking for a different kind of trouble; you settle what they and the builder disagree on. Ask for either at any moment: "verify it", "get a second opinion". Want it after every risky change? One line in your house rules: `Rigor: strict`.

**A whole feature?** Say "build the checkout feature". You get a short plan and say yes once. Then one builder at a time does the work from a written brief, and the checker looks at the whole thing when it is in.

**Need a specialist?** Say "hire me someone for the Hungarian help texts". You hear in three lines what it is for and what it may touch, and it is created on your yes. It can never have more access than the builder, and it can never be a judge of its own work.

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
| Codex | Open the repository folder itself, not the folder above it, and say: "Read AGENTS.md and start project setup". No welcome runs on its own. The workflows are listed through the `.agents/skills` link; on Windows that link needs symlinks enabled in git (`git config core.symlinks true` before cloning) |
| GitHub Copilot | Run the `start` skill, or say "start project setup" |

Your assistant interviews you about your idea (5–10 minutes), fills in every project document, proposes a stack and an MVP plan, then introduces your AI team.

**5. Build — one verified feature at a time**

> `/build-next`

Your assistant picks the next story from the plan, builds it, runs it to prove it works, records the progress, and tells you what's next. That's the daily rhythm. The independent QA check comes before launch, when you ask for it, and at once for anything that cannot be undone.

**Already have code?** (Including a Lovable / Bolt / v0 export that hit the wall.) Run `adopt-project` instead of `start` — it reverse-engineers the docs from your codebase and sets up the memory system around what exists.

---

## Day to day

Skills answer to slash commands, their names, or plain English — whichever your tool supports:

| When | Workflow | Plain English |
|---|---|---|
| Build the next thing in the plan | `build-next` | "build the next feature" |
| Build a whole feature in one go | `build-next` | "build the whole checkout feature" |
| A second pair of eyes | on request · before launch · at once for the irreversible | "verify it" · "get a second opinion" |
| You need a specialist on the team | — | "hire me someone for X" |
| Teach the team a job it keeps repeating | — | "remember how we do this" |
| Correct it once, for good | automatic · `docs/lessons.md` | "not like that — always do X" |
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
- **Match the model to the moment.** The template is measured on strong models (Opus and Fable). Every tool has a switch for the model; the team's own agents default to a mid-tier model, and one line per agent file changes that.
- **Agents are the exception, not the rhythm.** By day almost nothing is handed to an agent. The night shift, which works through agents, records what each one used in `docs/ledger.md` — copied from the tool, never estimated.
- **A second pair of eyes comes at the gate, not at every step.** The assistant runs the tests and safety checks itself on every risky change. The independent checker and the reviewers come when you ask, before launch, and at once for anything that cannot be undone. Measured why: checking after every single change cost 6.5 to 9.8 times a plain assistant keeping notes, for the same score. `Rigor: strict` in your house rules brings the per-change checks back.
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
| Guided workflows | Agent loop | One command runs a whole loop: `build-next` picks the next story, builds it, proves it by running it, and records progress. |
| House rules | Guardrails | Your non-negotiables, written once and re-read before every action. Breaking one blocks the launch. |
| You stay in charge | Human-in-the-loop | Decisions are made on paper before code is written, and the AI asks before crossing any line that matters. |
| Proof, not promises | Verification | Nothing is "done" because it was written: the assistant runs what it built. An independent verifier runs it again before launch and for anything irreversible. |
| Second opinions | Adversarial review | For changes that cannot be undone, and whenever you ask: separate reviewers who cannot see each other. Objections need evidence; nobody votes; you settle what is left. |
| It learns from you | Lessons | Every correction becomes one line that every later session reads first. |
| A team you can grow | Agents on request | Ask for a specialist and get one, within fixed limits on what it may touch. |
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
│   ├── lessons.md               ← What you corrected — read first by every session
│   ├── ledger.md                ← What the night shift's agents cost and proved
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

The plugin is versioned (currently `3.7.1`); when you update this repo and bump the version, everyone who installed it gets the update via `/plugin update`.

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
| Verification | Every feature is run, not just written; an independent QA agent checks before launch and on request; irreversible changes get separate reviewers | QA persona | — | — | You click around |
| Works in | Claude Code, Codex, Copilot, Cursor… | Multiple | 30+ agents | Multiple | Their platform only |
| Best at | **Week 2 and beyond** — still remembering your project | Big planned builds | Greenfield specs | Task plumbing | Minute 5 — instant demo |

The honest pitch: prototype in Lovable if you like — then `adopt-project` here when it stops remembering what you built. This is the tool for the long haul.

All files are pre-filled with a working example. The `start` workflow replaces the example with your actual project.

## What is proven, and what is not

We would rather tell you than have you find out.

- **Checked automatically on every change to this template:** that every skill, agent and rule file is present and well-formed, and that the template still validates after it becomes a real project.
- **Measured against a plain assistant, five rounds, about 500 runs, nearly all on Opus and Fable** ([tasks, harness, every transcript and every result](https://github.com/drbojlergyula/BuildWithAI/blob/bench/bench/RESULTS.md)). We wrote down what would count before each round.

  | What we asked | What came out |
  |---|---|
  | Does it get small tasks more right than a plain assistant? | No. Both get them right. |
  | Does it remember across sessions? | Yes — a plain assistant lost the plan in half its six-session runs. But a plain assistant with **one paragraph** ("keep notes, read them first") remembered just as well. |
  | Does checking every risky change with extra agents pay? | Not on these tasks: 6.5 to 9.8 times the cost, same result. The defects sitting in old code were reported early — by the older versions' checkers, and just as much by assistants with no checker at all — and in every version they stayed in the code until the launch pass. The checker added cost, not knowledge. So since v3.7.0 it is off by default. (An earlier wording here said the checker "never found" them. That was wrong: we had scored "still in the code", not "reported".) |
  | Does it ship fewer defects? | On a small project a plain assistant found every planted defect in its own launch pass. One plain run in four broke a written rule at launch; no template run did. A deeper audit of 52 end states found nothing else, in any arm. Too few runs to call the one case an effect. |
  | Does a correction stick? | Said outright ("never again"): 11 of 11 everywhere, a plain assistant included. **Not said outright** — the owner only fixes yesterday's work: v3.7.0 kept 40 of 44, a plain assistant with a notes paragraph 30, v3.2.2 21, a plain assistant 15. This is the one place the template measurably beats both its older versions and a plain assistant. |
  | What does it cost now? | About **twice** a plain assistant with a notes paragraph (was 3.3 to 4.2 times in v3.2.2), about 7.5 minutes against 4.5 for six sessions. |

  Read it plainly: on small projects and strong models the template does not produce a better result than a careful plain assistant; it produces the same code with the memory, the rules and the record set up for you, at about twice the usage — and it keeps what you corrected, where a plain assistant mostly does not. Two sequences per cell — a direction, not proof.
- **Not measured at all yet:** large projects, where no single session can see everything; the night shift. The claim that this pays off in month three rests on use, not on a benchmark — which is why the template asks your projects to report back.
- **Also not proven:** several builders working at the same time (an advanced option, never trialled). And outside Claude Code, the reviewers are the same assistant wearing different hats — still useful, but less independent, and the reports say so.

## How compatibility works now

Earlier versions of this template kept a hand-written workflow document plus per-tool adapter files. The industry has since standardized, so this template now has **one definition of everything**:

- `AGENTS.md` is the single source of project instructions — most assistants read it natively; Claude Code imports it via `CLAUDE.md`.
- Workflows are **skills** in `.claude/skills/` — Claude Code and Copilot discover that folder natively. Codex looks for skills in `.agents/skills/`, so the template ships that folder as a link to the same files; where the link is not followed, the table in `AGENTS.md` names each workflow and where its file is.
- The AI team lives in `.claude/agents/` — Claude Code runs them as true subagents (own context, scoped tools, persistent memory); other assistants adopt them as role instructions, as directed by `AGENTS.md`.

Same behavior, a fraction of the files, and nothing to keep in sync by hand.

---

## Questions or issues?

Describe what you expected and what happened instead — any supported assistant can diagnose and fix most problems directly. If the docs ever drift from reality, run `doc-sync-check`.

---
*Built to solve the bus-factor problem. One prompt: "put me in context."*
