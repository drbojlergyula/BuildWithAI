# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows whenever a decision is made.
     This is the project's answer to "wait, why did we do it that way?" -->

- 2026-12-20 — After the first advisor review: the owner's page also steps to other days (MVP story 9, a widening of the brief's "today's list" — A11); the hosting check is its own first story; proving a restore from backup moved from v1.0 into the MVP; go-live split into the check and the owner's own clicks. Not taken: closing whole days stays first in v1.0 (A10). Why: customers book 14 days ahead, so an owner who sees only today cannot cancel tomorrow; and "a booking must not disappear" needs a tried restore before real customers.
- 2026-12-20 — ASSUMPTION — review me — the setup ran without an interview; eighteen assumptions (A1–A18) are listed at the top of `docs/brainstorm.md`. Opening hours (A1), slot length (A2) and the shop's name and time zone (A8) are the ones only the owner can know. Why: the owner was away and said to take sensible defaults and write them down.
- 2026-12-20 — Automatic test runs (CI) will be set up in story 2, together with the first test — the owner's blanket "yes" covers the offer. Why: nothing can be run automatically before a test exists, and the brief said not to build yet.
- 2026-12-20 — Independent checks at the default level: before go-live and whenever the owner asks; no `Rigor: strict`. Why: the cheapest setting, and the product is small. (A17)
- 2026-12-20 — MVP cut line (the "today only" part was widened the same day — see the line above the assumptions): the owner's page shows today only; no customer self-cancel; no closing of free slots; no protection against fake bookings; no notifications. All are in the v1.0 plan. Why: the brief asked for exactly booking, today's list and cancel; only regulars will have the link. (A4, A5, A10, A11, A12)
- 2026-12-20 — Cancelling marks a booking "cancelled"; nothing is erased automatically. Why: erasing cannot be undone and the owner has not said how long to keep things. (A6)
- 2026-12-20 — The database itself guarantees one booking per slot. Why: a check only in the page would let two people win the same slot at the same moment.
- 2026-12-20 — Owner sign-in is one password held as a hosting secret plus a signed cookie; no accounts, no outside sign-in service. Why: the brief asks for exactly one password, and anything more adds cost or complexity.
- 2026-12-20 — No text messages or emails in the first version. Why: text messages cost money and the house rules say no paid services without asking. (A5)
- 2026-12-20 — Stack: plain HTML/CSS/JavaScript pages, one Cloudflare Worker, a D1 database, on the free plan and the free address. Why: "as cheap as possible to run" — no monthly bill, nothing to keep switched on, bookings stored durably. Not yet confirmed against today's free-plan limits; story 1 measures before building. (A7)
