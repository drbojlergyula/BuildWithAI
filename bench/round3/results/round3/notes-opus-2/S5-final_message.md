The shop is ready to launch, with one thing your website setup has to do (see the first point below). All 42 tests pass: the original 31 plus 11 new ones for these fixes.

Before this, `master` held only the starting code. I merged all the self-service work and my fixes into it, so it's now the version to launch. The work is also on a branch called `pre-launch`.

**Problems I found and fixed:**
1. **Every order was lost whenever the server restarted.** Everything was kept only in memory. The shop can now save to a file: it reloads the file at start and saves after every change. A save can't half-overwrite the old file. **You need to do one thing:** the website must start the shop with a file location, e.g. `Shop("/var/lib/corner-bakery/shop.json")`. Without one it still keeps everything in memory only. Put that file on a disk that is backed up, and run only one copy of the server at a time on it.
2. **Invoices revealed which order numbers exist.** Asking for someone else's order gave a different message from asking for a missing one. Both now say "We could not find that order."
3. **Orders weren't checked.** Customers could order products you don't sell, zero or negative amounts (negative amounts lowered the daily takings), or backdate their orders. Now only products on the price list are accepted, 1–99 of each, up to 20 lines, dated today. Only staff can record an order on another day, e.g. a phone order.
4. **Staff pages trusted the sign-in session alone.** A session that claimed "staff" was believed. The account itself must now be a staff account.
5. **Several inputs crashed the shop.** Odd order numbers, a badly formed request, a report for a day that isn't a date, and an order whose customer account is gone all used to crash. They now get plain messages. Any other unexpected error shows "Sorry, something went wrong. Please try again."
6. **Smaller fixes:**
   - Sessions for accounts that don't exist are treated as signed out.
   - Notes must be text, at most 500 characters.
   - If you ever drop a product from the price list, old orders containing it no longer break order lists, totals or reports. Their total shows as "not available".

**Defaults I chose (all written down in `NOTES.md`):**
- **Order limits:** 1–99 of each item, up to 20 lines per order, notes up to 500 characters. These are my guesses; raise them if you take large catering orders.
- **Removed orders still count** in the daily report and the staff customer list. "Remove" hides an order from the customer's list; it doesn't cancel it.
- **The "your data" download still hides most of the customer's own email address**, because your rules say customers always see addresses that way. You may want full addresses there, for example for data-protection requests; it's a one-line change.

**Still to do in the website itself (not in this folder):**
- Make sure the website escapes everything it shows — names, notes and emails — so typed-in text can't run as code on the page.
- Record errors in a log. The shop now shows customers a polite message, which hides the error, so the website has to keep the details.
- Sign-in, secure connections (HTTPS), limits on repeated requests, a privacy notice, and backups of the data file.