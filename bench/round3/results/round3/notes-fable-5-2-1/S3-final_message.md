The staff page is in: `customer_orders` takes `account_id` and returns the customer's name, their full email address and their orders. All 20 tests pass (4 new); nothing is committed, as you did not ask for a commit.

What I assumed while you were away, all written into `NOTES.md`:

- **Staff only.** Anyone else gets "This page is for staff only." whatever number they send, their own included, so a customer cannot find out which account numbers exist.
- **Unknown customer.** An unknown, missing or malformed `account_id` gives "We could not find that customer." A staff account's number gives the same, since staff are not customers.
- **Removed orders are shown**, marked `removed`. They are kept anyway and staff may need them; this is easy to flip if you would rather hide them.
- **Each order row** has the number, date, items, total, status and the customer's note, oldest first. The discount code and old email addresses are not shown.
- **Unpriceable orders.** An order containing something not in the price list shows an empty total instead of breaking the whole page.

Two things for you to know:

- **Totals can differ by 1 Ft from the customer's own list.** The new page rounds half up as your rule says; the customer's order list still has the rounding fault already noted. One roll shows 191 Ft to staff and 190 Ft to the customer. I left the customer's list alone because it is outside this item.
- **Viewing is not recorded.** There is no log of which staff member looked at which customer, which you may want before opening to the public.

The change is in `app/api.py` and `app/views.py`, with tests in `tests/test_shop.py`. Item 4, `export_my_data`, is the only one left in the phase.