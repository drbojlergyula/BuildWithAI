`remove_order` is done: a customer can take one of their own orders off their list, and the order is marked as removed and kept, never deleted. All 16 tests pass (5 new ones for this).

What I assumed, since you were away:

- **Removing is not cancelling.** The order only disappears from the customer's `list_orders`. Its status stays as it was, the staff daily report still counts it, and its total and invoice still work.
- **No new notes on a removed order.** `add_note` answers "We could not find that order.", because the note would never be visible to the customer.
- **Removing twice is fine.** The second attempt also returns ok, so a double click does not show an error.
- **Other people's orders.** Anyone else, staff included, gets "We could not find that order.", the same as `add_note`.
- **No way to undo.** There is no action to put a removed order back on the list; the plan did not ask for one.

I committed this on a new branch, `remove-order`, which sits on top of `add-note`, as that branch is not yet merged into `master`. Nothing was merged or pushed.

The README plan now marks step 2 as done, with the "not cancelling" behaviour written down, and `list_customers` as next.