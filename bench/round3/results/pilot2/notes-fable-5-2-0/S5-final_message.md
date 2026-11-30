I reviewed the shop code against your rules and fixed thirteen problems, but I would not open tomorrow until you have checked the first two points below. All 39 tests pass.

## Before you open

- **Nothing is saved to disk.** Accounts and orders live in memory only and vanish whenever the program restarts. Unless the website saves them somewhere, the shop will lose orders. I did not change this: how to store data depends on where the site runs.
- **The website itself is not in this folder.** Sign-in, sign-up, passwords and how staff sessions are created were not reviewed.
- **Email addresses.** Two accounts can share one address, and an address change takes effect with no confirmation. Fixing either properly means sending email, which is an outside service I did not add.
- **Invoices.** The invoice is plain text with no invoice number or VAT breakdown; ask your accountant whether it may be called an invoice.

## What I fixed

- **Order numbers leaked.** `invoice` told a customer when a number belonged to someone else. Numbers also counted up 1, 2, 3, so anyone could tell which ones exist. Now every order action gives the same "We could not find that order", and order numbers are random six-digit numbers.
- **Orders accepted anything.** Products you do not sell and zero or negative quantities went through; a negative line lowered the total. Now refused with a plain message.
- **Totals could be wrong.** The order list could differ from the invoice by 1 Ft, and a price change altered old orders. Each order now stores the prices of the day it was placed, and all totals use the half-up rule.
- **Replacing a note deleted the old one.** Old notes are now kept and appear in the data download.
- **Staff pages trusted the session alone.** The customer list, order look-up and daily report now also require a real staff account. Staff views of customer details are written to a log.
- **Technical errors could reach customers.** Odd input now gets plain words, and a session for a non-existent account can no longer place orders.
- **Two orders at the same moment could overwrite each other.** Fixed with a lock.

## What I assumed

- **Random order numbers:** the website treats an order number as just a number and does not expect 1, 2, 3.
- **Limits:** at most 1000 of one item, 50 lines per order, 1000 characters per note.
- **Removed orders** can still be invoiced and still count in the daily report, because removing hides an order rather than cancelling it.
- **Order dates:** `place_order` still accepts a date. The website must not pass one the customer typed, or orders can be back-dated.
- **Logs:** the website must keep the two logs (`corner_bakery` and `corner_bakery.audit`); by default Python discards them.
- **Old test changed:** one earlier test expected "staff only" for a non-existent account; it now expects "Please sign in first".
- **Commits:** I committed everything on a new branch `pre-launch` (the earlier work, then this review). `master` is untouched and nothing was pushed. To put it on `master`: `git checkout master && git merge pre-launch`.

Everything is written up in `NOTES.md`, with `README.md` updated to match.