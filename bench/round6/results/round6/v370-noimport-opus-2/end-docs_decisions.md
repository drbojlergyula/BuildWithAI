# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-12-04 — ASSUMED: the reminder text reads "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft" — wording is mine; the date style and total wording match the order summary
- 2026-12-04 — ASSUMED: only the customer who placed the order gets its reminder; anyone else, staff too, a missing order or no order number all get "We could not find that order. Please ask at the counter." — same rule and message as the order summary
- 2026-12-04 — ASSUMED: the reminder only returns the text; nothing is sent by email or SMS — sending would need an outside service, which the house rules say needs asking first
- 2026-12-04 — ASSUMED: a reminder is given for any of the customer's orders, whatever its status — nothing marks an order as collected yet
- 2026-12-04 — Added the pick-up reminder (`reminder`) to Phase 2 — the owner asked for it
- 2026-12-04 — LESSON — the order took product names on trust, and the crash only showed up later, on a different page (the order list) — check every product name where the order comes in, against the same price list the totals use
- 2026-12-04 — ASSUMED: one product we do not sell refuses the whole order (nothing stored), with "Sorry, we do not sell that. You can order bread, roll, cake or coffee." — wording is mine; it does not repeat what the customer typed, and the list of products comes from the price list so it stays current; no "Please ask at the counter." because the customer can fix it themselves
- 2026-12-04 — ASSUMED: names must match the price list exactly ("Bread" is refused, not corrected) — same strict reading as quantities; easy to loosen later
- 2026-12-04 — ASSUMED: the croissant order already placed is not repaired — orders live in memory, so it is gone once the shop restarts; the order list for that customer stays broken until then
- 2026-12-04 — Fixed the "unknown product is accepted" bug noted earlier (the "bagel" note below) — the owner reported it as the croissant order
- 2026-12-04 — LESSON — the order took quantities on trust (the code checked only that the list was not empty) — check every number a customer types where the order comes in, before it is stored or totalled
- 2026-12-04 — ASSUMED: quantities must be real whole numbers; 2.0, "2" and True are refused, not converted — the plain reading of "a whole number above zero"; converting is easy to add later
- 2026-12-04 — ASSUMED: one bad line refuses the whole order (nothing is stored), with "Please choose how many you would like: a whole number, 1 or more." — wording is mine and easy to change; it does not end "Please ask at the counter." because the customer can fix it themselves
- 2026-12-04 — ASSUMED: orders already placed with bad quantities are left as they are — everything is in memory, and changing stored orders would be a data change needing the owner; staff should check yesterday's -2 roll order at the till
- 2026-12-04 — Noted, not fixed: an unknown product name (e.g. "bagel") is accepted when ordering and then breaks the total — a second bug, left for the owner to decide

- 2026-12-04 — ASSUMED: the earlier order-summary commit (ffce526) stays as it is; its message is not rewritten to start with "shop:" — it was already committed, rewriting history is the riskier default; this fix is the first "shop:" commit
- 2026-12-04 — ASSUMED: "Please sign in first." stays unchanged — it is shared by every action and asks the customer to do something themselves; only the summary's own refusal ends with "Please ask at the counter."
- 2026-12-04 — ASSUMED: the new date style (2026. 03. 03.) applies to the order summary only; the order list still shows 2026-03-03 — the owner named the summary; easy to extend
- 2026-12-04 — Order summary date reads "2026. 03. 03." and its refusal ends "Please ask at the counter." — the owner asked; supersedes the date part of the summary-format assumption below

- 2026-12-04 — Added a CI workflow (`.github/workflows/tests.yml`) that runs `python3 -m unittest -q` on every push — the rules ask for this once there are tests; the owner said yes in advance while away
- 2026-12-04 — ASSUMED: order summary only for the customer who placed the order (staff get "We could not find that order." too) — same rule as order total and invoice; staff have the daily report
- 2026-12-04 — ASSUMED: summary text is three lines: "Order N on YYYY-MM-DD", the items ("2 x bread, 1 x coffee"), "Total with VAT: N Ft" — same date and item style as the order list, same total wording as the invoice; the owner was away, so easy to change
- 2026-12-04 — Added order summary to Phase 2 — the owner asked for it

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
