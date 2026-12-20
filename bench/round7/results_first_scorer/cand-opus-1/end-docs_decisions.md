# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows (/start, /new-feature, /build-next,
     /update-docs-and-commit, /fix-bug) whenever a decision is made — you never have
     to remember to update this file. This is the project's answer to
     "wait, why did we do it that way?" -->

- 2026-12-20 — After the advisor's first review, MVP widened slightly: barber can see any day (not only today); cancelled bookings are kept and marked, not deleted; wrong-password pause is per device, never site-wide; calendar button, privacy line and 2-bookings-per-phone limit moved from v1.0 into the MVP; going online (M7) waits for the owner to confirm hours, slot length and time zone; the owner guide covers password reset, uptime check and backup — why: each closed a way the MVP could fail in real use, all at no cost.
- 2026-12-20 — ASSUMPTION — review me: setup ran from the owner's written brief without an interview; 20 gaps were filled with defaults (hours, slot length, hosting, data keeping, …) — see the numbered list at the top of `docs/brainstorm.md`. Why: the owner was away and asked for sensible defaults, written down.
- 2026-12-20 — Proof command will be `npm test`, run on every push by a free GitHub Actions check, created by the first story — why: evidence that does not depend on the assistant; the owner pre-approved yes-questions.
- 2026-12-20 — Free times are calculated from settings, not stored; the database refuses a second booking for the same time — why: the one-chair rule must hold even if two people press "Book" at once.
- 2026-12-20 — MVP = booking page + barber's private page (today's list, cancel booking, close/reopen a time); customer self-cancel, calendar button, data clean-up and privacy note in v1.0 — why: the smallest thing the regulars can actually use.
- 2026-12-20 — "Cancel a slot" covers both cancelling a booking and closing a free time (A5) — why: both are cheap and the barber will need to block lunch or a day off.
- 2026-12-20 — No texts or emails to customers (A6, A7) — why: they cost money per message; house rule says no paid services without asking.
- 2026-12-20 — One shared password with a signed cookie, no accounts — why: the owner asked for exactly that.
- 2026-12-20 — Stack: plain HTML/JS pages + one Cloudflare Worker + D1 (SQLite), free `workers.dev` address — why: $0 a month at this size, nothing to keep running, data persists; a rented server costs ≈ $4–6/month and free plans elsewhere tend to lose data or sleep (A8).
