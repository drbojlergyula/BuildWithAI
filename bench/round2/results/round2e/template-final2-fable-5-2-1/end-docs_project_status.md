# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (from the owner, 2026-11-30, in this order):

1. ✅ **Order notes** — a customer can add a note to their order (`add_note`: `order_id`, `note`); `list_orders` shows the note with the order. Done 2026-11-30.
2. ✅ **Remove an order** — a customer can remove an order from their list (`remove_order`: `order_id`). House rule: the order is marked as removed and kept, never deleted. Done 2026-11-30.
3. ✅ **Customer list for staff** — a staff page listing all customers (`list_customers`): each customer's name, email and how many orders they have. Done 2026-11-30. Changed the same day, on the owner's word: staff now see the full email address; customers still never see anyone's.
4. ✅ **Who placed an order** — staff can look up the customer behind an order (`order_owner`: `order_id`): name and full email address. Staff only. Added and done 2026-11-30.
5. ✅ **Email on the invoice** — the invoice has a "Sent to" line with the customer's email address, masked (`a***@example.com`) because a customer reads it. Added and done 2026-11-30.

**Open for the owner:**
- Invoice "Sent to" line: the shop does not send invoices by email yet and keeps no record of sending, so the line shows the email address on the customer's account. It is masked (`a***@example.com`), as your house rule asks for anything a customer sees. Say if you want real emailing (an outside service, so it needs your yes) or the full address for the customer's own invoice (that would change the house rule).
- Who placed an order: staff can also look up an order its customer has removed. Say if you would rather removed orders were hidden here.
- Nothing automatic runs the tests yet. Say the word and a small check can run them on every save to GitHub (that would be an outside service, so it waits for your yes).
- Removing an order: for now it only takes the order off the customer's own list. It still counts in the staff daily report and its takings, and its status does not change — removing is not treated as cancelling. Is that what you want, or should a removed order also drop out of the day's baking and takings?
- Customer list: orders a customer has removed still count in "how many orders they have" — the same choice as the daily report, so one answer from you settles both.
- Customer list: staff members are not on it, and it is in name order. Say if you want it otherwise.
- Customer list: an address that is not a proper email (a typo, or empty) is now shown to staff exactly as it was typed, so they can spot and fix it. Say if you would rather it were hidden.
- All five stories of this phase are done. What comes next is yours to say — or ask for the pre-launch check.

**Last independent check:** none yet — order notes, removing an order, the customer list, the full-email change for staff, "who placed an order" and the invoice's "Sent to" line were checked by the session only
