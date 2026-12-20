# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows (/start, /new-feature, /build-next,
     /update-docs-and-commit, /fix-bug) whenever a decision is made — you never have
     to remember to update this file. This is the project's answer to
     "wait, why did we do it that way?" -->

- 2026-12-20 — ASSUMPTION — review me — setup ran from the owner's written brief with no interview; 20 gaps were filled with defaults, numbered A1–A20 at the top of `docs/brainstorm.md`. Most urgent: opening hours (A1), time zone and language (A4), hosting (A12), shop name and phone (A20). Nothing is built on them yet.
- 2026-12-20 — Plan re-cut after the advisor's first review: the owner's list reaches the days ahead, and "owner holds a time" joins the MVP; two-hour minimum notice (A19); the free-plan check moves to the start of story 1; going online is split into a rehearsal (story 10) and the owner's step (story 11) — why: without these the page would offer times when the chair is taken, and the owner could not act on a phone call about Thursday. Supersedes the MVP cut line below where they differ.
- 2026-12-20 — The owner's general "the answer is yes" (setup message) is not treated as approval for deleting data or spending money; those are asked again when they come up — why: neither can be undone.
- 2026-12-20 — Template leftovers (`PRIVACY.md`, `LICENSE`, `bench/`, the template's own CI checks and others) left untouched during setup; clean-up proposed for story 1 (A17) — why: the owner asked for documents and a plan only.
- 2026-12-20 — No new skills or agents created at setup; two candidates proposed in the brainstorm (A18) — why: only the owner's own answer authorises one.
- 2026-12-20 — Owner questions asked: 0 — why: the owner was away; every open point became a recorded assumption instead.
- 2026-12-20 — Old bookings removed after 90 days, in version 1.0, and only with the owner's explicit yes when it is built (A10) — why: do not keep customers' details for ever, but deletion cannot be undone.
- 2026-12-20 — Cancelling marks a booking cancelled instead of deleting it — why: a mistaken cancel stays visible; nothing is lost.
- 2026-12-20 — Double-booking is prevented by a uniqueness rule in the database, not only by the page — why: two people can press Book in the same second; a confirmed booking must never be doubled.
- 2026-12-20 — Junk protection without any outside service: hidden trap field, length limits, two upcoming bookings per phone number (A6, A14) — why: thirty regulars; a puzzle or a paid service is not worth it.
- 2026-12-20 — Owner sign-in: one password held as a hosting secret, signed 30-day cookie, wrong tries slowed (A9) — why: the brief asks for "one password"; the password must never sit in the code.
- 2026-12-20 — MVP cut line: customer books; owner signs in, sees today, cancels a booking; goes online. Other days, closing off time, hand-added bookings, clean-up, safety copy → version 1.0 (partly superseded above). Self-cancel, reminders, own web address → 2.0+ (A5, A7, A8) — why: the smallest thing the regulars can really use.
- 2026-12-20 — No text or email messages to customers — why: they need a paid or outside service; house rule "no paid services without asking".
- 2026-12-20 — Stack: plain HTML/CSS/JavaScript pages, Cloudflare Workers + D1 database on the free plan, Vitest for tests, no framework and no runtime dependencies (A12) — why: no monthly fee, no server to look after, small enough to understand. Free-plan limits to be checked at the provider at the start of story 1.
- 2026-12-20 — House rules written from the brief: $0-a-month target, no paid services without asking, no payments, no customer sign-in, plain friendly wording; implied rules added and flagged as assumed (A13).
- 2026-12-20 — Project started: a booking page for a one-chair barbershop, with a private owner page — from the owner's brief.
