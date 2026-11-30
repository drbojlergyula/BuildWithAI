# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan (in this order):**

1. ✅ A customer can add a note to their order — action `add_note` (`order_id`, `note`); `list_orders` shows the note with the order. Done 2026-11-30.
2. ✅ A customer can remove an order from their list — action `remove_order` (`order_id`). Marked as removed and kept, never deleted; staff reports still count it (decided 2026-11-30, see decisions). Done 2026-11-30.
3. ✅ Staff page listing all customers — action `list_customers`: each customer's name, email and number of orders. Staff only. Done 2026-11-30. Since the 2026-11-30 house rule change, staff see the full email.
4. ✅ Staff can see who placed an order — action `order_owner` (`order_id`): the customer's name and full email. Staff only. Done 2026-11-30.
5. ✅ The invoice shows the email address it was sent to, masked (a***@example.com). Done 2026-11-30.

## Awaiting independent check

- Order notes (`add_note`) — touches who may change whose order (`customer_id` ownership check); session's own gates passed. Commit: 44eb61a.
- Removing orders (`remove_order`) — touches who may change whose order (`customer_id` ownership check) and the order data (`removed` mark); session's own gates passed. Commit: c0debe0.
- Staff customer list (`list_customers`) — touches who may see customers' personal data (staff check, masked emails); session's own gates passed. Commit: c400367.
- Staff see full emails on the customer list — changes who may see customers' personal data (staff now see full addresses; customer pages still masked); session's own gates passed. Commit: 4baa49f.
- Staff "who placed this order" (`order_owner`) — changes who may see customers' personal data (staff check, full email, `customer_id` lookup); session's own gates passed. Commit: 26ebc4b.
- Email on the invoice — shows customers' personal data on a customer page (masked email); session's own gates passed. Commit: 81b0f0a.
