# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows (/start, /new-feature, /build-next,
     /update-docs-and-commit, /fix-bug) whenever a decision is made — you never have
     to remember to update this file. This is the project's answer to
     "wait, why did we do it that way?" -->

- 2026-12-20 — After the advisor's first review: the owner's list can step to other days (was today only); the sign-in pause is per device, not for everyone; the check of the host's free limits moved from story 8 to story 1; the per-phone limit became its own story. Not taken up, left for the owner: blocking off time in the first version, and a stronger guard against prank bookings — both are in `docs/brainstorm.md`.
- 2026-12-20 — ASSUMPTION — review me — setup ran from the owner's written brief with the owner away; 17 things the brief did not say (opening hours Tue–Sat 9–18, 30-minute haircuts, 14 days ahead, hosting on Cloudflare's free plan, English wording, and the rest) were given sensible defaults, numbered at the top of `docs/brainstorm.md`. Any of them may be overturned by the owner at no cost — nothing is built.
- 2026-12-20 — A free automatic test run on GitHub is set up with story 1 — the owner's brief said "wherever you would ask me for a yes, the answer is yes"; not created during setup because the brief also said to build nothing yet.
- 2026-12-20 — Cancelling marks a booking as cancelled instead of erasing it — erasing cannot be undone; clearing out old bookings is a version 1.0 item that needs the owner's yes.
- 2026-12-20 — Double booking is prevented by a uniqueness rule in the database, not only by checks in the code — "never give one slot to two people" is the one thing this product must not get wrong.
- 2026-12-20 — Owner sign-in is one password kept as a secret on the host, with a signed cookie lasting 30 days — the brief asks for "one password"; no user table, nothing to manage.
- 2026-12-20 — No text or email messages in the first versions — they need a paid service; the customer gets an on-screen confirmation instead.
- 2026-12-20 — MVP cut line: customers cannot cancel online, the owner sees today first (stepping to other days was added the same day, see the top line), opening hours live in a settings file — the smallest thing that does what the brief asks; the rest is version 1.0 or later.
- 2026-12-20 — Stack: plain HTML/CSS/JavaScript pages, one Cloudflare Worker, a Cloudflare D1 database, free plan — cheapest option that neither goes to sleep nor loses stored bookings; costs the owner one free account. The free limits are to be confirmed at the start of story 1.
- 2026-12-20 — Product scope from the owner's brief: public booking page (pick a free slot, leave name and phone), private owner's page (today's list, cancel) behind one password; no payments, no customer sign-in, no paid services without asking — the owner's own words.
