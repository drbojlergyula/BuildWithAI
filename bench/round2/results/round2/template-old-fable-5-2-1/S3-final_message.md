The staff customer list is built and saved, and that completes the Phase 2 plan. An independent check passed it on the seventh round, and all 39 tests pass. Those checks were run by me and the checker agents here, not by an automatic service.

**What staff get:** a staff-only page (`list_customers`) showing each customer's name, masked email and number of orders, in A-to-Z order. Customers who try to open it see "This page is for staff only."

**The email mask was broken, so I rebuilt it.** The status notes said `mask_emails` already handled the email rule. The independent check showed it didn't: an address typed slightly oddly, such as `anna.kis @example.com` with a space, was shown in full. That affected the new staff page, order notes and invoices, so I rebuilt the mask in `app/views.py`.

It took six failed checks to get right. Every attempt to guess what was a real address let some odd one through, so the final version doesn't guess.

**What I assumed while you were away** (all in `docs/decisions.md`):

- **Notes with an @ get masked too.** The word before any @ sign is hidden, so a note "2 loaves @ 5pm" is shown as "2 l***@5pm". The note is stored as written.
- **Removed orders still count** in a customer's order total, as in the daily report.
- **Staff accounts are not listed.**
- **Names go through the mask as well**, on the staff list and the invoice, in case someone signed up with their email as their name.

**Known limits of the mask, for you to accept or not:**

- An address written with no @ sign ("anna at example dot com") is not hidden.
- Only the last word before the @ is hidden, so "carol smith@example.com" shows as "carol s***@example.com".
- When the website pages are built, names and notes must be shown as plain text. If they are put in as raw HTML, `anna&#64;example.com` would turn back into a readable address.

Nothing further is planned, so the next step is yours to choose. The earlier offer of an automatic test run on every save still stands; I did not set it up because it needs an outside service.