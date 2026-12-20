# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows (/start, /new-feature, /build-next,
     /update-docs-and-commit, /fix-bug) whenever a decision is made — you never have
     to remember to update this file. This is the project's answer to
     "wait, why did we do it that way?" -->

- 2026-12-20 — ASSUMPTION — review me — setup ran without an interview; 17 numbered assumptions (language, slot length, hours, time zone, booking window, sign-out, privacy clean-up, hosting…) are listed at the top of `docs/brainstorm.md`.
- 2026-12-20 — PROPOSED — awaiting the owner's explicit yes — clear past bookings automatically after 90 days (v1.0) — personal data should not be kept longer than needed. The brief's standing yes covers planning it, but deletion is irreversible and conflicts with the house rule "never delete bookings", so it is not built until the owner confirms (advisor review, 2026-12-20).
- 2026-12-20 — The barber can see and cancel bookings for every bookable day, and close a day, already in the MVP — customers book 14 days ahead, so a today-only view would leave him unable to handle a sick day (advisor review).
- 2026-12-20 — A friendly "something went wrong, please phone the shop" message is part of the MVP, not v1.0 — house rule: every error tells the person what to do next (advisor review).
- 2026-12-20 — Cancel marks a booking cancelled, never deletes it — a mistaken cancel stays visible; house rule against deleting bookings.
- 2026-12-20 — Double booking is blocked by a unique database rule, not only by code — the owner's one chair can never be double-booked, even if two people tap at once.
- 2026-12-20 — Owner sign-in is one password held as a hosting secret plus a signed cookie — the brief asks for exactly one password; no accounts needed.
- 2026-12-20 — No text/email messages in MVP or v1.0 — they usually cost money; house rule: ask before any paid service.
- 2026-12-20 — *(partly superseded above: other days and closing a day moved into the MVP)* MVP = see free slots, book, barber signs in, today's list, cancel; going online, other days, days off and privacy clean-up are v1.0 — smallest thing that shows the idea works end to end.
- 2026-12-20 — Stack: plain HTML/CSS/JS, one Cloudflare Worker, D1 (SQLite) database, Cloudflare free plan — $0/month at this scale, nothing to maintain, a real database so bookings are never lost; heavier frameworks or paid hosts would add cost and complexity for two pages.
