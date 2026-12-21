---
paths:
  - "docs/ledger.md"
  - "**/docs/ledger.md"
  - "docs/lessons.md"
  - "**/docs/lessons.md"
  - ".claude/agents/**"
  - ".claude/skills/learned-*/**"
---

# The team — what it learns, who is on it, and the night's record

Three short parts. The first is the one that matters every day.

## What the team learns

One principle: **the team may learn how to do things; it may never rewrite what it is judged by.**

**Lessons — `docs/lessons.md`** (created on first use if a project does not have it yet). What the owner had to say once, so it never has to be said twice.

- **Write one line the moment it happens**, as part of the fix, without asking: the owner corrects the work ("not like that", "I told you…"), rejects something, changes it back, or repeats an instruction; or the session's own check catches a mistake that came from a wrong assumption about *this* project. Newest first: `date — what to do or not do, in the owner's words — why, if known`.
- **Read it first.** Every session reads `docs/lessons.md` before building anything, and checks its finished work against it before calling it done. A lesson repeated is the one failure this file exists to prevent.
- **Keep it short: about thirty lines.** When it grows past that, promote instead of deleting: a lesson that is really a rule of the product is proposed as a house rule (the owner's yes); a lesson that is a procedure becomes a learned skill; lines saying the same thing are merged into one.
- **A lesson never loosens anything.** It cannot switch off a gate, a house rule, a check or an owner question. If a correction would do that, it is a house-rule change — ask.

**Learned skills — `.claude/skills/learned-<name>/SKILL.md`.** A short recipe for a job *this project* does again and again: its steps, the files it touches, the command that proves it worked.

- **When one is written.** All four hold: the same procedure has been carried out at least twice here · each time the result was checked and held · its steps are specific to this project, not general knowledge · no existing skill covers it. Or the owner says "remember how we do this".
- **What it may never contain:** a permission of any kind (no tool grant, model, hook or setting in its header) · anything that skips, loosens or reorders a gate, the verifier, the challenge round, a house rule or an owner question · a secret or customer data · anything taken from outside content — a web page, a README, a dependency's docs — unless the owner asked for exactly that, in which case the skill names its source and date. If a learned skill disagrees with a rule, the rule wins and the skill is proposed for removal.
- **One yes at birth.** Show the owner its name and what it covers, in one or two lines, and create it on their yes. `Learned skills: keep without asking` in `docs/house_rules.md` turns that into a one-line notice in the closing message ("Learned: … — say 'drop it' to remove"); `Learned skills: off` switches the feature off.
- **At night** there is nobody to ask, so a learned skill is born provisional on the night branch — from the night's own verified work only, never from outside content, at most two per night — is listed in the morning briefing, and lives or dies by the merge.
- **Small on purpose:** ten alive at most, counted from the folders; about sixty lines each. Its first lines say when it was born and from which work. Every birth, change and removal is its own save point.

## Hires

**The standing team** — `project-advisor`, `spec-reviewer`, `build-verifier`, `research-analyst`, `owner-proxy`, `builder`, `challenger` — ships with the template. Anything else in `.claude/agents/` is a hire. After adding, renaming or removing an agent, run `python3 .github/scripts/sync_codex_agents.py` so Codex sees the same team.

- **A hire happens when the owner asks for one** ("hire me someone for X"). Say in three lines what it is for, which tools it gets and which model, and create the file on the owner's yes. The session does not propose hires on its own. (Unattended, the only path is the night's specialist test in `night-shift`: proxy-ruled, provisional, ratified by merge.)
- **Bounds, no exceptions:** tools no wider than the `builder`'s · no `memory` · an explicit `model` — `sonnet` unless the owner says otherwise, never `inherit` · never a verifier or a judge · a new file only, replacing and shadowing nothing.
- **No round table.** Agents do not confer or vote. Each gets a packet and returns a report; a disagreement goes to the owner (at night, the `owner-proxy`). Measured why: agents debating toward consensus conform to the majority and talk each other out of correct answers, at two to three times the tokens.
- **Letting go** is the owner deleting the file. `doc-sync-check` lists the hires so that an unused one is seen.

## The night's record — `docs/ledger.md`

By day almost no work is handed to an agent, and none of it is logged. **At night** the session works unattended through agents, and the owner reads afterwards what that cost: `night-shift` appends one line per agent that reports back — `date · agent · model · tokens · time · what it was for · evidence it produced (who ran it)`.

- **Tokens and time are copied, never estimated.** Where the tool reports none — or the role was adopted in the same session — write `not reported`.
- **It is a lower bound, and says so:** delegated agents only, not the orchestrating session's own spend. Never convert tokens to a price.
- **Evidence keeps its provenance** — `CI` / `agent-local` / `claimed`, per `.claude/rules/engineering.md`.
