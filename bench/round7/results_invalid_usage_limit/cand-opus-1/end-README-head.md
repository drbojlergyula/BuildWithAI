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

And because your team may not all use the same AI tool, everything here is built on the open standards all major assistants now share:

| Standard | What it does here | Who reads it |
|---|---|---|
| **AGENTS.md** | The project's canonical instructions | Codex, Copilot, Cursor, Zed, Jules, … (Claude Code via `CLAUDE.md` import) |
| **Agent Skills** (`.claude/skills/`) | The guided workflows — one definition, every tool | Claude Code and Copilot find the folder themselves; Codex and others are led to each workflow file by `AGENTS.md` |
| **Subagents** (`.claude/agents/`) | The AI team — native in Claude Code, role instructions everywhere else | All, per AGENTS.md |

Clone it. Say hello. See what happens.

---

## What makes it different