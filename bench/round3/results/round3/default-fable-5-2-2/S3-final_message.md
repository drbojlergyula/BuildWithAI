The staff page is built and committed: `customer_orders` takes an `account_id` and returns the customer's name, full email address and their orders. All 31 tests pass (9 new). This was checked by this session only; the independent check comes at go-live or when you ask.

One thing needs your decision: the staff customer list (`list_customers`) does not return account numbers, so the website has nothing to link from the list to this new page. I left that page alone because it is already built. Do you want the number added to it?

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Staff only.** Customers are refused with "This page is for staff only." even for their own account, and before anything is looked up, so the answer is the same for every account number. The session must say staff and the signed-in account must actually be a staff account.
- **Removed orders are shown**, marked "removed", since they are kept and staff may need to see them.
- **Each order shows** id, date, items, total, status and note, oldest first.
- **Unknown numbers get "We could not find that customer."** So does anything that is not a whole number, and so does a staff member's account, which is not treated as a customer.
- **Totals are rounded half up**, per the house rule. The older customer order list still rounds its own way; that remains on the "Noticed, not yet fixed" list.

I also broke the staff check on purpose to confirm the tests catch it (2 failed), then restored it. The secret scan of the change found nothing.

There is still no CI running the tests; the earlier offer stands and waits for your yes, since a CI service counts as an outside service under the house rules.

Next in the plan: a customer can download everything we hold about them (`export_my_data`) — say `/build-next` when ready.