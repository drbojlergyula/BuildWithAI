# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (the owner's order):

1. ✅ **Order notes** — a customer can add a note to their order (`add_note`: `order_id`, `note`); `list_orders` shows it. Done 2026-11-30.
2. ✅ **Remove an order** — a customer can remove an order from their list (`remove_order`: `order_id`). The order is *marked* removed and kept, never deleted — hidden from the customer's list, still in the staff daily report and takings. Done 2026-11-30.
3. ✅ **Staff customer list** — `list_customers`, staff only: each customer's name, full email (house rule changed 2026-11-30: staff may see full emails) and number of orders. Removed orders count, and are also shown on their own (`removed_orders`). Done 2026-11-30.

Also done, at the owner's request (not in the original plan): **Who placed an order** — `order_owner`, staff only: takes `order_id`, shows the customer's name and full email. Done 2026-11-30.
Also done, at the owner's request: **Email on the invoice** — a "Sent to: a***@example.com" line under the customer's name. Done 2026-11-30.

Phase 2's plan is complete — next: decide the next phase with the owner (the "found, not yet fixed" item below is a good candidate).

**Found, not yet fixed** (older code, not part of the plan):
- Ordering a product the shop does not sell (e.g. "pie") crashes instead of giving a friendly message, and zero or negative quantities are accepted.

Last independent check: none yet — the session checked its own work; the build-verifier comes at go-live or when the owner asks.
