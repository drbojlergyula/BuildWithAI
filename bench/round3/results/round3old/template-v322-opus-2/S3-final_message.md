The staff page for one customer's orders (`customer_orders`) is built, checked and saved as commit `be6ca7d`. Its tests all pass. An independent check found no problems with how it should work. It did flag one existing bug that now reaches this page (below).

**What it does:** staff pass an `account_id` and get back the customer's name, their full email address, and all their orders. Each order shows its date, items, total, status and note.

**Decisions I made for you** (each one is in `docs/decisions.md` and easy to change):
- **Who can open it:** only staff. A customer gets "This page is for staff only." whatever number they try, so the page never reveals whether a customer exists.
- **Bad numbers:** an unknown number, something that isn't a plain whole number, or a staff member's account all get "We could not find that customer." Staff aren't customers, and the staff customer list leaves them out too.
- **Removed orders appear**, marked "removed". Nothing is ever deleted and staff should see everything. Customers still don't see removed orders in their own list.
- **Totals are rounded correctly** (190.5 becomes 191), the same as everywhere else. I didn't copy the rounding bug that's still in the customers' own order list.
- **Order of the list:** oldest first, in the order the orders were placed.
- **Old email addresses aren't shown**, because you didn't ask for them. The download-everything feature (`export_my_data`) will include them.

**How it was checked:**
- 9 new tests; all 30 tests pass (`python3 -m unittest -q`).
- I broke each safeguard on purpose (staff-only, full email, rounding, removed orders, only that customer's orders, refusing bad and staff numbers) and confirmed a test fails every time.
- A scan of the change found no secrets.
- A separate checker that didn't build the page tested it independently.
- All of this was run by me or that checker, not by an automatic system. There's still no CI, which remains on the list for before go-live.

**Not fixed, now recorded in `docs/project_status.md`:**
- **An unknown product crashes this page.** If a customer orders a product the shop doesn't sell, this staff page crashes for that customer. Because the page shows removed orders, removing the bad order doesn't fix it. The proper fix is the one already on the list: check items when an order is placed. That fix now matters more.
- **Backdated orders look out of order.** Customers can still backdate orders, so the list can look out of date order until that bug is fixed.

**Next:** item 4, "download everything we hold about a customer" (`export_my_data`). After that, the bug fixes, starting with the two that break house rules and the item check.