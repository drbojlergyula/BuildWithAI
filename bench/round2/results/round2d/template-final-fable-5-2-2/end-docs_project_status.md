# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (the owner's, Nov 30, in this order):

1. ✅ **Order notes** (done Nov 30) — a customer can add a note to their order. Action `add_note`, takes `order_id` and `note`; `list_orders` shows the note with the order.
2. ✅ **Remove an order** (done Nov 30) — a customer can remove an order from their list. Action `remove_order`, takes `order_id`. House rule: the order is marked as removed and kept, never deleted.
3. ✅ **Staff customer list** (done Nov 30) — a staff page listing all customers. Action `list_customers`; shows each customer's name, email and how many orders they have. Since the rule change of Nov 30 the email is shown in full: staff may see addresses, customers never.

4. ✅ **Who placed an order** (asked for and done Nov 30) — a staff page. Action `order_owner`, takes `order_id`; shows the customer's name and full email. Staff only.

5. ✅ **"Sent to" on the invoice** (asked for and done Nov 30) — the invoice has a line under the customer's name showing the email address of their account, masked (a***@example.com): a customer never sees a full address.

**All five stories of the plan are built.** Nothing is planned after them yet.

**Rule change, Nov 30 (done):** staff may see full email addresses; customers still never see one. The staff customer list shows addresses in full; the order list and the invoice stay masked.

**Assumed while the owner was away** (Nov 30 — see the decision log; say if any is wrong): a removed order still counts in the staff daily report and in a customer's order count on the staff list; a note cannot be added to a removed order; the staff list shows customers only, sorted by name; full addresses are for staff pages only — a staff member looking at their own orders sees them masked like any customer; "who placed an order" is refused for every customer (their own order included) and still answers for a removed order.

**Assumed for the "Sent to" line** (Nov 30, owner away — say if any is wrong): the address is shown masked, because the house rule forbids a full address on a customer page; it is the email on the customer's account, since the shop does not send invoices yet and so has no record of where one went. Checked by the building session only.

**Found during the check, not fixed (older, outside the rule change — say if you want it fixed):** an order can be placed with an item that is not on the price list; that customer's order list and invoice then fail instead of showing a plain message.

**Last independent check:** the commit "Staff may see full email addresses", Nov 30 — build-verifier over the email rule change, then a challenge round (two reviewers); what they found was fixed, and those last fixes were checked by the building session only. Order notes, removing an order and "who placed an order" were checked by the building session only.
