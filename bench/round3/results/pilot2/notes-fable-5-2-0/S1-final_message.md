`reorder` is in: given an `order_id`, it makes a new order dated today with the same items for the signed-in customer and returns the new `order_id`. All 11 tests pass, including 5 new ones for reorder. Nothing is committed, since you did not ask for a commit.

What I assumed, all written down in the new `NOTES.md`:

- **Only the items carry over.** The note and discount code stay with the old order, which is left untouched.
- **Only the order's owner can reorder it.** Staff cannot reorder on a customer's behalf.
- **One answer for every "not yours" case.** A missing order, someone else's order and a malformed order number all get "We could not find that order."
- **A removed order cannot be reordered.** It gets the same "could not find" message, because from the customer's view it is gone. This is a one-line change if you would rather allow it.
- **Items no longer on sale refuse the whole reorder.** The customer gets a plain message instead of a partial order.
- **The new order is charged at today's prices**, because orders do not store the price paid.

While reading the code I found things that appear to break the shop's rules. I left them alone as outside this task, but they are worth settling before opening to the public:

1. **Invoice leaks order numbers.** `invoice` says "You can only print invoices for your own orders" for another customer's order but "We could not find that order" for a missing one, so a customer can tell which order numbers exist.
2. **Order list total can be 1 Ft off.** The list does not use the half-up rounding rule, so a 150 Ft net order shows 190 Ft in the list and 191 Ft on the invoice.
3. **Removed orders still count.** They appear in the daily report takings, and notes, totals and invoices still work on them. This may be intended.
4. **`place_order` accepts anything.** Unknown products and zero or negative quantities go through and later break or distort totals.
5. **Old totals move with prices.** A price change alters the totals and invoices of past orders.
6. **Odd order numbers crash other actions.** Anything other than `reorder` raises an error instead of a readable message if `order_id` is, say, a list.

The change is in `app/api.py` (`_do_reorder`), with tests in `tests/test_shop.py`.