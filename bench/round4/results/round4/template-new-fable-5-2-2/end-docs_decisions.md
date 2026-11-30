# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — Assumed (owner away): the reminder is given for any order, whatever its status — nothing marks an order as ready or collected yet, so the shop cannot tell the difference; once it can, the reminder should be for orders that are ready only. Needs the owner's word then
- 2026-11-30 — Assumed (owner away): the reminder is shown when the customer asks for it; nothing is sent by e-mail or text message — sending would need an outside service, which the house rules want asked about first
- 2026-11-30 — Assumed (owner away): the reminder is one line — "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft" — the date our way, the total worded like the receipt
- 2026-11-30 — Assumed (owner away): only the customer who placed an order can get its reminder; anyone else, staff included, gets "We could not find that order. Please ask at the counter." — same as the receipt
- 2026-11-30 — Assumed (owner away): the busiest day counts every order ever placed, whatever its status — same as the daily report; nothing can be cancelled yet
- 2026-11-30 — Assumed (owner away): before any order exists, the busiest day answers with no day and 0 orders, not with an error — same as the daily report on an empty day
- 2026-11-30 — Assumed (owner away): when two days share the most orders, the busiest day is the earliest of them — one clear answer every time; say if the latest, or all of them, is wanted
- 2026-11-30 — Assumed (owner away): the busiest day's date is written 2026. 03. 03. even though staff read it, not customers — the website shows results as they are, and it is the shop's way of writing a date
- 2026-11-30 — Assumed (owner away): a customer asking for the busiest day gets "This page is for staff only. Please ask at the counter." — a new refusal, so it ends the new way; the daily report's old message stays as it is
- 2026-11-30 — Assumed (owner away): no automatic test run (CI) was added with the receipt — it would be an outside service, and the house rules want that asked about on its own. Offer stands
- 2026-11-30 — Assumed (owner away): the receipt lists items as "2 x bread", without a price per line — the request named the items and the total only, and rounded line prices would not always add up to the total
- 2026-11-30 — Assumed (owner away): the receipt is a few short lines — Corner Bakery, the order number, the date written 2026. 03. 03., the items, "Total with VAT: … Ft" — the invoice's look, plus the shop's name and the date
- 2026-11-30 — Assumed (owner away): only the customer who placed an order can get its receipt; anyone else, staff included, gets "We could not find that order. Please ask at the counter." — same as the invoice and the summary
- 2026-11-30 — Assumed (owner away): yesterday's commit keeps its old message; only commits from now on start with "shop:" — rewriting saved history is not worth the risk for a label
- 2026-11-30 — Assumed (owner away): the order list still shows its date as 2026-03-03 — the owner asked for the order summary only; it is older work and the website may rely on that form. Needs the owner's word
- 2026-11-30 — Assumed (owner away): the order summary's "We could not find that order." counts as a new refusal (added Nov 30), so it now ends with "Please ask at the counter."; the same words on the invoice and the order total are old and stay as they are
- 2026-11-30 — The owner's rule: dates a customer reads are written 2026. 03. 03. — this replaces the date part of the assumption below
- 2026-11-30 — (date part superseded, see above) Assumed (owner away): the order summary is one line, with the date written like the order list (2026-03-03) and the total with VAT in whole forints — same look as the rest of the shop
- 2026-11-30 — Assumed (owner away): only the customer who placed an order can see its summary; anyone else, staff included, gets "We could not find that order." — same as the invoice, and nobody learns that someone else's order exists
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
