# The governed team — who is hired, what it cost, what it proved

The owner runs the project like a company: a chief of staff proposes who to hire and who to let go, and the owner decides. This rule is the single normative statement; skills state only their own step. Two parts: a **ledger** (what delegated work cost and proved) and a **staffing plan** (who is on the team, and why). Both live in `docs/ledger.md` — never loaded by default; opened by briefings, the staffing pass, and `doc-sync-check`.

## The ledger

Every time a workflow hands work to an agent, it appends **one line** to the table in `docs/ledger.md` when that agent reports back:

`date · agent · model · tokens · time · what it was for · evidence it produced (who ran it)`

- **Tokens and time are copied, never estimated.** Use the usage figure the tool reports for that agent. Where the tool reports none — or the role was adopted in the same session (Codex, Copilot) — write `not reported`. An invented number is worse than a blank.
- **It is a lower bound, and says so.** The ledger sees delegated agents only: not money, not the orchestrating session's own spend — usually the larger share. Totals are always labelled *delegated work only*. Never convert tokens to a price.
- **Evidence keeps its provenance** — `CI` / `agent-local` / `claimed`, per `.claude/rules/engineering.md`. A line with no evidence says `none`.
- **Work done in place writes no line.** A ROUTINE change the session makes itself adds nothing here. Ever.
- **Briefings lead with the totals**: agents used, tokens (delegated work only), and how many lines carried evidence. Completed phases fold into one summary line each; the file is created on first use if it does not exist.

## The staffing plan

**The standing team** — `project-advisor`, `spec-reviewer`, `build-verifier`, `research-analyst`, `owner-proxy`, `builder`, `challenger` — ships with the template. Everything else in `.claude/agents/` is a **hire**, and every hire has a card in the roster at the top of `docs/ledger.md`:

> **Role:** the gap it fills, one line · **Why not an existing agent:** … · **Tools:** … · **Model:** … and why · **Expected use:** which stories · **Must produce:** the evidence that shows it earned its place · **Let go when:** the condition

**The staffing pass** is a step, not an agent — the session plays chief of staff. It runs in `/start` (after the team reveal) and `/new-feature` (when the stories need a role nobody covers). It reads the plan and proposes hires and dismissals as cards. Then:

- **The owner may ask for a hire at any time** ("hire me someone for X"). It is handled the same way: write the card first and show it — including an honest *Why not an existing agent* line, even when the answer is "the builder could do this" — check the cap, and create the file only after the owner's yes to the card. Asking is not approving: the card is how the owner sees what the hire is for and when it goes.
- **The owner approves each card, awake.** The chief of staff proposes; it never appoints. A hire adds a file the session runs under — that is the owner's act. (Unattended, the only path is the night's specialist test in `night-shift`: proxy-ruled, provisional, ratified by merge — with a card like any other hire.)
- **Bounds, no exceptions:** tools no wider than the `builder`'s · no `memory` · an explicit `model` — `sonnet` unless the card says why it needs more, never `inherit` · never a verifier or a judge · a new file only, replacing and shadowing nothing.
- **Cap: five hires alive at once**, counted from the files in `.claude/agents/`, not from memory. A sixth needs a dismissal first. (Portfolio repos: the team is shared, so the cap is per repository; each card names its project.)
- **Dismissal is half the job.** A hire with no ledger line in the phase just completed, or whose *Let go when* condition is met, is proposed for dismissal — in `/new-feature` and `doc-sync-check`. The owner's yes deletes the file and folds the card into one *Former team* line.
- **Skills a hire needs** come from `.claude/rules/trusted-sources.md`, exactly as for anyone else.
- **No round table.** Hires do not confer or vote. Each gets a packet and returns a report; work is verified by the `build-verifier`; a disagreement goes to the owner (at night, the `owner-proxy`). Measured why: agents debating toward consensus conform to the majority and talk each other out of correct answers, at two to three times the tokens.
- **A role is a job, not a character.** The file states the work, the tools, and the evidence owed — a title is for the owner's eyes and buys no accuracy.
- **The routine path stays free.** A feature that needs no new role gets no staffing question and no card. A card is an approval, not a business question, and each feature gets at most one staffing round.

**Kill criteria, the owner's own:** drop the ledger if ten real runs pass without it changing a decision; drop the staffing plan if hires show no ledger lines, or cards are approved without being read.
