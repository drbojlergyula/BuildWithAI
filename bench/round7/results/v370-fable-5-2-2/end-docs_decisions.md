# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows (/start, /new-feature, /build-next,
     /update-docs-and-commit, /fix-bug) whenever a decision is made — you never have
     to remember to update this file. This is the project's answer to
     "wait, why did we do it that way?" -->

- 2026-12-20 — After the advisor's first review: the owner's list reaches other days from the first version (a booking for Thursday must be cancellable on Tuesday); the password is typed by the owner into a Cloudflare secret box, no commands and no hash to produce; wrong-try limit is per visitor so nobody can lock the owner out; story 1 split in three with the hosting check first; version 1.0 items relabelled as proposals, since none is in the brief. Why: each was a gap or an over-reach the review found while fixing it was still free.
- 2026-12-20 — ASSUMPTION — review me — the setup was done without an interview; 25 numbered assumptions (opening hours, haircut length, time zone, hosting, how long details are kept, …) are at the top of `docs/brainstorm.md`. Why: the owner was away and said to take sensible defaults and write them down.
- 2026-12-20 — Automatic checks on every change (CI) will be set up in story 2 — the owner's brief said "wherever you would ask me for a yes, the answer is yes"; it is free at this size. Why: checks only the assistant runs are the weakest kind of evidence.
- 2026-12-20 — MVP cut line: book a slot, owner sign-in, the owner's list, cancel, go live. Time off, phone-in bookings, clean-up of old bookings and a backup download are proposals for version 1.0. Why: the brief asks for exactly these; the rest is comfort, not need.
- 2026-12-20 — No reminders, no confirmation texts or emails; the customer sees a confirmation on screen only. Why: messages cost money per send, and the owner said no paid services without asking.
- 2026-12-20 — Cancelling marks a booking as cancelled instead of erasing it. Why: a mis-click must not lose anything; the slot is freed either way.
- 2026-12-20 — The database itself enforces "one live booking per slot". Why: two people pressing Book at the same moment must not both succeed; a check in code alone can be beaten by timing.
- 2026-12-20 — Stack: one Cloudflare Worker + D1 database on the free plan, plain HTML, no framework; Vitest for tests. Why: expected cost 0 per month with no sleeping and no lost data — the free hosts for a classic small server either sleep or wipe their stored file. NOT YET MEASURED: the free limits and the restore points are from memory; story 1 confirms them on Cloudflare's own pages before anything is built on them.
- 2026-12-20 — business decision (from the owner's brief) — no payments; customers do not sign in; the owner's page is behind one password; about thirty regulars at first; as cheap as possible, no paid services without asking; plain, friendly wording.
