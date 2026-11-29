---
paths:
  - "portfolio_status.md"
  - "standards.md"
  - "projects/**"
---

# Portfolio mode — many projects in one repository

Opened when the repository is a portfolio (a root `portfolio_status.md` exists). `AGENTS.md` carries the two lines every session needs; this is the whole statement.

**Portfolio mode** (repos hosting many projects — marker: a root `portfolio_status.md`): every project is self-contained in `projects/<name>/` with its own full docs brain; the root holds only the shared layer — `standards.md` (the owner's universal taste, traveling between projects) and `portfolio_status.md` (the index). **Loading rule:** sessions always load the root layer plus the *active* project's brain, never the other projects — context cost does not grow with project count. **Active-project protocol:** infer from the task and working directory, confirm once in the first reply; switching is just saying so. Without the root marker, everything behaves as the classic single-project template. **Path resolution:** in portfolio mode, every `docs/...` path in skills and agents means the *active project's* docs (`projects/<name>/docs/...`); the only root-level docs are `standards.md` and `portfolio_status.md`. The `.claude/` toolkit is shared by all projects — one team, many brains.
