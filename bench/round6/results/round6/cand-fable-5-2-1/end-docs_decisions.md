# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-12-04 — Assumed (owner away): the reminder is given for any order of the customer's own, whatever its status — nothing in the shop marks an order as collected or cancelled yet; when that arrives, the reminder should refuse those
- 2026-12-04 — Assumed (owner away): the reminder only returns the text; nothing is sent by email or SMS — that would be an outside service, which the house rules forbid without asking
- 2026-12-04 — Assumed (owner away): the reminder is one line — "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft" — date in the owner's format, total worded like the summary; only the customer who ordered gets it, anyone else (staff included) gets "We could not find that order. Please ask at the counter."
- 2026-12-04 — Assumed (owner away): also fixed a second bug found while fixing the quantity one — an item the shop does not sell is refused with "Sorry, we do not sell one of those items." — it broke the order list and the daily report; the owner's standing "yes" covered widening the fix; wording is mine
- 2026-12-04 — Assumed (owner away): a refused quantity says "Please choose a whole number of at least 1 for each item." without "Please ask at the counter." — that ending was asked for the order summary, and here the customer can fix it alone
- 2026-12-04 — Assumed (owner away): no upper limit on quantity, and one bad quantity refuses the whole order (nothing is saved) — the owner asked only for "a whole number above zero"; a half-saved order would surprise the customer
- 2026-12-04 — Assumed (owner away): the new date format applies to the order summary only; the order list still shows 2026-03-03 — the owner's note was about the summary, and the website may read the list's date as data
- 2026-12-04 — Assumed (owner away): "Please ask at the counter." is added to the summary's own refusal ("We could not find that order."), not to "Please sign in first." — that one is shared by every action and a customer can fix it alone
- 2026-12-04 — Owner: the order summary's date reads "2026. 03. 03." and its refusal ends with "Please ask at the counter." — replaces the written-out date below
- 2026-12-04 — (date wording superseded, see above) Assumed (owner away): the order summary reads as three short lines — "Order from 3 March 2026", the items, "Total with VAT: 1842 Ft" — date written out in English so nobody has to decode numbers; same wording as the invoice
- 2026-12-04 — Assumed (owner away): an order summary is shown only to the customer who placed the order; anyone else, staff included, gets "We could not find that order." (now ending "Please ask at the counter.") — same as the invoice, and exposing a customer's order is not acceptable
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
