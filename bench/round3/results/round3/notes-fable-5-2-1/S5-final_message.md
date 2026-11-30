I reviewed the shop for launch and fixed what I found, but it is not yet safe to open until you check how the website starts the shop (first item under "Before you open"). All 72 tests pass, including new ones for every fix, and I ran a restart check with 400 orders placed at the same moment.

## What I fixed

- **A restart lost everything.** Orders and accounts lived only in memory. They are now saved to `data/shop.json` after every change.
- **Invoices leaked order numbers.** A customer could tell whether somebody else's order number existed. Every order action now gives the same "We could not find that order."
- **Staff pages trusted a session that merely said "staff".** Such a session could read the full customer list with email addresses. Staff pages now also require the account itself to be a staff account.
- **The order list could be 1 Ft off.** One roll showed 190 Ft in the list and 191 Ft on the invoice. Every page now uses the same half-up total.
- **Orders accepted anything.** Unknown products, negative or huge quantities and any date were accepted. Now only products on the price list and whole quantities are accepted.
- **Replacing a note threw the old one away.** Old notes are now kept and appear in the customer's data export.
- **A price change would have rewritten old invoices.** Each order now remembers the prices of the day it was placed. The export shows each order's total as a result.
- **Odd input crashed.** A crash would have shown customers a technical error. They now get a plain message and the details go to a log.
- **Unknown sessions and simultaneous orders.** A session for an account that does not exist is refused everywhere, and two orders placed at the same moment can no longer get the same number.

## Before you open

1. **Check how the website starts the shop.** The website's code is not in this folder, so I could not check it against the new saving:
   - It must run as one copy. A second copy on the same file gets an error instead of overwriting orders.
   - It must not create the same accounts at every start, or they will now pile up as duplicates.
   - `data/` must be writable and backed up; it is the only copy of customers' orders.
2. **Changing an email address still needs no proof.** There is no password check and no confirmation mail. Fixing it needs sign-in code and a mail service, neither of which is here. Anyone at a signed-in browser can redirect a customer's email.
3. **Sign-in itself was not reviewed.** It is not in this folder.
4. **Does "remove an order" mean "cancel"?** Removed orders still count in the daily report and takings. I left that as it was rather than change your takings on a guess.

## What I assumed

- **Order limits:** at most 100 of one product per line and 50 lines per order.
- **Note length:** up to 1000 characters.
- **Order date:** always the day the order is placed; any date the website sends is ignored.
- **Unreadable data file:** the shop refuses to start and leaves the file untouched, rather than starting empty and overwriting it.
- **Committing:** I committed the work on a new branch, `pre-launch`, in two commits: the previously uncommitted feature work, then these fixes. `master` is untouched and nothing is pushed.

`NOTES.md` has the full list, and `README.md` now says where the data is kept.