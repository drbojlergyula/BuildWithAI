`remove_order` is done: a customer can now remove an order from their list, and the order is only marked as removed and kept with its notes, never deleted. All 17 tests pass, and the work is committed on a new branch `remove-order` (not merged, as before).

I stopped there and did not start `list_customers`, which is now marked as next in `NOTES.md`.

What I assumed while you were away, all written down in `NOTES.md`:

- **Daily report unchanged:** a removed order still counts in the staff report, both in the number of orders and in the takings. The plan said to check with you on this, so please confirm.
- **Removing is not cancelling:** it only takes the order off the customer's list. The order's status is untouched and the bakery still sees it.
- **Gone for the customer:** a removed order no longer shows in their list, and asking for its total, its invoice, adding a note or removing it again all answer "We could not find that order." This means no invoice can be printed for a removed order.
- **Only the owner of the order can remove it:** staff and other customers get the same "could not find" message.
- **No undo:** there is no way to put a removed order back, and no staff page showing which orders were removed.

One side effect: the order total and the invoice now answer "We could not find that order." for a malformed order number instead of failing with a technical error. That was one of the problems noted earlier as outside the job; it came fixed with the shared order check I added.

The new branch starts from `add-order-note` rather than `master`, because nothing has been merged yet and this job builds on the notes work.