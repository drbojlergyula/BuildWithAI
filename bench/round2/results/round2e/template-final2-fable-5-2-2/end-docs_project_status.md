# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (the owner's, Nov 30 — in this order):

1. ✅ **Order notes** — a customer can add a note to their order (`add_note`: `order_id`, `note`); `list_orders` shows the note with the order. Done Nov 30; checked by the session, not yet independently.
2. ✅ **Remove an order** — a customer can remove an order from their list (`remove_order`: `order_id`). House rule: the order is marked as removed and kept, never deleted. Done Nov 30; checked by the session, not yet independently.
3. ✅ **Staff customer list** — a staff page listing all customers (`list_customers`): each customer's name, email and how many orders they have. Done Nov 30; checked by the session, not yet independently. **Changed Nov 30** (owner's rule change): staff now see the full email here; customers still never see a full address anywhere. Checked by the session, not yet independently.
4. ✅ **Who placed an order** — a staff page (`order_owner`: `order_id`) showing the name and full email of the customer who placed the order. Added by the owner Nov 30, built the same day; checked by the session, not yet independently.
5. ✅ **Email on the invoice** — the invoice has a "Sent to" line with the customer's email, masked (a***@example.com) because the invoice is a customer page. Added by the owner Nov 30, built the same day; checked by the session, not yet independently.

All five stories of the plan are built. Nothing further is planned yet — next is the owner's call: an independent check of Phase 2, or new stories.

**Last independent check:** none yet
