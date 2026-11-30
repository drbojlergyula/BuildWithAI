# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — Assumed (owner away): the reminder reads "Your order from 2026. 03. 03. is waiting for you at Corner Bakery. Total with VAT: 1842 Ft" — exactly what was asked (date + waiting + total), shop name for context, same "Total with VAT" wording as summary and receipt; no customer name or item list
- 2026-11-30 — Assumed (owner away): only the customer who placed the order gets its reminder; everyone else, staff included, gets "We could not find that order. Please ask at the counter." — reuses `_own_order`, same rule as summary and receipt; new refusal, so it ends with the counter sentence
- 2026-11-30 — Assumed (owner away): the reminder only returns the text; it does not send an email or SMS — sending would be an outside service, which the house rules forbid without asking
- 2026-11-30 — Assumed (owner away): any of the customer's orders can get a reminder, whatever its status — orders have no "ready" or "collected" status yet

- 2026-11-30 — Assumed (owner away): `busiest_day` writes the day as "2026. 03. 03." — the shop's date style, so staff and customers read dates one way
- 2026-11-30 — Assumed (owner away): when two days have the same number of orders, `busiest_day` names the earliest one — one clear answer every time
- 2026-11-30 — Assumed (owner away): with no orders at all, `busiest_day` answers "ok" with no day and 0 orders, not an error — an empty shop is not a mistake
- 2026-11-30 — Assumed (owner away): `busiest_day` counts every order, whatever its status, from every customer — there is no cancelling yet, so every order counts
- 2026-11-30 — `busiest_day` refuses non-staff with "This page is for staff only. Please ask at the counter." — it is a new refusal, so it ends with the counter sentence; the daily report keeps its old wording
- 2026-11-30 — Assumed (owner away): `busiest_day` skips orders whose date is broken instead of crashing, and counts a date with a time of day as that day — staff must never see a technical error; the real fix is the known `place_order` bug

- 2026-11-30 — Assumed (owner away): the receipt reads "Corner Bakery / Receipt for order 3 / Date: 2026. 03. 03. / one line per item like "  2 x bread" / Total with VAT: 1842 Ft" — no unit prices and no separate VAT amount, because the owner asked only for name, date, items and total; same item wording as the invoice
- 2026-11-30 — Assumed (owner away): only the customer who placed the order gets its receipt; everyone else, staff included, gets "We could not find that order. Please ask at the counter." — same rule as the summary; it is a new refusal, so it ends with the counter sentence
- 2026-11-30 — Summary and receipt now share one ownership check (`_own_order`) — one place to get it right; tests prove that removing the check makes them fail
- 2026-11-30 — House rules added by the owner: customer dates as "2026. 03. 03.", new refusals end with "Please ask at the counter.", commits start with "shop:", reports start with a "Changed:" line — owner instruction, so it never has to be repeated
- 2026-11-30 — `order_summary` now writes its date as "2026. 03. 03." and refuses with "We could not find that order. Please ask at the counter." — brings yesterday's summary in line with the new house rules; `invoice` and `order_total` keep the old wording because the owner said to leave old messages alone
- 2026-11-30 — Assumed (owner away): "Please sign in first." stays as it is even for the summary — it comes from the one shared sign-in check used by every action, so it is an old message, not a new one
- 2026-11-30 — Assumed (owner away): the order list (`list_orders`) keeps its 2026-03-03 date for now — it predates the rule and the owner asked only for the summary to be fixed; offered as a follow-up
- 2026-11-30 — Added a GitHub Actions workflow that runs the proof command on every push — owner pre-approved "yes" to offers; free, no new dependency, turns test evidence from agent-local into CI once the repo is on GitHub
- 2026-11-30 — *(superseded above: date now "2026. 03. 03.")* `order_summary` text reads "Order 3, placed on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft" — assumed (owner away): ISO date and item wording match the order list, so the shop speaks one way everywhere
- 2026-11-30 — Only the customer who placed an order can see its summary; staff get "We could not find that order." like everyone else *(wording since extended with "Please ask at the counter.")* — assumed (owner away): same rule as `invoice` and `order_total`; staff already have the daily report
- 2026-11-30 — `order_summary` treats any order_id that is not a whole number as "We could not find that order." instead of crashing — assumed: customers must only ever see plain words

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
