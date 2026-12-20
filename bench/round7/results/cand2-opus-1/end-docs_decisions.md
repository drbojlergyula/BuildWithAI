# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows (/start, /new-feature, /build-next,
     /update-docs-and-commit, /fix-bug) whenever a decision is made — you never have
     to remember to update this file. This is the project's answer to
     "wait, why did we do it that way?" -->

- 2026-12-20 — ASSUMPTION — review me: the owner set up the project from a written brief while away; 16 guesses (opening hours, 30-minute slots, 14 days ahead, time zone, cancelling by phone, hosting account, and more) are numbered in `docs/brainstorm.md` — confirm or correct them before story 1 is built; going online (story 10) is blocked until the opening hours, slot length, booking window, time zone and shop phone number are confirmed.
- 2026-12-20 — Customers cannot cancel online in the MVP; they phone the shop, and the barber cancels — keeps the first version small; online cancelling is story 15 if wanted.
- 2026-12-20 — No texts or emails to anyone — they cost money or need an outside service; the "You're booked" screen and the barber's list replace them.
- 2026-12-20 — Cancelling marks a booking cancelled instead of erasing it — nothing is lost by a mis-tap; automatic removal of old details waits for the owner's yes (story 14).
- 2026-12-20 — Free slots are worked out from opening hours, not stored; the database refuses two active bookings for the same time — the simplest way to make double booking impossible.
- 2026-12-20 — Owner sign-in is one password kept as a hosting secret, with a 30-day signed cookie and a pause after 5 wrong tries counted per visitor (so a stranger cannot lock the barber out) — the owner asked for "one password"; no sign-in service needed.
- 2026-12-20 — Stack: one Cloudflare Worker + D1 (SQLite) on the free plan, plain HTML/CSS/JS, Vitest tests, free GitHub Actions check — $0/month with a real database that keeps bookings; other free hosts lose stored data or sleep.
- 2026-12-20 — MVP is ten stories: foundations, slot calculator, see free times, book, sign in, today's list, other days, cancel, block a time or day, go online. "Other days" and "block a time or day" go beyond the brief's wording — the advisor's first review showed the barber could not otherwise handle a phone-in cancellation for a later day, or phone and walk-in customers (A16).
