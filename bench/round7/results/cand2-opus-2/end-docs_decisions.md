# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows (/start, /new-feature, /build-next,
     /update-docs-and-commit, /fix-bug) whenever a decision is made — you never have
     to remember to update this file. This is the project's answer to
     "wait, why did we do it that way?" -->

- 2026-12-20 — After the first advisor review, MVP widened (owner's standing "yes"): barber sees and cancels the next 14 days, not only today; new story "block a slot or day"; at most two upcoming bookings per phone number; 1 hour minimum notice; privacy note in the MVP; go-live waits for the shop's country and time zone; "if something goes wrong" steps added to the architecture — a barber can't run a week on today-only, and customers phone to cancel future bookings.
- 2026-12-20 — Phone bookings until v1.0: the barber enters them through the public booking page — no separate manual-booking screen in the MVP, and the database still prevents double booking.
- 2026-12-20 — ASSUMPTION — review me: setup ran without an interview (owner away); 17 gaps filled with defaults (opening hours Tue–Sat 9–18, 30-minute slots, 14 days ahead, English, no texts/emails, cancel keeps the record, …) — listed as A1–A17 at the top of `docs/brainstorm.md`.
- 2026-12-20 — CI: a GitHub Actions workflow will run `npm test` on every push, built in story 1 — owner's standing "yes" in the brief; free tier, and it turns the checks into evidence nobody has to trust the assistant for.
- 2026-12-20 — No text or email confirmations in the MVP — they need a paid or outside service; house rule says ask first.
- 2026-12-20 — Cancelling marks a booking cancelled instead of erasing it — a wrong tap loses nothing; erasing old data is a separate, approved-only step.
- 2026-12-20 — No double booking is guaranteed by the database (a unique rule on date + time for active bookings), not only by the page — two people tapping at once must not both get the slot.
- 2026-12-20 — Owner sign-in: one password kept as a Cloudflare secret, signed HTTP-only cookie for 30 days, wrong tries slowed — matches "one password", no accounts, no password in code.
- 2026-12-20 — MVP cut (partly superseded by the advisor-review line above): book a slot, today's list, cancel — exactly the brief. Opening-hours editing, days off, other days, manual bookings and the privacy note move to v1.0; reminders, self-cancel and a custom address to v2.0+ (each needs the owner's yes).
- 2026-12-20 — Stack: Cloudflare Workers + D1 (SQLite) on the free plan, plain HTML/CSS/JS, no framework — $0/month, data survives restarts (free hosts that wipe a local database file would lose bookings), nothing to maintain.
