# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows whenever a decision is made.
     This is the project's answer to "wait, why did we do it that way?" -->

- 2026-12-20 — Plan and design adjusted after the advisor's first review: tests-on-GitHub moved to story 2; two oversized stories split (now 14); an early "hello page on the real address" story added, with a measurement of the password check against the free plan's limits; restore drill moved into go-live; wrong-password pause counted per visitor; cancelling asks "free it up or keep it closed"; house rule 6 names the already-chosen stack. Not taken: moving "see other days" into the MVP — the brief says today's list; flagged in assumption 10 for the owner. Why: each was a gap or contradiction cheaper to fix on paper.
- 2026-12-20 — ASSUMPTION — review me — setup ran without an interview (owner away, brief in writing); 22 gaps were filled with defaults, numbered at the top of `docs/brainstorm.md`. Why: the owner said to take the sensible default and write it down. None is built on yet.
- 2026-12-20 — The template's own README, PRIVACY, LICENSE, `bench/` and `.github/` are left untouched for now — why: `.github/` is a protected area and replacing the README is not "filling in the documents"; proposed for the owner's yes (assumption 22).
- 2026-12-20 — No skills or team members created at setup — why: only the owner's own answer authorises one; a candidate is noted in the brainstorm (assumption 21).
- 2026-12-20 — Automatic tests on GitHub are in the plan (story 2) — why: the brief answered yes to yes/no questions, and it is free; without it every check is only the assistant's own word.
- 2026-12-20 — Cancelling marks a booking as cancelled instead of erasing it; erasing happens only in a 90-day clean-up that still needs the owner's confirmation — why: house rule 7, and a mistaken cancel stays recoverable.
- 2026-12-20 — Double-booking is prevented by a rule inside the database, not by the page — why: two customers can press Book in the same second; only the database sees both.
- 2026-12-20 — Owner sign-in: one password kept as a scrambled value in the host's secret store, signed cookie for 30 days, pause after 5 wrong tries — why: the brief asks for one password; no sign-in service means no cost and no extra account.
- 2026-12-20 — Public form protection: at most 2 upcoming bookings per phone number and a hidden spam trap, no "prove you are human" puzzle — why: thirty regulars should not be made to solve puzzles; the limit stops one prank from filling the week.
- 2026-12-20 — MVP cut line: book a slot, owner signs in, sees today, cancels. Other days, blocking time off, hand-entered bookings and the clean-up are Version 1.0; reminders, self-service cancelling and a custom address are 2.0+ — why: the brief names exactly these four things; the rest is comfort.
- 2026-12-20 — No text messages or emails; confirmation on screen only — why: messages cost money or need an outside service, and the house rule is no paid services without asking.
- 2026-12-20 — Stack: Cloudflare Workers + D1 database on the free plan, plain HTML/CSS/JavaScript, no framework, Vitest for tests — why: 0 per month, nothing to maintain, does not fall asleep, and the database is not wiped between visits (free "always-on server" offers typically sleep or lose their files). Free limits to be re-checked in story 1 before anything depends on them.
