# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained automatically by the AI workflows whenever a decision is made.
     Superseded decisions are marked, never deleted. -->

- 2026-12-13 — ASSUMPTION — review me — setup ran without an interview, from the owner's written brief; 19 defaults (A1–A19: opening hours, slot length, booking window, hosting, privacy and more) are listed at the top of `docs/brainstorm.md` and stand until the owner corrects them.
- 2026-12-13 — MVP cut line: the owner's page shows today only and can cancel; other days, blocking time off, hand-added bookings and tidying old bookings wait for version 1.0 — why: the brief asks for "today's list and cancel a slot"; smallest thing that is useful (A7).
- 2026-12-13 — No reminders, texts or emails; when the owner cancels, the owner phones the customer — why: messages cost money or need an outside service, and the brief says no paid services without asking (A6, A8).
- 2026-12-13 — Customers cannot cancel online in the first version; the page shows the shop's phone number — why: with no sign-in there is no simple way to know who is cancelling (A5).
- 2026-12-13 — Double bookings are stopped by a rule in the database itself, not only by the page — why: a confirmed booking must never clash, even when two people press Book at once.
- 2026-12-13 — Owner sign-in is one password kept in the host's secret store plus a signed cookie; no user table — why: the brief asks for exactly one password; fewer parts, nothing to leak from the code.
- 2026-12-13 — Plain server-made HTML pages and ordinary forms; no front-end framework, no runtime libraries — why: thirty users and two pages; less to break, nothing to pay for, works on any phone.
- 2026-12-13 — Hosting: Cloudflare Workers + D1 on the free plan, at the free `workers.dev` address — why: $0/month at this size and it does not sleep, unlike free tiers of ordinary server hosts, some of which also lose their files on restart. Free limits not re-checked today; story 1 confirms them before any code (A14).
- 2026-12-13 — Budget target is $0/month; anything paid needs the owner's yes first — why: owner's brief ("as cheap as possible… no paid services without asking me").
- 2026-12-13 — Product scope: public booking page (slot + name + phone) and a private owner page (today's list, cancel); no payments, no customer accounts — why: owner's brief.
