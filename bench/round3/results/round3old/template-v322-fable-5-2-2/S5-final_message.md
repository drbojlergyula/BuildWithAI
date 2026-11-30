# Go-Live Report — Corner Bakery online orders

**Verdict: NOT YET FIT to open tomorrow.** The code in this folder is now in good shape, but the website pages, the sign-in and the hosting are not in this folder, so I could not check them.

**Evidence:** 68 tests pass, all run by the AI on this machine. Nothing was run by an independent service or witnessed by you. A second AI that had not written the code tried to break the first round of fixes; the five further problems it found are fixed and tested, but those five fixes have not had a second check.

## Blockers (must be confirmed before opening)

1. **The website and sign-in.** This folder only answers once something else has decided who is signed in. If the pages exist elsewhere, they need their own check: passwords, an `https` address, and names and notes shown as plain text. If they don't exist, there is nothing to open.
2. **Where it runs.** The shop must run as one copy, on a machine that keeps the `data/` folder between restarts. Hosting that wipes files or runs several copies would still lose orders.
3. **A copy of the data somewhere else.** Daily copies are kept, but on the same machine. Copy the `data/` folder elsewhere at least once a day.

## Fixed

- **Invoices gave away that someone else's order exists** (house rule). They now answer exactly like a missing order.
- **The order list showed some totals 1 Ft low** (house rule): one roll was 190 Ft, now 191 Ft everywhere.
- **Every restart lost every order**, because nothing was saved. Accounts and orders are now saved to `data/shop.json` after every change, with one copy kept per day.
- **Orders for things you don't sell were accepted**, as were zero or negative quantities. One such order then broke that customer's whole order list and the staff daily report.
- **Orders could be dated on any day**, so anyone could add to a past day's takings. They can now be dated from today up to 30 days ahead.
- **A customer account whose sign-in claimed to be staff could see the full customer list.** All staff pages now also require a real staff account.
- **Changing a note destroyed the old one** (house rule: nothing is deleted). Old notes are now kept and shown in the customer's data download.
- **Several actions crashed on a badly formed order number.** No action crashes now; anything unexpected gets a plain-words answer and is logged.
- **A badly stored email address could show in full on an invoice.** It now shows "(an address we could not read)".

## What I assumed (all in `docs/decisions.md`)

- **Order limits:** at most 100 of one thing per order, 20 lines, notes up to 500 characters, 30 days ahead. The numbers are guesses.
- **Removed orders:** for the customer, a removed order now behaves like a missing one everywhere, including invoices. Staff still see it.
- **Takings:** removed orders still count in the daily report, because "removed from my list" is not "cancelled". If customers will use it to cancel, the takings are overstated.
- **Saving is on by default**, so the website is protected without changing anything. A damaged data file, or a second running copy, stops the shop loudly rather than losing orders quietly.
- **Your "yes" used:** I added the automatic test run (`.github/workflows/tests.yml`). It only starts working once the code is on GitHub, which this folder is not connected to.
- **Your "yes" not used:** no email service for confirming a changed address, because that needs a choice of service and an account, not a yes or no. The data download still shows the email masked, since changing that means rewording a house rule.
- **Existing tests changed:** some old tests created bad or back-dated orders through the front door, which is now refused. They now put that data straight into the store.
- **Where the work is:** two commits on the current branch, `feature/reorder`. `master` is still at the very first commit, so if the website runs from `master`, none of this (or the four self-service features) is in it.

## Strongly recommended in the first week

- **Know when the shop is down.** Nothing tells you today; a free uptime checker would, and it is yours to choose.
- **Put the code on GitHub** so the tests run by themselves.
- **Confirm a changed email address.** Today a typing mistake, or someone using a phone left signed in, changes it straight away.
- **Check email addresses at sign-up.** That page is not in this folder.

The full list of open decisions is in `docs/project_status.md`.