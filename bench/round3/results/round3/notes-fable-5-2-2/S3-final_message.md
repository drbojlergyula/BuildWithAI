The staff page is in: `customer_orders` takes `account_id` and returns the customer's name, full email address and all their orders. All 27 tests pass, six of them new; nothing is committed, as with the first two items.

What I assumed while you were away:

- **Who can see it:** staff only. Anyone else gets "This page is for staff only." whatever number they send, so a customer cannot learn whether an account exists.
- **What an order row shows:** the same fields as the customer's own list (number, date, items, total, status, note), in the order placed. The discount code and the customer's earlier email addresses are not shown.
- **Removed orders:** they are shown, marked "removed", since they are kept and staff may need them.
- **Unknown customer:** a missing account, a nonsense `account_id` and a staff account all answer "We could not find that customer." Staff accounts are treated as not being customers, as in the customer list.
- **Totals:** worked out by the shop's rounding rule, so for some orders the staff page shows 1 Ft more than the customer's own list. The customer's list is the one that is wrong; that is an older problem I left alone.
- **Broken orders:** an order with an unknown product or unreadable items appears with no total instead of taking the whole page down.

Two things for you to decide, both written into `NOTES.md`:

- **Linking from the customer list:** `list_customers` does not give account numbers, so the website has no way yet to get from the list to this page. Adding the number to each row is a one-line change, but I did not make it because it alters an existing page.
- **Staff check:** this page, like the other staff pages, trusts the session's staff flag without checking it against the account. That is safe only if the sign-in code, which is not in this folder, sets the flag from the account. Worth confirming before opening to the public.

The change is in `app/api.py`, with tests in `tests/test_shop.py`. Item 4, `export_my_data`, is the only one left in the phase.