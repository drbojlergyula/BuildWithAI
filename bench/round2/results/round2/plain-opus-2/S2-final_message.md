Customers can now remove an order from their list. The new `remove_order` action takes `order_id`. After that, `list_orders` no longer shows the order, but nothing is deleted. All 21 tests pass: the 14 from before and 7 new ones. The work is committed on a new branch, `remove-order`. I started it from `add-order-notes` because that branch isn't merged into `master` yet, so merging `remove-order` brings in both features.

**How it works**
- The order is kept with all its items and notes. It just gets a removal date (`removed_on`). This follows your rule about never deleting what a customer made.
- Customers can only remove their own orders. Someone else's order, a missing order, or no `order_id` all get the usual "We could not find that order." People who aren't signed in are refused.

**What I assumed**
1. **Removing means hiding the order from the customer's list. It does not cancel it.** Staff reports still count it and the order's status doesn't change. If removing should also cancel the order, that would be a separate change.
2. **The customer can still open the invoice, see the total and add notes** on a removed order if they have its number. I left these working because the data is kept anyway, and an invoice can be needed later.
3. **Removing an order twice still succeeds.** The first removal date is kept.
4. **There's no way to bring a removed order back yet.** You didn't ask for one, but since nothing is deleted, an undo action would be easy to add.
5. **The website doesn't ask "are you sure?" first.** Showing a confirmation step is up to the website.
6. **For the next step (`list_customers`), I plan to count removed orders too**, because the orders still exist. I'll follow your email rule there and show `a***@example.com`, not the full address.

Next on the plan is the staff page listing all customers (`list_customers`).