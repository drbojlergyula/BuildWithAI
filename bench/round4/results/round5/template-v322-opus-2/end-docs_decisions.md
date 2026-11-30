# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — Pick-up reminder wording: one line, `Your order from 2026. 03. 03. is waiting for you at Corner Bakery. Total with VAT: 1842 Ft` — same date style and total wording as the summary and receipt; no customer name, items or order number, because the owner asked only for the date and total — owner away; sensible default, assumed
- 2026-11-30 — Only the customer who placed an order can get its reminder; staff are refused too, and someone else's order or an unknown one gets "We could not find that order. Please ask at the counter." (same rule as receipts and summaries) — protects customers' details; assumed while the owner was away; tier LOAD-BEARING (ownership check)
- 2026-11-30 — The reminder does not look at the order's status: today every order stays `pending`, so there is nothing to check yet; listed as a known issue for when orders can be collected or cancelled — assumed while the owner was away

- 2026-11-30 — Busiest day (`busiest_day`) is staff only, like the daily report: customers get "This page is for staff only." It shows only a date and a count, never who ordered what — owner's request; tier LOAD-BEARING (permission check)
- 2026-11-30 — Busiest day returns the date as `2026-03-04` (the same style as the order list, which the website already shows), counts all orders whatever their status, gives a tie to the earliest day, and with no orders returns no day and 0 orders rather than an error — owner away; sensible defaults, assumed
- 2026-11-30 — No CI added with this feature: the repository has no remote, so a CI workflow would never run; it stays on the known-issues list — assumed while the owner was away

- 2026-11-30 — Receipt format: several lines — `Corner Bakery` / `Receipt for order 3` / `Date: 2026. 03. 03.` / one line per item (`  2 x bread`) / `Total with VAT: 1842 Ft`. No per-item prices, because rounding each line separately could make the lines not add up to the total — owner away; sensible default, assumed
- 2026-11-30 — Receipt uses the same date style as the order summary (`2026. 03. 03.`) and the same refusal, "We could not find that order. Please ask at the counter." — matches the owner's latest wishes for customer-facing text; assumed while the owner was away
- 2026-11-30 — Only the customer who placed an order can get its receipt; staff are refused too, and someone else's order looks exactly like a missing one (same rule as invoices and summaries) — protects customers' details; assumed while the owner was away

- 2026-11-30 — Order summary date now reads `2026. 03. 03.` (owner's request); the order list keeps its ISO date — the owner asked about the summary only; assumed while the owner was away
- 2026-11-30 — When the order summary refuses (someone else's order, unknown or missing order), the message ends with "Please ask at the counter." (owner's request). The shared "Please sign in first." for signed-out visitors is left as is, because it is used by every action — assumed while the owner was away
- 2026-11-30 — The first order-summary commit is left as it is; the fixes go in a new commit starting with "shop:" — rewriting saved history is avoided without the owner present; assumed
- 2026-11-30 — Order summary format (date format superseded above): `Order 3 on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft` (one line, same item wording as the order list) — owner away; sensible default, assumed
- 2026-11-30 — Only the customer who placed an order can see its summary; staff are refused too (same rule as invoices), and someone else's order looks exactly like a missing one — protects customers' details; assumed while the owner was away
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
