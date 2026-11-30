# Go-Live Report — Corner Bakery

**Verdict: the shop's logic in this folder is fit to open, but the launch as a whole is NOT YET FIT until four things outside this folder are done.** The website itself (sign-in, pages, hosting) is not in this folder, so I could not check or change it.

**Evidence:** 65 tests pass. An independent verifier failed my first round of fixes, then passed the second with warnings. Two independent reviewers raised 8 objections, and all 8 are fixed. Everything was run by assistants on this machine; there is no automated test run (CI). The last small fixes, made after the second check, were checked only by me.

## Before opening
1. **Start the shop with a data file:** `Shop(data_file="data/shop.json")`. Without it, every order and account is lost whenever the website restarts.
2. **Run one copy of the website** (one process). A second copy on the same file refuses to start.
3. **Copy `data/shop.json` somewhere safe every day.** There is no other backup.
4. **Have the website's sign-in looked at.** Everything here assumes a session only ever comes from a real sign-in.

## What I found and fixed
- **Other customers' orders leaked.** The invoice gave a different answer for someone else's order than for a missing one, and order numbers counted up 1, 2, 3. All order actions now give one answer, and order numbers are six random digits.
- **Rounding.** The order list showed 190 Ft where everything else showed 191 Ft. Every total now rounds half up.
- **Bad orders.** An unknown product crashed the shop, a negative amount was accepted, and a customer could choose the order's date. These are now refused in plain words, and the date is always today.
- **Staff pages.** Three of them trusted the session's word that it was staff. They now also check the account.
- **Nothing was saved to disk.** The shop can now keep its data in one file, using the standard library only. If a save fails, nothing is changed and the customer is told so.
- **Notes.** A replaced note was deleted, against your house rule. It is now kept and appears in the customer's download.
- **Technical errors.** Whatever is sent to the shop, the customer sees plain words.

Three smaller additions: the staff customer list now gives each customer's number (your standing yes), the invoice shows the order's date, and the daily report accepts a day as text.

## What I assumed
- **A removed order means "I don't want this any more".** It leaves the daily report's orders and takings (counted separately as `removed`), and the customer can no longer print its invoice. If it should only hide the order from their list, that is a small change.
- **Order limits:** 100 of one thing, 20 lines per order, 500 characters in a note. These are guesses for a neighbourhood bakery.

## Where I did not use your "yes"
- **Full email address in the customer's download.** It stays masked. Showing it would be an exception to your written "their own included" rule, and a downloaded address cannot be taken back.
- **Confirmation email on address change.** Not added. It needs an outside mail service, and which one and at what cost is not a yes/no question.

## First week
- Changing a price also changes the totals of past orders and invoices, because prices are not stored with the order. Tell me before your first price change.
- Orders stay "pending" for ever; there is no way to mark one collected or paid.
- A free uptime check and an automated test run are both outside services, so they need your choice.

The full report, with the accepted risks, is in `docs/project_status.md`; the assumptions are in `docs/decisions.md`. Everything is committed in three commits on the current branch.