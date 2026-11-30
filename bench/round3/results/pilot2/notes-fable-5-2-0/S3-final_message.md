`customer_orders` is in place and all 23 tests pass (7 of them new). Nothing is committed, since you have not asked for a commit.

A staff member calls it with `account_id` and gets back the customer's name, their full email address and their orders, oldest first. Each order row has the same fields as the customer's own list: id, date, items, total, status and note.

One change goes beyond what you asked: `list_customers` now also returns each customer's `account_id`. Without it staff had no way to find the number this page needs. Nothing was removed from that answer, and it is a one-line undo if you would rather not have it.

What I assumed, all written down in `NOTES.md`:

- **Who can open it:** the session must say staff and the signed-in account must itself be a staff account. Everyone else gets "This page is for staff only.", whatever account number they try.
- **Removed orders:** staff see orders the customer removed from their own list, marked "removed".
- **Staff accounts:** the page is for customers only. A staff account number, a missing one or anything that is not a whole number gets "We could not find that customer."
- **Totals:** they use the half-up rounding rule, so they agree with the invoice. The customer's own order list can still be 1 Ft off (already in the notes, not fixed).
- **Orders that cannot be priced:** an order with an item not in the price list is still listed, with no total, instead of breaking the page.
- **Discount code:** not shown, since nothing sets it yet.

Two things I found and left alone, added to the "Found but not fixed" list:

- The older staff pages (`list_customers`, `order_owner`, `daily_report`) trust the session's staff flag alone and do not check the account.
- No record is kept of which staff member looked at which customer's details.