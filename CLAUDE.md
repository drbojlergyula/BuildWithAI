# CLAUDE.md

@AGENTS.md

@docs/lessons.md

## Claude Code specifics

`AGENTS.md` above is the canonical core, shared by every assistant. These notes apply to Claude Code only.

- **Skills are slash commands here:** `/start`, `/adopt-project`, `/build-next`, `/new-feature`, `/save-point`, `/go-back`, `/update-docs-and-commit`, `/put-me-in-context`, `/doc-sync-check`, `/fix-bug`, `/go-live`, `/night-shift`, `/template-update`, `/add-project`. Only the user may invoke `/go-back`, `/night-shift` and `/add-project`.
- **The team runs as real subagents:** `project-advisor`, `spec-reviewer`, `build-verifier`, `research-analyst`, `owner-proxy`, `builder` and `challenger`, each in its own context, on the model its file names. The advisor keeps memory in `.claude/agent-memory/`.
- **Rule files load on their own** when you touch the files they are about (their `paths:` header) — and whenever `AGENTS.md` points you to one, read it.
- **Welcome hook:** `.claude/hooks/session-start.sh` greets by template state. A statusline and a Founder output style ship in `.claude/`.
- **Editing shared behaviour:** change `AGENTS.md`, a rule, a skill or an agent — never copy instructions into this file.
