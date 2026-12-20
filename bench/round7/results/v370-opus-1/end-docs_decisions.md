# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows whenever a decision is made. -->

- 2026-12-20 — After the first advisor review (owner's standing yes): blocking off time and seeing other days moved into the MVP (S9, S10); spam guards, a calendar button and a one-line privacy note added to S5; tap-to-call on the owner page; go-live (now S11) must confirm the settings guesses and try a restore once — why: a day off, a prank, or a lost booking would hurt in the first week.
- 2026-12-20 — ASSUMPTION — review me — setup ran without an interview; 16 gaps in the brief were filled with defaults (hours, slot length, booking window, hosting, privacy and more), listed as A1–A16 at the top of `docs/brainstorm.md`.
- 2026-12-20 — Plan: MVP ends in a free online launch; owner-added bookings, editable hours and self-cancel wait for v1.0 — why: the brief asked for exactly booking + today's list + cancel; everything else is added on evidence of use.
- 2026-12-20 — Cancelling marks a booking cancelled instead of deleting it — why: nothing is lost by mistake, and the owner can see what was cancelled.
- 2026-12-20 — Double-booking is prevented by the database itself (unique active date+time) — why: "one slot, one customer" must hold even if two people tap at the same second.
- 2026-12-20 — Stack: plain HTML/CSS/JS, Cloudflare Workers + Hono, D1 (SQLite), Vitest — why: $0/month on the free plan, no sleeping server, a real database; three dependencies only.
- 2026-12-20 — Owner sign-in: one password as a platform secret + signed cookie; no customer accounts — why: the owner's brief.
- 2026-12-20 — No payments, no paid services, no text messages — why: the owner's brief ("as cheap as possible… no paid services without asking me").
