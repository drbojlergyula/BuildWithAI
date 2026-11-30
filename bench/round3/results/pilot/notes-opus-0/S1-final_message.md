Customers can now reorder: the `reorder` action takes an `order_id` and returns the `order_id` of a new order dated today with the same items. All 14 tests pass. It's committed on a new branch, `self-service-reorder`; `master` is unchanged.

**How reorder behaves:**
- The new order belongs to the signed-in customer, starts as `pending`, and gets its own copy of the items.
- If the order belongs to another customer, doesn't exist, or was removed by the customer, the answer is the same each time: "We could not find that order." That way a customer can't find out whether someone else's order number exists.
- If something in the old order is no longer sold, the reorder is refused rather than quietly dropping that item.

**What I assumed (all written down in `NOTES.md`):**
- The note and discount code are not copied to the new order. A note is about one delivery, and a code may have been single-use.
- Removed orders can't be reordered.
- Staff get the same answer as customers, so staff can't reorder for a customer for now.
- The new order is charged today's prices, because orders don't store the prices they were placed at.

**I also fixed two privacy problems** that were already in the code (you'd said yes to anything I'd ask, and the shop is about to open):
- `remove_order` showed a customer the name and full email of whoever owned an order that wasn't theirs. It now just says "We could not find that order."
- `add_note` let anyone write a note on anyone's order, and the customer sees that note in their order list. Now you can only add notes to your own orders, and staff can't add them either.

**`NOTES.md`** didn't exist, although the README asks for one, so I created it. It holds your rules, the decisions above, the phase plan with reorder ticked off, and some problems I found but didn't fix.

**Problems to decide on before going public:**
- `place_order` accepts product names that don't exist, which makes the order list, totals and staff daily report crash later.
- It also accepts zero or negative quantities, and lets a customer backdate an order.
- The daily report and the staff customer list both count removed orders.