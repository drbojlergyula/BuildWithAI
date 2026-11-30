# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — Pick-up reminder (assumed, owner away): only the customer who placed the order gets it — staff included get "We could not find that order.", same as summary and receipt; the date reads "2026. 03. 03." like the summary and receipt; refusals end with "Please ask at the counter."; text is one line — "Your order from 2026. 03. 03. is waiting for you at Corner Bakery. Total with VAT: 2223 Ft"; it does not check the order's status, since nothing in the shop changes a status yet (revisit when orders can be marked collected); the action only returns the text — sending it (email, SMS) would be an outside service and needs the owner's yes

- 2026-11-30 — Busiest day (assumed, owner away): counts every order ever placed, from every customer and in any status; on a tie the earliest day wins; with no orders it returns day = nothing, orders = 0 (not an error); "day" is written "2026-03-04" like the order list, since the "2026. 03. 03." format was set for the order summary only; non-staff get "This page is for staff only." like the daily report, with no "Please ask at the counter." ending

- 2026-11-30 — Receipt (assumed, owner away): only the customer who placed the order gets it — staff included get "We could not find that order.", same as invoice and summary; the date reads "2026. 03. 03." like the order summary; refusals end with "Please ask at the counter." like the order summary; text is "Corner Bakery", "Receipt for order N", "Date: …", one line per item ("2 x bread"), "Total with VAT: N Ft"; the shop name lives in one place (`SHOP_NAME` in `app/views.py`)

- 2026-11-30 — Order summary corrections (owner; details assumed while away): the new date format applies to the order summary only — the order list keeps "2026-03-03" until the owner says otherwise; "Please ask at the counter." is added to every summary refusal, including "Please sign in first."; other actions' messages are unchanged

- 2026-11-30 — Added a GitHub Actions workflow that runs `python3 -m unittest -q` on push — template offers CI on the first load-bearing change; owner pre-approved yeses while away (free on public repos; private repos use GitHub's free minutes)
- 2026-11-30 — Order summary (assumed, owner away): only the customer who placed the order can see it — staff included get "We could not find that order.", same as invoices; text is three lines — "Order N, placed on YYYY-MM-DD", items as "2 x bread, 1 x coffee", "Total with VAT: N Ft" — matching the order list and invoice wording

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
