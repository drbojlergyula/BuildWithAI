# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-12-04 — Assumed (owner away): the other actions that take an order number (order total, invoice, order summary) were left as they are; a malformed order number (a list instead of a number) makes them fail with a technical error instead of a plain message — found while building the reminder, not fixed because nobody asked; worth a yes
- 2026-12-04 — Assumed (owner away): the reminder takes only a plain whole number as the order number; anything else (text, 1.0, a list, nothing) gets the same "We could not find that order. Please ask at the counter." — never a technical error
- 2026-12-04 — Assumed (owner away): the reminder is given for any of the customer's own orders, whatever its status — nothing in the shop marks an order as ready or collected yet, so there is nothing to check against
- 2026-12-04 — Assumed (owner away): the reminder only returns its text for the website to show; nothing is sent by email or SMS — that would need an outside service, which the house rules forbid without asking
- 2026-12-04 — Assumed (owner away): the reminder follows the order summary's lessons — the date is written 2026. 03. 03., the refusal ends with "Please ask at the counter.", and only the customer who placed the order gets it (staff and others: "We could not find that order.")
- 2026-12-04 — Assumed (owner away): the reminder reads "Your order from 2026. 03. 03. is waiting for you." and, on a second line, "Total with VAT: 2223 Ft" — the same total wording as the summary and the invoice
- 2026-12-04 — Assumed (owner away): the croissant order was placed on the website before this morning's fix (6d8796c) reached it — in this folder a croissant order is already refused, so no shop code was changed, only a test added; the running website needs a restart with the current code, which also clears the bad order (orders live only in memory)
- 2026-12-04 — Assumed (owner away): the order list was not changed to survive a bad order already saved — with the refusal in place none can be saved, and the owner asked only for the refusal
- 2026-12-04 — Assumed (owner away): the order for -2 rolls placed yesterday was not searched for or removed — orders live only in memory, so there is no saved record in this folder to correct; yesterday's takings at the till need a look by hand
- 2026-12-04 — Assumed (owner away, "the answer is yes"): the same fix also refuses an order for a product the shop does not sell — found while reproducing the bug; such an order was saved and then broke the customer's order list
- 2026-12-04 — Assumed (owner away): one wrong line refuses the whole order, nothing is quietly dropped or corrected; no upper limit on quantity was added — the owner asked only for "a whole number above zero"
- 2026-12-04 — Assumed (owner away): a quantity counts as a whole number only if it arrives as a plain whole number (1, 2, 3…); 2.0, the text "2" and yes/no values are refused — strict is safer for totals, and it can be loosened if the website sends quantities as text
- 2026-12-04 — Assumed (owner away): commit messages start with "shop:" from now on; the earlier commit (aba4a8c, "Add order_summary…") keeps its message — rewriting saved history is not something to do unasked
- 2026-12-04 — Assumed (owner away): "Please ask at the counter." is added only to the order summary's own refusal ("We could not find that order."); "Please sign in first." stays as it is (the answer there is to sign in), and the invoice and order total keep their wording — the owner spoke only about the order summary
- 2026-12-04 — Assumed (owner away): only the order summary's date changes to 2026. 03. 03.; the order list still shows 2026-03-03 — the owner spoke only about the order summary
- 2026-12-04 — The order summary shows the date as 2026. 03. 03. — the owner's correction; replaces the "3 March 2026" line below
- 2026-12-04 — SUPERSEDED the same day by the owner: Assumed (owner away): the order summary shows the date as "3 March 2026", not 2026-03-03 — it is read by customers on a phone; the order list keeps its existing date format
- 2026-12-04 — Assumed (owner away): only the customer who placed an order can see its summary; staff and everyone else get "We could not find that order." — same rule as the invoice and the order total, and it does not reveal that someone else's order exists
- 2026-12-04 — Assumed (owner away): no automated check (CI) added yet — the project has no online home (no git remote) for one to run on; offered again in the hand-over
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
