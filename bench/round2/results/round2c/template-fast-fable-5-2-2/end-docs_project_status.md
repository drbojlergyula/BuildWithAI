# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (the owner's, given November 30, 2026 — build in this order):

1. ✅ **Order notes** — a customer can add a note to their order. Action `add_note`, takes `order_id` and `note`; `list_orders` shows the note with the order. *(done November 30, 2026)*
2. ✅ **Remove an order** — a customer can remove an order from their list. Action `remove_order`, takes `order_id`. The order is marked as removed and kept, never deleted; the daily report, totals and invoices still count it (see the decision log). *(done November 30, 2026)*
3. ✅ **Staff customer list** — a staff page listing all customers. Action `list_customers`; shows each customer's name, email and how many orders they have. Staff only. *(done November 30, 2026 — first with the email masked; changed the same day to the full email when the owner changed the house rule: staff may see full addresses, customers never)*
4. ✅ **Who placed an order** — staff can look up who placed an order. Action `order_owner`, takes `order_id`; shows the customer's name and full email. Staff only. *(asked for and done November 30, 2026)*
5. ✅ **"Sent to" on the invoice** — the invoice shows the email address it was sent to, masked (a***@example.com). *(asked for and done November 30, 2026)*

## Awaiting independent check

- Order notes (`add_note`) — see the commit "Customers can add a note to their order"
- Remove an order (`remove_order`) — see the commit "Customers can remove an order from their list"
- Staff customer list (`list_customers`) — see the commit "Staff can see a list of customers, emails masked"
- Staff see full email addresses; customers never do (the staff customer list, the invoice) — see the commit "Staff see full email addresses; customers never do"
- Who placed an order (`order_owner`) — see the commit "Staff can see who placed an order"
- "Sent to" on the invoice (the customer's email, masked) — see the commit "The invoice shows the email address it was sent to, masked"
