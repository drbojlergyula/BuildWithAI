The staff page is built and committed (`12246bc`): `customer_orders` takes `account_id` and gives staff the customer's name, full email address and their orders. It was checked by this session only: all 28 tests pass (`python3 -m unittest -q`) and I ran the real flow. The independent check comes at go-live or when you ask.

One thing can break the new page: an order containing a product that is not on the price list crashes it. The shop accepts any product name when an order is placed, and the same order also crashes the customer's own order list and the staff daily report. This was there before and I did not fix it; it is written down in `docs/project_status.md` under known problems, to fix before go-live.

**What I assumed** (each is a line in `docs/decisions.md`, marked for you to confirm):
- **Removed orders are shown**, marked as removed, because they are kept and the staff customer list already counts them.
- **Each order looks like the customer's own list row**: number, date, items, total with VAT, status and note, oldest first. Earlier email addresses are not shown.
- **A staff account's id answers "We could not find that customer"**, as the staff customer list leaves staff out too.
- **`account_id` must be a whole number**; text such as "3" is answered as not found.
- **The signed-in account must really be a staff account**, not only a session that says so. A customer gets "This page is for staff only" whatever they ask for.

**One fix outside the story:** the order-list total used ordinary rounding, so one roll showed 190 Ft instead of 191 Ft. The new page shows the same row, so I corrected it; customers' own lists change by at most one forint.

**Two more old problems I found and left alone**, also recorded in the status file:
- The invoice action gives a different message for someone else's order than for one that does not exist, so a customer can learn that an order number exists.
- The older staff pages (`daily_report`, `list_customers`, `order_owner`) trust the session's staff flag alone.

**One slip:** a temporary backup file briefly landed outside this folder, at `/home/user/BuildWithAI/api.bak`. I deleted it straight away and nothing else there was touched.

Next in the plan: *a customer can download everything we hold about them* (`export_my_data`) — say `/build-next` when ready.