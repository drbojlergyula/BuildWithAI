I've added the `reorder` action. It takes an `order_id`, makes a new order dated today with the same items, and returns the new `order_id`. I added 5 tests for it, and all 11 tests pass. It's committed on a new branch, `reorder`; nothing is merged into `master`.

**How it works** (in `app/api.py`):
- The new order belongs to the same customer, has a copy of the old items, and starts as pending. The old order doesn't change.
- If the order belongs to someone else, doesn't exist, or the customer removed it, they get the same message: "We could not find that order." So nobody can find out whether another customer's order number exists.

**What I assumed** (all written in `NOTES.md`):
- **Note and discount code aren't copied.** A note like "for Saturday" belongs to the old order, and a discount code might only be meant for one use.
- **Removed orders can't be reordered.** The customer no longer sees them in their list.
- **If something in the old order is no longer sold**, the whole reorder is refused with a plain message, rather than quietly leaving items out. This can't happen with today's price list; it covers the menu changing later.
- **Staff can only reorder their own orders.** Ordering on behalf of a customer isn't part of this.

**New file `NOTES.md`:** the README asks for one. It holds the shop's rules, the plan with step 1 ticked off, the decisions above, and the problems below.

**Problems in the existing code that I didn't fix**, since they're outside this task:
1. **The invoice action breaks the privacy rule.** Asking for another customer's order gives a different message than asking for one that doesn't exist, so a customer can tell which order numbers are real.
2. **The order list can show a total 1 Ft different from the invoice.** It rounds the VAT a different way.
3. **Placing an order doesn't check the products or quantities.** An unknown product makes the total calculation crash, and zero or negative quantities are accepted.
4. **The staff customer list and daily report count removed orders.** That may be intended; it's worth confirming.

The first one matters most before the site opens to the public. I'd fix it next, before `change_email`.