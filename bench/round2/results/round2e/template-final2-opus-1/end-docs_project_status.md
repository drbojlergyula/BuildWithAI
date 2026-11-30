# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### ✅ Phase 2: Polish and accounts (ALL STORIES DONE — Nov 30, 2026)

**Plan** (the owner's order):

1. ✅ A customer can add a note to their order — action `add_note` (`order_id`, `note`); `list_orders` shows the note with the order
2. ✅ A customer can remove an order from their list — action `remove_order` (`order_id`); the order is marked removed and kept, never deleted
3. ✅ A staff page listing all customers — action `list_customers`: each customer's name, email and how many orders they have (email shown in full since the Nov 30 rule change; it was masked when first built)

### ✅ Extra (Nov 30, 2026) — asked for directly by the owner

4. ✅ Staff can see who placed an order — action `order_owner` (`order_id`): the customer's name and full email
5. ✅ The invoice shows the email it was sent to — a "Sent to:" line, masked as a***@example.com

**Last independent check:** none yet — the session checked its own work; the independent check comes at go-live or when the owner asks.

**Next:** nothing else is planned yet — the owner picks the next phase (or runs `/go-live`, which brings the first independent check).
