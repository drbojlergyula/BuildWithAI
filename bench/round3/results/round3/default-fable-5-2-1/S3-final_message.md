The staff page for one customer's orders (`customer_orders`) is built and committed. It was checked by me only: all 25 tests pass (`python3 -m unittest -q`), and the independent check comes at go-live or when you ask.

Staff send `account_id` and get back the customer's name, their full email address and every order with its date, items, total, status and note. A customer who tries gets "This page is for staff only.", whatever number they send, so they learn nothing about anyone.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Who counts as staff:** the account itself must be a staff account, not just a session that says so. I broke this check on purpose and a test failed, so it is covered.
- **Removed orders:** staff see them too, marked "removed", oldest order first.
- **Unknown customer:** anything that is not a customer's number — text, nothing at all, a staff member's number — gets "We could not find that customer."
- **Unpriced items:** an order holding something the shop has no price for still shows, with an empty total, rather than breaking the page.
- **Earlier email addresses:** not shown on this page.

Two things I noticed and left alone, both added to the waiting list in `docs/project_status.md`:

- **Totals disagree by one forint:** the staff page rounds half up as the house rules say (one roll: 191 Ft), while the customer's own list still shows 190 Ft. That is the rounding problem already on your list; fixing the list makes them agree.
- **Older staff pages are weaker:** `list_customers`, `order_owner` and `daily_report` only trust the session's word that it is staff. They are worth bringing in line before go-live.

Next in the plan: *A customer can download everything we hold about them (`export_my_data`)* — say `/build-next` when ready.