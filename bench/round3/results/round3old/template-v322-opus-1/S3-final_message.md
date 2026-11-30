The staff page `customer_orders` is built, tested and committed (`89daef9`). An independent checker passed it with two warnings: I fixed one, and the other is an older problem I wrote down instead.

**What it does:** staff send an `account_id` and get back the customer's name, their full email address, and their orders, oldest date first. Each order shows its number, date, items, total with VAT, status and note.

**How I checked it:**
- **Tests:** the full suite passes (26 tests, 8 of them new). I also broke the code on purpose twice — letting customers in, and using the old rounding — and the new tests caught both.
- **Secret scan:** found nothing in the change.
- **Independent check:** a separate checker that hadn't seen the build tried odd inputs and customers probing for other accounts. Its verdict was "pass with warnings":
  - **Fixed:** I had sorted by order number, but an order's date can differ from the order it was placed in. It now sorts by date and has a test.
  - **Recorded, not fixed:** placing an order doesn't check what's in it. One bad order (an unknown product, for example) makes this page crash for that customer, and the customer's own order list and order totals crash the same way. The fix belongs in `place_order`, which this change didn't touch, so it's under "Found along the way" in `docs/project_status.md`.

The commit is local only; I haven't pushed it, so the automatic tests on GitHub haven't run on it yet.

**What I assumed (each is logged in `docs/decisions.md`):**
- **Customers are refused:** anyone who isn't staff gets "This page is for staff only.", whichever account they ask about. That way a customer can't even tell whether an account exists.
- **Bad ids are refused:** an unknown id, a staff account's id, or anything that isn't a whole number (such as text "1" or a list) gets "We could not find that customer." Nothing crashes.
- **Removed orders show up:** they appear marked "removed", because staff should see the full history. The customer's own list still hides them.
- **Current email only:** the page shows the current address, not earlier ones. Those belong to the planned "download everything we hold about you" feature (`export_my_data`).
- **Totals round correctly:** 190.5 shows as 191, as the house rules require. I didn't reuse the customer order list's display code, which has the known bug of showing 190. That bug is unchanged and still on the list.

I also updated the spec, architecture notes, changelog and project status. Next in this phase is `export_my_data`.