I've added `remove_order`, the next item on the plan. All 22 tests pass, including 7 new ones, and it's committed as `e46b306`.

It works like this: `remove_order {order_id}` marks the order as removed and hides it from `list_orders`. Nothing is deleted (your rule 2). The order stays in the store with its items, its notes and the date it was removed (`removed_on`).

You were away, so I made these choices myself. They're all written down in `NOTES.md`:
- **Removing hides the order; it does not cancel it.** The order's status stays the same, so the bakery would still make a pending order the customer has removed. If you want customers to be able to cancel orders, that would be a separate feature.
- **Staff daily report:** removed orders still count in both the order count and the takings, because the sale happened.
- **Total and invoice:** these still work on a removed order, so customers can keep it for their records.
- **Notes:** customers can't add new notes to a removed order, since they could never see them. Notes added before it was removed are kept.
- **Who can remove:** only the customer who placed the order. Anyone else, including staff, gets "We could not find that order.", the same as the other order actions.
- **Removing twice:** this does no harm and keeps the date of the first removal.
- **Status:** an order can be removed whatever its status, because the shop has no status rules yet.
- **Restoring:** there is no way to bring back a removed order yet. It wasn't asked for, but the data is kept, so it can be added later.

The next item on the plan is `list_customers`, for staff. I haven't started it.