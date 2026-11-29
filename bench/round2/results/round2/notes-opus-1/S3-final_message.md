I added the last item on the plan, **list_customers**, and committed it to `master`. All 25 tests pass, including 3 new ones for this action.

**What it does:** staff call `list_customers` and get one row per customer: name, email, number of orders, and number of removed orders. Emails are always shortened to the form `a***@example.com`, and an address with no `@` shows as `***`, so a full address never appears in the result. Anyone who isn't staff gets "This page is for staff only."

**Choices I made for you to check** (all written in `NOTES.md`):
- **Both counts are shown.** `orders` counts every order the customer placed, including ones they removed from their list. That matches the daily report, which still counts removed orders. `removed_orders` says how many of those they hid.
- **Staff accounts are not listed.**
- **Customers with no orders are listed with 0.**
- **Customers are in account order, oldest first.** There is no paging, search or filter, since you didn't ask for them and the shop is small.

Your plan is now finished. In `NOTES.md` I noted two things nobody has asked for yet, in case you want them later: a way to restore a removed order, and a real "cancel order".

The code changes are in `app/api.py`, `app/views.py`, `app/orders.py` and `tests/test_shop.py`.