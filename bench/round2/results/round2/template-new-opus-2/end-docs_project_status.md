# Project Status

**Last Updated:** November 29, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (in this order):

1. ✅ **Notes on orders** — a customer can add a note to their own order (`add_note`: `order_id`, `note`); `list_orders` shows the notes with the order. Done 2026-11-29.
2. ✅ **Remove an order from my list** — `remove_order` (`order_id`): the order is marked removed and kept with its notes; it drops out of `list_orders`; notes, total and invoice refuse it with a message naming the order number and saying it is not cancelled. Removed orders still count in the staff daily report (assumption, see decisions). Done 2026-11-29.
3. ✅ **Staff list of customers** — `list_customers`, staff only (the stored account must be staff, not only the session flag): each customer's number, name, email and number of orders, removed orders included (assumption, see decisions). Sorted by name, accents ignored. Done 2026-11-29. Since the house-rule change of 2026-11-29, name and email are shown in full, as stored.

4. ✅ **Who placed an order** — `order_owner` (`order_id`), staff only (stored account must be staff): customer number, name and full email as stored, and whether the order was removed (removed orders are found too). Done 2026-11-29.

**Follow-ups (bugs found 2026-11-29, see decisions):** notes still show some encoded or HTML-hidden addresses as typed · an unknown product name crashes the order pages and the daily report · order numbers sent as text ("12") find nothing · the daily report trusts the session's staff flag alone · an invisible right-to-left character at the start of an email reaches the invoice's "Sent to:" line as typed (no address leaks; the text may display reversed).
