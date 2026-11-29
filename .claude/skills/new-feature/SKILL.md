---
name: new-feature
description: Add a new feature to the project spec before building it. Guides the user through what it does, who it is for, user stories, and which version it belongs in, then updates the docs.
argument-hint: [short description of the feature]
---

# /new-feature — Add a Feature to the Spec

Adds a new feature to `docs/project_spec.md` the right way: understood first, written as user stories, placed in the correct version — before any code is written.

If the user provided a description as an argument, treat it as the answer to "what does the feature do?" and skip straight to the follow-up questions.

## Steps

1. **Understand the feature.** Ask (one or two questions at a time):
   - What does the feature do, from the user's point of view?
   - Who is it for, and what problem does it solve?
   - How will you know it is working — what does success look like?

2. **Clarify before writing.** List any ambiguities that would change how the feature gets built (who can do it, what happens on failure, limits, edge cases) and resolve them with the user now — each is one cheap question today or one expensive rebuild later. Also check `docs/house_rules.md`: if the feature conflicts with a house rule (budget, never-do list), raise it before going further.
   **Engineering implications, silently:** check whether the feature changes the Engineering Profile in `docs/project_spec.md` (first sign-in, first upload, first money movement, other people's data) and update it. Business questions this raises are asked here, at feature entry, **only** under the three-condition rule in `.claude/rules/engineering.md` — risky *and* not inferable *and* changes what gets built — in plain words, once, and recorded in `docs/decisions.md` tagged `business decision`. Everything else is inferred or assumed-and-recorded.

   **Staffing check, silently** (`.claude/rules/team.md`): do these stories need a role no agent on the team covers — one where doing the work in place would be poor work? If not, say nothing and move on; that is the normal case. If so, propose the hire as a card — role, why no existing agent fits, tools, model, expected use, the evidence it must produce, and when it is let go — and wait for the owner's yes before creating anything. Check the cap first (five hires alive, counted from `.claude/agents/`). In the same breath, propose dismissing any hire whose *Let go when* condition is met or who has no ledger line in the phase just completed. One staffing round per feature, at most.

3. **Write the user stories — build-sized.** Draft one to three user stories in the format
   *"A [user] can [do X] so that [goal]."*
   **Sizing rule:** a story is one independently verifiable outcome that an agent can build *and* prove in a single sitting (or one night-cycle). If a story is bigger than that, split it here, during spec-writing — a story enters the plan already build-sized, never as homework for later. Show the stories to the user and confirm the wording before writing anything into the spec.

4. **Place it in a version.** Recommend whether this belongs in the MVP, v1.0, or a later version — and say why. If it displaces something else, say that too. Confirm with the user.

5. **Update the docs.**
   - Add the feature and its user stories to the right section of `docs/project_spec.md`.
   - Update `docs/architecture.md` if the feature changes the system design (new components, routes, data).
   - Add the feature to the right milestone in `docs/project_status.md`, marked Not Started.
   - Add one line at the top of `docs/decisions.md` (`date — added [feature] to [version] — why`).
   - If related undecided ideas exist in `docs/brainstorm.md`, resolve or link them.
   - If the owner approved a hire or a dismissal: create or delete the agent file, update the roster in `docs/ledger.md` (the card, or one *Former team* line), and add a decision line.

6. **Confirm and offer next steps.** Tell the user what changed, then offer:
   - `/build-next` — build it now, verified by QA
   - "Review first" — run the spec-reviewer agent to sanity-check the addition

## Rules

- Never add a feature to the spec that you could not build from as written. Vague stories get clarified first.
- Keep the MVP honest — if the user wants everything in MVP, push back gently with the cost.
- Plain English, no jargon.
