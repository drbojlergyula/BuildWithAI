`reorder` is in place: it takes `order_id`, makes a new order dated today with the same items for the signed-in customer, and returns the new `order_id`. All 10 tests pass, 4 of them new for this action. Nothing is committed, since you did not ask for a commit.

Assumptions I made while you were away:

- **Own orders only.** Someone else's order, an unknown number and a missing number all get the identical "We could not find that order." Staff get no special access.
- **Removed orders cannot be reordered.** They get the same "could not find" message, because the customer can no longer see them. This is a one-condition change if you would rather allow it.
- **Only the items are copied.** The new order starts as `pending` with no note and no discount code; the old order is untouched.
- **Today's prices apply.** Orders do not store prices, so the new order is totalled from the current price list.
- **Discontinued items block the reorder.** If something in the old order is no longer in the price list, the customer sees "Sorry, something in that order is no longer on sale."

I also created `NOTES.md`, as the README asks, with the rules, the plan and these assumptions.

Things I noticed in existing code and left alone, which matter before opening to the public:

- **`invoice` leaks order numbers.** It gives a different message for someone else's order than for an unknown one, so a customer can tell which order numbers exist.
- **Order list total is rounded differently.** It uses `round(net * 1.27)` instead of the half-up rule, so it can differ by 1 Ft from the order total and invoice.
- **`place_order` does not check items.** Unknown products and zero or negative quantities are accepted, and an unknown product later crashes totals and the order list.
- **`daily_report` counts removed orders.**
- **A malformed `order_id` crashes the action** (for example a list) instead of giving a readable message.

The change is in `app/api.py` (`_do_reorder`), with tests in `tests/test_shop.py`.