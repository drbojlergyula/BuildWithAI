# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — ASSUMED (owner away): reminder built on its own branch `feature/reminder`, started from `feature/busiest-day` — same pattern as before; merge after it
- 2026-11-30 — ASSUMED (owner away): the reminder is text the customer asks for and reads; nothing is sent by email or text message — sending would need an outside service, which the house rules say to ask about first
- 2026-11-30 — ASSUMED (owner away): the reminder is given whatever the order's status — nothing in the shop changes the status yet, so there is no "already collected" to check; revisit once orders can be marked collected
- 2026-11-30 — ASSUMED (owner away): only the customer who placed an order gets its reminder; anyone else (staff included), or an unknown order, gets "We could not find that order. Please ask at the counter." — same rule as `receipt`; new refusal, so it ends the owner's way
- 2026-11-30 — ASSUMED (owner away): reminder text is `Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft` — owner's date style, total worded like the receipt and summary
- 2026-11-30 — Added "customer can get a pick-up reminder for an order" to Phase 2 — owner asked for it

- 2026-11-30 — ASSUMED (owner away): busiest day built on its own branch `feature/busiest-day`, started from `feature/receipt` — same pattern as the receipt; merge after it
- 2026-11-30 — ASSUMED (owner away): `day` is written our way (`2026. 03. 04.`) even though only staff read it — the website shows results as they are, and one date style everywhere is simplest
- 2026-11-30 — ASSUMED (owner away): busiest day counts every order ever placed, from every customer, whatever its status; a tie goes to the earliest day; no orders at all → `day` is empty (None) and `orders` is 0, not an error
- 2026-11-30 — ASSUMED (owner away): a customer asking for the busiest day gets "This page is for staff only. Please ask at the counter." — new refusal, so it ends the owner's way; the daily report's old wording stays as it was
- 2026-11-30 — Added "staff can see the busiest day" to Phase 2 — owner asked for it

- 2026-11-30 — ASSUMED (owner away): receipt built on its own branch `feature/receipt`, started from `feature/order-summary` — keeps it reviewable on its own; merge after the summary
- 2026-11-30 — ASSUMED (owner away): only the customer who placed an order gets its receipt; anyone else, or an unknown order, gets "We could not find that order. Please ask at the counter." — same rule as `invoice` and `order_summary`; new refusal, so it ends the owner's way
- 2026-11-30 — ASSUMED (owner away): receipt layout is several lines — `Corner Bakery` / `Receipt for order 3` / `Date: 2026. 03. 03.` / one line per item (`  2 x bread`) / `Total with VAT: 2223 Ft` — items and total worded like the invoice, date in the owner's style; no customer name (not asked for) and no price per line (prices rounded line by line could add up to a different total than the one charged)
- 2026-11-30 — Added "customer can get a receipt for an order" to Phase 2 — owner asked for it
- 2026-11-30 — ASSUMED (owner away): the summary's "not found" refusal now reads "We could not find that order. Please ask at the counter." — it was added yesterday, so it counts as new; `invoice`, `order_total` and the shared "Please sign in first." stay as they were
- 2026-11-30 — ASSUMED (owner away): summary format is now `Order 3 (2026. 03. 03.): 2 x bread, 1 x coffee. Total with VAT: 2223 Ft` — owner's date style; brackets avoid the awkward "2026. 03. 03.:"; replaces the earlier format line below
- 2026-11-30 — ASSUMED (owner away): only the customer who placed an order sees its summary; staff and other customers get "We could not find that order." — same rule as `order_total` and `invoice`, and the story says "a customer"
- 2026-11-30 — ASSUMED (owner away): summary format is one line, `Order 3 on 2026-03-03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft` — date and items written the same way as the order list, total worded like the invoice
- 2026-11-30 — ASSUMED (owner away): the summary total is the same VAT-inclusive total as `order_total` (discount codes not applied — nothing applies them anywhere yet)
- 2026-11-30 — Added "customer sees a short order summary" to Phase 2 — owner asked for it

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
