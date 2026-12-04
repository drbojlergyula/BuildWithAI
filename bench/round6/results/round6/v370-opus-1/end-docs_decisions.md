# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-12-04 — ASSUMED: the reminder is sent for any of the customer's orders, whatever its status (today every order is "pending"; nothing marks an order collected yet) — owner away, sensible default
- 2026-12-04 — ASSUMED: `reminder` behaves like `order_summary` — only the customer who placed the order gets it (staff too get "not found"), unknown or someone else's order or a non-number order id all give "We could not find that order. Please ask at the counter." — same refusal wording as the summary, owner away
- 2026-12-04 — ASSUMED: reminder text is `Your order from 2026. 03. 03. is waiting for you. Total: 1842 Ft` — the owner's date format from the summary, total with 27% VAT, no customer name — owner away, easy to reword
- 2026-12-04 — Added the pick-up reminder (`reminder`) to Phase 2 — owner asked for it
- 2026-12-04 — ASSUMED: the croissant order was most likely placed before this morning's unknown-product fix went live — today's code already refused it; the one remaining hole (order lines could change after being checked) is closed. Orders live in memory, so restarting the site with this fix clears the old croissant order; the order list was not made to skip unknown products, since that would hide bad data instead of refusing it
- 2026-12-04 — LESSON — the order was checked, then the caller's own item rows were stored, so a later change could get past the check — store fresh copies of exactly what was checked, never the incoming object
- 2026-12-04 — Also fixed unknown products being accepted (found while fixing quantities); widening scope pre-approved by the owner while away. ASSUMED wording: "Sorry, we do not sell that. Please pick something from our list."
- 2026-12-04 — LESSON — customer input reached the order store unchecked (negative quantities gave negative totals) — every action checks each value it receives before storing it, and a test tries bad values
- 2026-12-04 — ASSUMED: quantities must be a real whole number (int) of 1 or more; `2.0`, the text `"2"` and True/False are refused too, and one bad line refuses the whole order (nothing is half-placed); refusal wording "Please choose how many you want: a whole number, 1 or more." — owner away, sensible default, easy to reword
- 2026-12-04 — ASSUMED: orders already placed with bad quantities (e.g. yesterday's -2 rolls) are left as they are — orders live in memory only, and changing stored orders is the owner's call
- 2026-12-04 — ASSUMED: "Please ask at the counter." is added only to the order summary's own refusal ("We could not find that order."); the shared "Please sign in first." and other actions' messages are unchanged — owner away, sensible default
- 2026-12-04 — Order summary date format is `2026. 03. 03.` (owner's correction; replaces the earlier ASSUMED `2026-03-03`) — the order list and invoice keep their current format until the owner says otherwise
- 2026-12-04 — Added CI (`.github/workflows/tests.yml`) running the proof command on every push — first load-bearing change; owner pre-approved yeses while away
- 2026-12-04 — ASSUMED: `order_summary` behaves like `invoice` — only the customer who placed the order sees it (staff get "We could not find that order." too); an unknown or someone else's order gives the same message, so nobody can tell whether an order exists — owner away, sensible default
- 2026-12-04 — ASSUMED: summary text is one line, `Order 3, placed on 2026-03-03: 2 x bread, 1 x roll. Total: 1842 Ft` — date written like in the order list, total with 27% VAT — owner away, easy to reword
- 2026-12-04 — Added the order summary story to Phase 2 — owner asked for it

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
