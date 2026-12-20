# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows (/start, /new-feature, /build-next,
     /update-docs-and-commit, /fix-bug) whenever a decision is made — you never have
     to remember to update this file. This is the project's answer to
     "wait, why did we do it that way?" -->

- 2026-12-20 — MVP widened after the first advisor review (owner's standing yes): the barber's list shows the next 14 days, not only today; any upcoming booking can be cancelled, followed by Text/Call buttons to tell the customer; closing a day or blocking hours, slowing wrong passwords, the 2-bookings-per-phone limit, the shop's phone on the confirmation and an "Add to my calendar" file all moved into the MVP; go-live gets an "After launch: who does what" note — without them the barber's first week goes wrong (bookings on a day off, a regular at a closed door, a fortnight filled by one person).
- 2026-12-20 — House rule worded so the hosting platform (Cloudflare) may store names and phones, nothing else may — the rule as first written forbade the chosen design. Assumed (A17); owner to confirm.
- 2026-12-20 — ASSUMPTION — review me — setup ran without the owner; 17 gaps in the brief were filled with sensible defaults (opening hours, 30-minute slots, 14 days ahead, cancel by phone, today-only list, records kept when cancelled, English, free web address, …). All listed as A1–A17 at the top of `docs/brainstorm.md`.
- 2026-12-20 — business decision — CI (free GitHub Actions) runs the tests on every push, built in story M1 — the brief's standing "the answer is yes" was taken as the owner's yes to the offer.
- 2026-12-20 — Cancelling marks a booking cancelled; nothing is erased by hand — a mis-tap stays traceable; any automatic clean-up of old bookings waits for the owner's yes (house rule).
- 2026-12-20 — Double-booking is prevented by the database (unique index on active slots), not only in code — two customers tapping the same time at once is the one failure the regulars would notice.
- 2026-12-20 — Barber's page: one password stored hashed as a host secret + signed 30-day session cookie; no user accounts — the brief asked for one password and nothing more.
- 2026-12-20 — Stack: Cloudflare Workers + D1 (SQLite) on the free plan, plain HTML/CSS/JS, `hono`, `vitest` — "as cheap as possible": $0, no sleeping server, bookings survive redeploys. Rejected: free Node hosts (sleep, some lose the database), Google Sheets (weak password protection). Free-plan limits re-checked at go-live.
- 2026-12-20 — MVP cut: book a slot, the barber's today list, cancel, put online. Other days, blocking time, booking limits, privacy clean-up and backup → v1.0; reminders, self-cancel → v2.0+ — the brief asked for exactly the MVP; the rest is what a one-chair shop needs next. *(Partly superseded the same day — see the MVP widening above.)*
- 2026-12-20 — Out of scope: payments, customer accounts, SMS/email — the owner's brief said no payments and no customer sign-in; messages cost money or collect more data.
