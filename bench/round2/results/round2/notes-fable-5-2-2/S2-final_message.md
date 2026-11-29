`remove_order` is done: a customer can now remove an order from their list, and the order is marked as removed and kept, with its items, status and notes. All 21 tests pass (14 from before, 7 new).

The work is committed on a new branch, `remove-order`, which starts from `add-order-note`. Nothing is merged into `master` and nothing is pushed.

What I assumed while you were away (all written in `NOTES.md`):

- **Removing is not cancelling.** It only hides the order from the customer's list. The status does not change, so a pending order that is removed is still one the bakery has to make. Please check this is what you want.
- **The shop still counts it.** A removed order still appears in the staff daily report and takings, and the customer can still get its total and invoice by order number.
- **No notes on a removed order.** Trying to add one gives "We could not find that order."
- **Only the owner can remove it.** Anyone else (staff included), a missing order, or an already removed one gets the same "We could not find that order."
- **No way to put an order back.** It was not asked for; the data is all kept, so it can be added later.

One small change beyond the job: `add_note` and `remove_order` now share one check for "is this the customer's own order", and it no longer accepts `True` as order number 1.

I stopped after this one job, as the notes say one per session. Next on the plan is `list_customers`; one question for it is whether removed orders should count in each customer's number of orders.