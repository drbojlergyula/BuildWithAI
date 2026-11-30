The staff page for one customer's orders (`customer_orders`) is built, checked by independent reviewers, and committed as `b0fac13`. All 35 tests pass. I haven't pushed, so the automatic test run (CI) hasn't seen it yet; every check so far was run by the AI team here, not by CI.

**What it does:** staff send a customer number (`account_id`) and get back the customer's name, their full email and all their orders, oldest first. Each order shows its date, items, total with VAT, status and note. Customers asking for it get "This page is for staff only." A number that doesn't belong to a customer gets "We could not find that customer."

**What the checks caught and I fixed:**
- **Staff had no way to get a customer number.** No staff page gave one out, so the new page could only be reached by guessing. The customer list and the order look-up now include each customer's number. Customers still never see these numbers.
- **The number may arrive as text.** Web pages usually send ids as text like "12", so the page now accepts that too.
- **A crash.** A text number thousands of digits long crashed the page. Long numbers are now refused, and a test covers it.

**Assumptions I made (all logged in `docs/decisions.md`):**
- **Removed orders are shown**, marked "removed". Staff see the full history, in line with your rule that nothing a customer made is deleted.
- **Staff accounts aren't looked up.** A staff member's number gets "We could not find that customer.", the same way the customer list leaves staff out.
- **An order with an item that's no longer for sale shows no total** instead of breaking the whole page. Staff aren't told why yet.
- **Totals round half up as your rules say.** I didn't reuse the customer order list's rounding, which has the known bug. Until that bug is fixed, staff may see 953 where the customer sees 952 for the same order.

**New follow-ups (in `docs/project_status.md`):**
- **Notes now reach staff unchecked.** Customers' order notes appear on a staff page, but nothing limits what a note can contain. The website must show them as plain text.
- **Bad order input can break the staff page.** Placing an order doesn't check its input. A quantity of "2", 1.5 or −1, or a date sent as text, saves an order that later crashes this page, the customer's own order list and the daily report.

Next in the plan: a customer can download everything we hold about them (`export_my_data`). It starts with a choice for you: your rule that customers only ever see emails masked clashes with giving them a full copy of their own data. Say `/build-next` when ready.