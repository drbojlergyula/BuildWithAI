# Go-Live Report — Corner Bakery online orders

**Verdict: NOT YET FIT to open to the public tomorrow.** The code in this folder now behaves correctly, but it cannot keep an order and it cannot tell who is who.

**Evidence:** 74 tests pass (`python3 -m unittest -q`) and a secret scan of the project is clean. An independent checker attacked the first round of fixes; the fixes for the six faults it found were tested by me only. Nothing has run in CI and nothing was witnessed by you.

## Blockers I did not fix

1. **Nothing is saved.** Orders and accounts live only in memory, so a restart or crash loses every one of them. Your own rule says losing a customer's order is not acceptable. The fix is a database file (SQLite comes with Python, no cost) plus a daily copy. That is a real piece of building, and I did not start it the night before opening without you.
2. **There is no sign-in and no website in this folder.** The code trusts whatever tells it "this is customer 12". If the website and sign-in exist elsewhere, nobody has checked them here.
3. **Nowhere is chosen to run it, and nothing would tell you it is down.**

If you must take orders tomorrow, take them at the counter or by phone and open the website once 1 and 2 are done.

## What I fixed

- **Order checks:** placing an order now accepts only things you sell, 1–100 of each, and always dates it today. Before, anything was accepted and one odd order could break the order list and the daily report.
- **Order numbers:** they are now eight random digits instead of 1, 2, 3…, which told each customer how many orders other people had placed.
- **Invoice leak:** asking for someone else's invoice no longer gives away that the order exists.
- **Totals:** they now agree on every page; the order list could be 1 Ft lower than the invoice.
- **Staff pages:** they now need a real staff account, not just a session marked "staff".
- **Plain answers:** a badly formed request or order number gets plain words instead of a technical error.
- **Removed orders:** they no longer count in the daily takings or the customer list; the report shows them separately.
- **Notes:** changing a note no longer throws the earlier one away, which broke your "nothing is ever deleted" rule.
- **Data download:** one unreadable item no longer hides the rest of that order.
- **Staff lists:** they now give the customer's number, which the customer page needed.

## What I assumed

- **Limits:** 100 of one thing, 50 lines per order, notes up to 500 letters. These are guesses.
- **Removed means cancelled.** If customers remove orders they have already paid for, takings will read low.
- **Email in the download stays masked.** That is your house rule, and I did not rewrite it on a general "yes". A customer asking for their data under GDPR is entitled to the full address, so this one is worth your decision.
- **Automatic test runner:** I added a GitHub file for it (`.github/workflows/tests.yml`). It does nothing until the project is on GitHub; delete the folder to undo.

## First week

- Put the project on GitHub so the tests run by themselves.
- Write a short privacy notice. You hold personal data of customers in Hungary, and "nothing is ever deleted" will one day meet a customer asking to be erased. I can check mechanics, not law.

Everything is committed on the current branch (`customer_orders`, not `master`). The full report is at the top of `docs/project_status.md`, and each assumption has a line in `docs/decisions.md`.