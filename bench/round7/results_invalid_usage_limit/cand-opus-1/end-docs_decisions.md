# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows (/start, /new-feature, /build-next,
     /update-docs-and-commit, /fix-bug) whenever a decision is made — you never have
     to remember to update this file. This is the project's answer to
     "wait, why did we do it that way?" -->

- 2026-12-13 — ASSUMPTION — review me — setup ran without an interview; sixteen defaults (opening hours, slot length, time zone, language, hosting and more) are listed as A1–A16 at the top of `docs/brainstorm.md`. Why: the owner was away and asked for sensible defaults, written down.
- 2026-12-13 — Cancelling marks a booking cancelled instead of deleting it; automatic clean-up of old bookings is a separate v1.0 story. Why: nothing is lost by mistake, and removal gets its own approval.
- 2026-12-13 — The barber is not notified-for and customers are not messaged automatically in MVP; the barber phones people himself. Why: text and email sending costs money, and the brief says no paid services without asking.
- 2026-12-13 — One 30-minute slot per haircut, one chair, no service types. Why: matches "a free slot for a haircut" in the brief; simplest thing that works.
- 2026-12-13 — Barber's page protected by one password (Cloudflare secret) and a signed 30-day session cookie; no accounts. Why: the brief asks for exactly one password.
- 2026-12-13 — Stack: Cloudflare Workers + D1 on the free plan, plain HTML/CSS/JS, Wrangler as the only (development) dependency, tests with Node's built-in runner. Why: $0 a month with a real database and no server to look after; most free Node hosts either sleep or lose their files.
- 2026-12-13 — MVP is six stories: skeleton, see free times, book, barber login + today's list, cancel, put online. Day closing, barber-added bookings and spam limits wait for v1.0. Why: the smallest version thirty regulars can use.
