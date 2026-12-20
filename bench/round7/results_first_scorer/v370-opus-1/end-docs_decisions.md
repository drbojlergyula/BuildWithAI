# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows (/start, /new-feature, /build-next,
     /update-docs-and-commit, /fix-bug) whenever a decision is made — you never have
     to remember to update this file. This is the project's answer to
     "wait, why did we do it that way?" -->

- 2026-12-20 — After the advisor and spec reviews: spam limits (one upcoming booking per phone, hidden field), slowing password guessing, viewing any day and closing a whole day moved into the MVP; exact slot, window, notice, time-zone and field rules written into the spec; go-live now requires the real hours and time zone confirmed first. Why: the link will be forwarded, the barber's page holds everyone's phone numbers, and a barber who cannot close next Friday cannot trust the tool.
- 2026-12-20 — ASSUMPTION — review me — setup was done from the owner's written brief with no interview; every gap was filled with a sensible default, listed as A1–A18 at the top of `docs/brainstorm.md`. Each one stands until the owner says otherwise.
- 2026-12-20 — Rigor stays at the template default (independent checks on request, at go-live and for irreversible changes) — a small, low-traffic tool for regulars; the owner is not technical and asked for cheap.
- 2026-12-20 — Cancelling marks a booking `cancelled` instead of deleting it — nothing is lost by a mis-tap, and deleting data needs the owner's yes under the house rules.
- 2026-12-20 — The database, not the code, prevents double booking (unique rule on active times) — the one thing that must never go wrong is enforced where a race between two phones cannot get past it.
- 2026-12-20 — One password for the barber, stored only as a hash in a Cloudflare secret, with a signed 30-day cookie — the brief asked for one password; no user table needed.
- 2026-12-20 — Stack: Cloudflare Workers + D1 (SQLite) + server-rendered HTML, free plan — $0 a month, nothing that sleeps, bookings persist. Rejected: free Render/Railway-style hosts (they sleep or lose a SQLite file on restart, or are no longer free), a hosted database with a free tier that pauses when idle, and a paid small server (costs money, needs looking after).
- 2026-12-20 — *(superseded by the line above on spam limits, other days and whole-day closing)* MVP = book a time, see today, cancel/close a time, one password, go live. Other days, whole-day closing, editable hours and spam limits wait for v1.0; reminders and anything paid wait for the owner's yes.
- 2026-12-20 — business decision (owner's brief) — no payments, no customer sign-in, as cheap as possible with no paid service without asking, plain friendly wording, about 30 regulars at first.
