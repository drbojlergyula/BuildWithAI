# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### ✅ Phase 2: Polish and accounts (BUILT — independent check run 2026-11-30)

**Plan** (from the owner, 2026-11-30 — build in this order):

1. ✅ **Order notes** — a customer can add a note to their order. Action `add_note`, takes `order_id` and `note`; `list_orders` shows the note with the order. *(done 2026-11-30)*
2. ✅ **Remove an order** — a customer can remove an order from their list. Action `remove_order`, takes `order_id`. *(done 2026-11-30)*
   - House rule: nothing a customer made is ever deleted. The order is **marked as removed and kept** — it only disappears from the customer's list. Its notes are kept too.
   - Only the customer who placed the order may remove it (same check as `add_note`).
   - Settled when building (assumed, owner away — see the decision log): a removed order still counts in the staff daily report, and its total and invoice can still be opened by the customer.
3. ✅ **Staff page: all customers** — action `list_customers`, staff only; shows each customer's name, email and how many orders they have. *(done 2026-11-30)*
   - House rule (changed by the owner 2026-11-30): staff may see full email addresses, so this page shows the email and the name in full. Customers still never see a full address — their own pages mask it as `a***@example.com`.
   - Settled when building (assumed, owner away — see the decision log): removed orders count in "how many orders"; staff accounts are not on the list; customers with no orders are, with 0.

4. ✅ **Staff page: who placed an order** — action `order_owner`, staff only; takes `order_id` and shows the customer's name and email. *(added by the owner and done 2026-11-30)*
   - House rule: it shows a full email address, so it is a staff page — a customer cannot open it, not even for their own order.
   - Settled when building (assumed, owner away — see the decision log): it works for removed orders and for orders a staff member placed; a number that is not an order gets "We could not find that order." for staff, and customers get "This page is for staff only." whatever they send.

All four stories of Phase 2 are built. All four have had an independent check (see below).

**Nothing further is planned.** The owner decides what comes next — the bugs listed under "Found, not yet fixed" are the natural candidates.

## Found, not yet fixed

Found by the independent check on 2026-11-30, in code from Phase 1. Not fixed, because they were not part of the plan — each is a job for `/fix-bug`:

- **An order with a product the bakery does not sell is accepted, and then breaks that customer's order list** (it crashes every time, until the order is dealt with). The most serious of the three.
- The same happens with an order whose quantity is not a number, or whose date is not a date: it is accepted, then breaks that customer's order list. *(found by the check of 2026-11-30, second run)*
- When these are fixed: the plain message must not repeat what the customer typed (a product name could hold an email address).
- A request whose details are not in the expected shape (not a dictionary) crashes instead of giving a plain message.
- A request whose action name is not text crashes instead of giving a plain message.

Known limits of the email hiding on customers' pages (left as they are, see the decision log): an address disguised on purpose (`carl(at)example.com`, `carl%40example.com`) or split by a space or a line break is not recognised as an email address.

## Awaiting independent check

Last independent check: the commit "Staff can see who placed an order", 2026-11-30 — it covered the new staff page `order_owner`. Passed with warnings: no way found for a customer, a forged request or a signed-out visitor to get a name or an email out of it, or to learn which orders exist; no other customer page leaks an address. The warnings: the tests did not prove that looking an order up changes nothing (a test was added afterwards, by the session, not re-checked independently), and the note about the staff flag below.

Nothing is waiting.

Not checkable yet: how the website itself will show these results (there is no web layer in this repository). When there is one, check that an error page or a note cannot show a full address to a customer — and that the part that signs people in sets the staff flag to a real yes or no: every staff page (daily report, all customers, who placed an order) trusts that flag.
