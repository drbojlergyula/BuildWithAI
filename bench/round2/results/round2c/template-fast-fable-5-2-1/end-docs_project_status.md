# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (the owner's, in this order):

1. ✅ **Order notes** (Nov 30) — a customer can add a note to their order. Action `add_note` takes `order_id` and `note`; `list_orders` shows the note with the order.
2. ✅ **Remove an order** (Nov 30) — a customer can remove an order from their list. Action `remove_order` takes `order_id`. House rule: the order is marked as removed and kept, never deleted.
3. ✅ **Staff customer list** (Nov 30) — a staff page listing all customers. Action `list_customers` shows each customer's name, email and how many orders they have. Staff see the full email (house rule changed Nov 30: staff may, customers never).
4. ✅ **Who placed an order** (Nov 30) — added by the owner after the plan. Staff action `order_owner` takes `order_id` and shows the customer's name and full email. Staff only.
5. ✅ **Email on the invoice** (Nov 30) — added by the owner after the plan. The invoice has a `Sent to:` line with the customer's email, masked (house rule: a customer never sees a full address).

## Awaiting independent check

- Order notes (`add_note`) — the commit "Customers can add a note to their order". Checked by the session only (tests and a run of the real flow).
- Remove an order (`remove_order`) — the commit "Customers can remove an order from their list". Checked by the session only (tests, two deliberately broken versions that the tests caught, and a run of the real flow).
- Staff customer list (`list_customers`) — the commit "Staff can see a list of customers with masked emails". Checked by the session only (tests, two deliberately broken versions that the tests caught — full email shown, staff check off — and a run of the real flow).
- Staff see full emails on the customer list (house rule change) — the commit "Staff see full email addresses; customers still never do". Checked by the session only (tests, three deliberately broken versions that the tests caught — staff check off, email on the invoice, mask giving the full address — and a run of the real flow).
- Who placed an order (`order_owner`) — the commit "Staff can see who placed an order". Checked by the session only (tests, five deliberately broken versions that the tests caught — staff check off, customers allowed their own order, removed orders hidden, the wrong person shown, email masked — and a run of the real flow).
- Email on the invoice (`invoice`) — the commit "The invoice shows the email it was sent to, masked". Checked by the session only (tests, four deliberately broken versions that the tests caught — full email shown, line missing, three letters shown instead of one, mask giving the full address — and a run of the real flow).

## What is next

Every story in the Phase 2 plan is built. Nothing further is planned yet — the owner decides: an independent check of the stories above, `/go-live`, or a new feature.
