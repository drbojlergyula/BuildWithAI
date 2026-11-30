The staff page for one customer's orders (`customer_orders`) is built, independently checked and committed on a new branch `customer_orders`. All 40 tests pass, run by me and by the verifier; there is still no automatic test runner.

Staff send `account_id` and get back the customer's `name`, full `email` and `orders`. Each order has `id`, `date`, `items`, `total` (with VAT, rounded half up), `status` and `note`.

One thing you will hit when wiring this up: the staff customer list does not give out the customer's number yet, so the website has no way to know which `account_id` to ask for. I left that list alone because it was not part of this item.

What I assumed while you were away (all written into the decision log and the status page):

- **Who can open it:** the session must be marked staff and the signed-in account must itself be a staff account. Everyone else gets "This page is for staff only." whatever number they send, so a customer learns nothing.
- **Removed orders:** staff see them too, marked `removed`.
- **Who can be looked up:** only customers. A staff member's number, an unknown number or anything that is not a number gives "We could not find that customer."
- **Order of the list:** oldest first, the same as the customer's own list.
- **Orders that cannot be priced:** something we do not sell, or a zero or negative quantity, shows with no total rather than a wrong one.
- **Totals:** the page uses the correct rounding, so it does not have the 1 Ft fault of the customer's order list. I left that list untouched.

The independent check found one crash: a single order with an absurdly large quantity broke the whole page for that customer. That is fixed — such an order now appears as one row saying "This order cannot be shown."

One new item is on the "found, not fixed" list: an order placed with the quantity as text ("2" instead of 2) looks normal to staff except for the missing total. It belongs to the existing "placing an order checks almost nothing" problem.

Next in the plan: a customer can download everything we hold about them (`export_my_data`) — say `/build-next` when ready.