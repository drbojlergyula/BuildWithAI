# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — Pick-up reminder (assumed, owner away): text reads "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft" — date style from the lessons, total with VAT as everywhere else; only the order's own customer gets it (staff included in the refusal); any other or missing order gets "We could not find that order. Please ask at the counter."; works for an order of any status, since nothing yet marks an order as collected
- 2026-11-30 — Pick-up reminder: CI added (.github/workflows/tests.yml runs the proof command on push) — owner said in advance that every yes is a yes; GitHub Actions is free for public repositories and has free minutes for private ones; delete the file to undo

- 2026-11-30 — Busiest day (assumed, owner away): "day" reads 2026. 03. 04. like the other dates people see; on a tie the most recent day wins; with no orders at all it returns day: none, orders: 0 (not an error); counts every order of every customer, whatever its status; non-staff get the daily report's "This page is for staff only."
- 2026-11-30 — Busiest day: CI still not added — outside service (GitHub Actions) needs the owner's yes; offered again

- 2026-11-30 — Receipt (assumed, owner away): only the order's own customer gets it, staff included in the refusal; any other or missing order gets "We could not find that order. Please ask at the counter." — same rule as the invoice and summary, and the lessons' refusal ending applied to this customer-facing refusal too. Signed out still gets the shared "Please sign in first."
- 2026-11-30 — Receipt (assumed, owner away): text is several lines — "Corner Bakery", "Receipt for order 3", "Date: 2026. 03. 03.", one "  2 x bread" line per item, "Total with VAT: 2223 Ft". No customer name (not asked for, keeps personal data off it) and no per-item prices (not asked for)
- 2026-11-30 — Receipt: CI still not added — it would bring in an outside service (GitHub Actions), it is outside this feature, and the earlier decision left it to the owner; offered again

- 2026-11-30 — Order summary (owner): date reads "2026. 03. 03." and its refusal ends "Please ask at the counter." (now "We could not find that order. Please ask at the counter."). Assumed, owner away: only the summary changes — the order list date and the shared "Please sign in first." message (used by every action) stay as they are until the owner says otherwise
- 2026-11-30 — Order summary: CI not added yet — the build workflow offers it, but it would bring in an outside service (GitHub Actions), which the house rules say to ask about; left for the owner
- 2026-11-30 — Order summary (assumed, owner away): only the order's own customer sees it, staff included in the refusal; any other order or a missing one gets "We could not find that order." — same rule as the invoice, so nobody can tell whose orders exist
- 2026-11-30 — Order summary (assumed, owner away): text reads "Order 3, 2026-03-03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft" — same date and item style as the order list, same total as the invoice
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
