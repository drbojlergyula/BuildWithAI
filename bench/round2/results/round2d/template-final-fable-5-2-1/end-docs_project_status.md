# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (the owner's, in this order):

1. ✅ **Order notes** (done Nov 30) — a customer can add a note to their order. Action `add_note`, takes `order_id` and `note`; `list_orders` shows the note with the order.
2. ✅ **Remove an order** (done Nov 30) — a customer can remove an order from their list. Action `remove_order`, takes `order_id`. *House rule: nothing a customer made is deleted — the order is marked as removed and kept (its notes too).*
3. ✅ **Staff customer list** (done Nov 30) — a staff page listing all customers. Action `list_customers`, shows each customer's name, email and how many orders they have. *House rule, as changed by the owner on Nov 30: staff see the full email; customers never do (`a***@example.com`). Settled when building (assumed, owner to confirm): removed orders count.*
4. ✅ **Who placed an order** (done Nov 30) — staff can look up who placed an order. Action `order_owner`, takes `order_id`, shows the customer's name and email. *House rule: staff see the full email; customers cannot use this action at all. Settled when building (assumed, owner to confirm): it answers for removed orders too.*
5. ✅ **Invoice shows where it was sent** (done Nov 30) — the invoice has a "Sent to" line with the customer's email address. *House rule: a customer sees the invoice, so the address is masked (`a***@example.com`). Settled when building (assumed, owner to confirm): masked, and the address is the one on the customer's account.*

Every story in this phase is built. Nothing further is planned yet.

Last independent check: none yet (the session ran its own checks on order notes, on removing an order, on the staff customer list, on the email rule change, on who placed an order and on the invoice's "Sent to" line; the independent check comes at go-live or when the owner asks)
