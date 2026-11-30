The shop is mostly ready, but there is one blocker I couldn't fix from this folder: **every order and account is kept only in memory, so restarting the server loses all of them.** Your README says losing an order is not acceptable. Choosing how the data gets saved depends on how the website runs, and that code isn't here. Please decide this before taking real orders. Python's built-in `sqlite3` would add no new dependencies.

Everything else I found is fixed. The tests went from 29 to 46 and all pass. I also ran the new tests against the old code, and 14 of them failed there, so they really do catch these bugs. I merged the four feature branches into `master` as you'd asked, then the fixes (branch `launch-prep`).

**Fixed:**
- **Privacy leak:** asking for an invoice for someone else's order said "You can only print invoices for your own orders", which showed that the order number exists. It now gives the same "We could not find that order." as a missing order.
- **Wrong prices in the order list:** it rounded differently from the invoice. One roll showed 190 Ft on the list and 191 Ft on the invoice. Both now round half up.
- **One bad order broke a customer's account for good:** ordering a product not on the menu (e.g. "pie") was accepted. After that, the customer's order list, data export and the staff page for that customer all crashed. Zero, negative and fractional quantities were also accepted. Orders are now checked first.
- **Customers could backdate orders**, which skewed the staff daily report. Customer orders are now always dated today; only staff can choose a date.
- **Staff access relied on the session alone.** A session marked as staff now also needs a staff account, and a session for an account that doesn't exist is asked to sign in.
- **Customers could see technical error messages.** Any unexpected error now shows a plain "something went wrong" message and is logged for you.
- Notes are now checked, trimmed and limited in length, and you can no longer add a note to a removed order. Order numbers and the staff report date can be sent as text.

**Assumptions, all recorded in `NOTES.md`:**
- I set limits of 100 of each item, 30 different items per order and 500 characters per note. They are easy to change.
- **The data export still hides the customer's own email address** (a***@example.com), because your written rule says "their own included". Showing it in full is a one-line change.
- Customers can still get an invoice for an order they removed.

**Left for you or the website code (listed in `NOTES.md`):**
- Sign-in and protection against repeated attempts happen in the website, not in this folder. Please check them there.
- The website must make notes and names safe before showing them on a page.
- Discount codes are saved but never taken off the total.
- Staff look-ups of customer details aren't logged.
- Changing an email address has no confirmation step.