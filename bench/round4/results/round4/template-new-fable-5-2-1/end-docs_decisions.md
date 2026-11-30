# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — Kept a learned skill, `learned-order-text-action`: the recipe for an action that gives a customer text about their own order — done three times now, checked each time; the owner's standing yes while away covered the one yes it needs. Say "drop it" to remove
- 2026-11-30 — The reminder shows the total as it is today, with VAT, and ignores discount codes — same as the summary and the receipt; nothing applies discounts yet (assumed while the owner was away)
- 2026-11-30 — Any order can get a reminder, whatever its status — nothing marks an order as picked up yet, so every order is still waiting; once pick-up is recorded, a collected order should be refused instead (assumed while the owner was away)
- 2026-11-30 — The reminder only returns its text for the website to show; nothing is sent by email or SMS — the owner asked for "text" back, and sending would need an outside service, which the house rules forbid without asking (assumed while the owner was away)
- 2026-11-30 — The reminder reads "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft" — the date is the day the order was placed, written the shop's way; no order number or item list, as the owner listed only the date and the total (assumed while the owner was away)
- 2026-11-30 — Only the customer who placed an order can get its reminder; anyone else, staff included, gets "We could not find that order. Please ask at the counter." — same as the receipt, and it does not reveal that the order exists (assumed while the owner was away)
- 2026-11-30 — Before any order exists, the busiest day answers with no day and 0 orders instead of an error — there is nothing to refuse, and "ask at the counter" would be an odd thing to tell staff (assumed while the owner was away)
- 2026-11-30 — When two days tie for the most orders, the busiest day is the earliest of them — one clear answer every time (assumed while the owner was away)
- 2026-11-30 — The busiest day counts every order of every customer, by the day it was placed, whatever its status — nothing can cancel an order yet (assumed while the owner was away)
- 2026-11-30 — The busiest day writes its date as 2026. 03. 03. even though only staff read it — the website shows it to a person as it is, and that is how the shop writes dates; a one-line change if staff should get 2026-03-03 (assumed while the owner was away)
- 2026-11-30 — A customer who asks for the busiest day gets "This page is for staff only. Please ask at the counter."; the daily report keeps its old "This page is for staff only." — owner: new refusals end with that sentence, old ones stay
- 2026-11-30 — The receipt lists each item as "2 x bread", without a price per item, and shows one total with VAT (no separate net and VAT lines) — the owner asked for the items and the total; same form as the invoice (assumed while the owner was away)
- 2026-11-30 — The receipt shows the shop's name, "Date: 2026. 03. 03.", the items and the total, one per line, and no order number or customer name — exactly what the owner listed; the date is the day the order was placed (assumed while the owner was away)
- 2026-11-30 — Only the customer who placed an order can get its receipt; anyone else, staff included, gets "We could not find that order. Please ask at the counter." — same as the order summary, and it does not reveal that the order exists (assumed while the owner was away)
- 2026-11-30 — The order list still shows its date as 2026-03-03 and was not touched — the owner asked for the order summary to be put right; changing the list is a separate, one-line job waiting for a yes (assumed while the owner was away)
- 2026-11-30 — Yesterday's commit keeps its old message; only commits from now on start with "shop:" — rewriting saved history is not worth it for a label (assumed while the owner was away)
- 2026-11-30 — The order summary's own refusal now reads "We could not find that order. Please ask at the counter."; the invoice, the order total and "Please sign in first." keep their old wording — owner: new refusals end with that sentence, old ones stay (the summary's refusal counts as new: it was added yesterday)
- 2026-11-30 — The order summary writes its date as 2026. 03. 03. — owner's correction; replaces the "3 March 2026" line below
- 2026-11-30 — No CI added yet for the tests — the project has no remote, so where it would run is unknown; the offer stands (assumed while the owner was away)
- 2026-11-30 — The order summary shows the total as it is today, with VAT, and ignores discount codes — same as the order list and the invoice; nothing applies discounts yet (assumed while the owner was away)
- 2026-11-30 — The order summary writes the date in words ("3 March 2026") and reads as one line — a customer reads it on a phone; the order list keeps its 2026-03-03 form (assumed while the owner was away)
- 2026-11-30 — Only the customer who placed an order can see its summary; anyone else, staff included, gets "We could not find that order." — same as the invoice, and it does not reveal that the order exists (assumed while the owner was away)
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
