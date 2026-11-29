I built **list_customers**, the last item on the plan. All 24 tests pass, including 2 new ones, and it's committed as `cf1fba1`.

**What it does:**
- It's a staff-only page. Anyone who isn't staff gets "This page is for staff only.", the same message the daily report gives.
- Each customer row shows their name, their email and an order count. The email always goes through `mask_email()`, so it looks like `a***@example.com` (rule 1). One test checks that no full email appears anywhere in the reply.
- Viewing the list never changes any data.

**What I decided where you'd have been asked (all written down in `NOTES.md`):**
- **Removed orders:** the page shows both numbers. `orders` counts every order a customer placed, removed ones included, because those orders are kept and still count as sales in the daily report. `removed_orders` shows how many of them the customer removed.
- **Staff accounts** are left off the list, since it's a list of customers.
- **Customers with no orders** are listed with 0.
- **Order of the list:** by sign-up order. There's no sorting, search or paging, since none was asked for.

The code is in `app/api.py` (the action) and `app/views.py` (`customer_line()`, which builds each row).

**Next:** that was the last planned item, so there's nothing left to do. I've noted in `NOTES.md` that the next step is to ask you what comes next.