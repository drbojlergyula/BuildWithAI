# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows (/start, /new-feature, /build-next,
     /update-docs-and-commit, /fix-bug) whenever a decision is made — you never have
     to remember to update this file. This is the project's answer to
     "wait, why did we do it that way?" -->

- 2026-12-20 — Plan tightened after the advisor's first review: the owner's page reaches the days ahead, the owner can close a time, the privacy line and a per-visitor speed limit ship with booking, password tries are counted per visitor, and the owner tries it before launch — a diary that takes bookings two weeks out is not usable by its owner with less. Supersedes the MVP cut line below where they differ.
- 2026-12-20 — "Cancel a slot" is built as both meanings — cancel a customer's booking, and close a free time — the brief's words fit either, and the owner was away; building both is cheaper than guessing wrong.
- 2026-12-20 — ASSUMPTION — review me — setup ran without an interview, so 24 gaps in the brief were filled with defaults (opening hours, 30-minute slots, 14 days ahead, hosting, what "cancel" means, how long details are kept…). All are numbered at the top of `docs/brainstorm.md`; any the owner corrects get fixed in the spec and logged here.
- 2026-12-20 — Automatic test runs on every saved change (CI) are part of story 1, if the folder is kept on GitHub — the setup would have asked; the owner's brief said "wherever you would ask me for a yes, the answer is yes". Free.
- 2026-12-20 — Putting the site online waits for the owner — it needs a hosting account in their name, their real hours and a password only they should choose.
- 2026-12-20 — Removing old bookings after 90 days is planned (1.0) but will not be switched on without the owner's go-ahead — it deletes data, and that cannot be undone.
- 2026-12-20 — A cancelled booking is marked cancelled, not erased — a mis-tap destroys nothing, and the time is still freed.
- 2026-12-20 — The database itself refuses a second booking for the same time — the only way to be sure two people never get one slot.
- 2026-12-20 — Owner access is one password kept as a host secret, with a signed 30-day sign-in cookie and a wait after 5 wrong tries (per visitor) — the brief asked for "one password"; no accounts system is needed for one person.
- 2026-12-20 — *(partly superseded by the advisor-review line above)* MVP cut: book a time, see today, cancel. Left for 1.0: other days, blocking time off, customer self-cancel, booking limits, privacy note, clean-up, safety copy — the smallest thing the regulars can actually use comes first.
- 2026-12-20 — No text messages or emails — they cost money per message or need an outside service; the owner said no paid services without asking. The owner phones a customer when cancelling.
- 2026-12-20 — Plain HTML, CSS and JavaScript; no framework; one development tool (`wrangler`) and no run-time packages — two small pages do not need more, and less to install is less to break or pay for.
- 2026-12-20 — Hosting: Cloudflare Workers + D1 database on the free plan, free `workers.dev` address — the brief's first constraint is cost; this keeps data without a paid disk. **Not yet verified as free today** — story 1 checks the pricing page before anything is built on it.
