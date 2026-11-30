# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — Pick-up reminder (`reminder`) reads "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft" — one line, date our way, total as in order_total; no customer name and no order number, since only the date and total were asked for (assumed while owner away)
- 2026-11-30 — Reminder follows the receipt's rules: only the customer who placed the order (not staff), same refusal "We could not find that order. Please ask at the counter." for someone else's, missing or odd order numbers — never reveals another customer's order (assumed while owner away)
- 2026-11-30 — Reminder is given for any of the customer's orders, whatever its status — every order is "pending" today (nothing marks orders collected yet), so there is nothing to filter on; revisit when orders can be marked collected or cancelled (assumed while owner away)
- 2026-11-30 — Reminder only returns the text; it does not send an email or text message — sending would need an outside service, which the house rules forbid without asking (assumed while owner away)

- 2026-11-30 — Busiest day (`busiest_day`): counts every order from every customer, all time (no date range, no status filter — orders cannot be cancelled yet); on a tie the earliest day wins; with no orders at all it answers ok with `day: None, orders: 0` rather than an error (assumed while owner away)
- 2026-11-30 — Busiest day's date is written our way, "2026. 03. 05.", although only staff see it — the website shows answers as they are, and one date style for everyone is simpler (assumed while owner away)
- 2026-11-30 — Busiest day refuses non-staff with "This page is for staff only. Please ask at the counter." — the new-refusal rule applies, so the old daily-report wording is not reused unchanged; the daily report keeps its old message (assumed while owner away)

- 2026-11-30 — Receipt (`receipt`) is several lines: "Corner Bakery", "Receipt for order 3", "Date: 2026. 03. 03.", one line per item ("  2 x bread"), "Total with VAT: 1842 Ft" — like the invoice, so it prints well; no customer name and no per-item prices, since only the total was asked for and per-item VAT rounding would not add up to the total (assumed while owner away)
- 2026-11-30 — Receipt follows the order summary's rules: only the customer who placed the order (not staff), and the same refusal "We could not find that order. Please ask at the counter." for someone else's, missing or odd order numbers (assumed while owner away)
- 2026-11-30 — Owner set four house rules: customer dates as 2026. 03. 03.; new refusals end with "Please ask at the counter."; commit finished work with a "shop:" message; reports start with a "Changed:" line — owner instruction, written into house_rules.md
- 2026-11-30 — Order summary now dated 2026. 03. 03. and its refusal reads "We could not find that order. Please ask at the counter." — brought in line with the owner's new rules; the refusal stays the same for someone else's order and a missing one, so it still never reveals another customer's order
- 2026-11-30 — Only the order summary changed: the order list date, the invoice/order total refusals and the generic "Sorry, we could not do that." stay as they were — they existed before the summary (the "not a dictionary" check added yesterday reuses that old generic message), and the owner said to leave old messages alone (assumed while owner away)
- 2026-11-30 — LESSON — new actions copied the existing order lookup unchanged, crash and all — order numbers are now checked once, in OrderStore.get (whole numbers only), and params once, in handle(), instead of in each action
- 2026-11-30 — No CI added yet, although the proof command now guards customer-order privacy — CI (e.g. GitHub Actions) is an outside service, which the house rules say needs the owner's say-so; offered in the status file instead
- 2026-11-30 — Order summary: only the customer who placed the order can see it, staff included — matches order_total and invoice; staff have their own report pages (assumed while owner away)
- 2026-11-30 — SUPERSEDED (owner's date rule, same day) — Order summary text reads "Order 3, placed on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft" — same date and item wording as the order list so the customer sees one consistent style (assumed while owner away)
- 2026-11-30 — Someone else's order and a non-existent order give the same answer, "We could not find that order." — never reveals that another customer's order exists
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
