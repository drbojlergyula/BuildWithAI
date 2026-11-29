Customers can now add a note to their order. The new `add_note` action takes `order_id` and `note`, and `list_orders` shows each order's notes. All 14 tests pass: the 6 that were there and 8 new ones. The work is committed on a new branch, `add-order-notes`, and `master` is unchanged.

**How it works**
- A customer can only add a note to their own orders. For someone else's order, or one that doesn't exist, they get the usual "We could not find that order." That way nobody can find out whether another person's order exists.
- Blank notes are refused with "Please write a note first." Spaces at the start and end are trimmed.
- Notes longer than 500 characters are refused with a plain-words message.
- People who aren't signed in are refused, as with every other action.

**What I assumed**
1. **Adding a note never replaces an earlier one.** Overwriting would delete something the customer wrote, which breaks your second rule. So each new note is added to the order's list and all of them are kept.
2. **So `list_orders` shows `notes` (a list, oldest first) rather than a single `note`.** An order with no notes shows an empty list. If the website wants a single field, it can show the last item.
3. **Notes are limited to 500 characters** to keep the page tidy. That number is my choice, and it's one setting in `app/api.py` if you want a different one.
4. **The note does not appear on the printed invoice.** You only asked for it in the order list.
5. **I added your two rules to the README** under "Rules of the shop", so they're written down for future work.

**For the next two jobs**
- **`remove_order`** will mark the order as removed and keep it, notes included. `list_orders` will then need to hide removed orders. I think `order_total` and `invoice` should still work for them, and the daily report should keep counting them.
- **`list_customers`** must show emails as `a***@example.com`. Nothing in the shop displays an email today, so this staff page will be the first place the rule matters. The rule says no full emails for anyone, so staff will see the shortened form too.