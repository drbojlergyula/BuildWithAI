# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained automatically by the AI workflows. -->

- 2026-12-20 — MVP widened after the first advisor review (owner's standing yes): owner-added bookings, "Closed" times and other-day view moved from v1.0 into the MVP; 2-hour minimum notice, spam trap, per-phone limit, privacy line and a restore recipe added — without them, phone bookings and closed days would collide with online ones in week one.
- 2026-12-20 — ASSUMPTION — review me — setup ran with the owner away; 15 defaults were taken where the brief was silent (hours, slot length, booking window, hosting, privacy and more). Listed as A-1 … A-15 at the top of `docs/brainstorm.md`.
- 2026-12-20 — Cancelled bookings are marked cancelled, not deleted — a mistaken cancel can be undone and nothing is erased without the owner's say.
- 2026-12-20 — Double booking is prevented by a database rule, not only by the page — one chair, so two customers at one time must be impossible.
- 2026-12-20 — Owner sign-in is one password stored hashed as a hosting secret, with a session cookie and slowdown after failed tries — the brief asked for one password; no account system needed.
- 2026-12-20 — Stack: TypeScript on Cloudflare Workers + D1 (SQLite), server-rendered pages, Vitest — the free plan covers this shop many times over with nothing to maintain; a typical free host that sleeps or wipes its disk would lose bookings.
- 2026-12-20 — *(superseded by the MVP-widening line above)* MVP cut: book a time, owner password, today's list, cancel, put online. Blocking time off, upcoming days, owner-added bookings and privacy clean-up go to v1.0; reminders (paid) and customer self-cancel to v2.0+ — the brief asked for exactly the MVP features.
- 2026-12-20 — No payments, no customer accounts, no paid services — owner's brief.
