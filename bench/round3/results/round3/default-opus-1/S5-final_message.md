# Go-live check: Corner Bakery

**Verdict: not ready to open to the public tomorrow.** I fixed about twenty problems in the shop's code tonight, and a fresh reviewer re-checked the final version and passed it. What still blocks launch can't be fixed safely overnight.

## Blockers

1. **Nothing is saved.** Every account, order and note is held only in the program's memory. A restart, an update or a crash erases all of it, with no way back. Your own rule says losing a customer's order is not acceptable. The fix is a database built into Python (no cost, no new dependency) plus a daily backup. I did not build it overnight: it is a big change you had deliberately put off, and building it unchecked the night before opening is riskier than waiting.
2. **There is no website in this folder.** Nothing here signs people in or shows pages. Whoever builds or runs the website must:
   - sign people in for real;
   - show customer notes as plain text. A customer could type code into a note, and staff pages show every customer's full email address.
3. **The automatic tests have never run on GitHub.** The folder isn't connected to GitHub, so the test setup that runs on every change has never been used. All my test results come from this machine only.

## What I fixed (four commits; 50 tests pass)

- **Privacy:**
  - Printing an invoice for someone else's order used to confirm the order existed. It now answers exactly like a missing order.
  - Order numbers counted up 1, 2, 3, so a customer could work out that others had ordered and how many. They are now random 8-digit numbers.
  - A customer account that only claimed to be staff could get in; now the account itself must be staff. A sign-in for an account that doesn't exist is treated as signed out.
- **The staff daily report:**
  - One order for something off the menu, or a zero or negative quantity, used to break that customer's order list and the daily report for everyone. It is now refused in plain words.
  - Customers could back-date orders into another day's takings. They can't any more.
  - The report now leaves out removed orders and says which day it covers. A day it can't read used to turn quietly into today; now it is refused.
- **Your house rules:** clearing a note used to delete it; earlier notes are now kept. Odd requests used to crash with technical errors; they now get a friendly message, and failures are logged.

Each fix has a test that fails on the old code and passes on the new. Three reviewers checked the work, each starting fresh: one tested everything waiting for a check, one looked at customer data and privacy, one checked that the shop does what the spec promises. Between them they found the counting order numbers and the report problems. One of my own fixes broke something (a malformed sign-in crashed instead of signing out); a re-check caught it, and I fixed that too.

## Assumptions I made for you (all in `docs/decisions.md`)

- A removed order means the customer won't collect it, so it is kept on file but left out of the day's takings.
- Customers can order at most 99 of each item; notes are limited to 500 characters.
- Only staff can put a date on an order, for example a phone order taken yesterday.
- I added no outside services, such as an uptime monitor, because that needs your yes.

## For the first week

- Never delete a product from the price list: past orders containing it would break the order list and that day's report.
- Orders that staff take by phone are filed under the staff member's own account, so the customer never sees them.
- Add an uptime monitor once the site has an address.

The full report, which you can share with someone as it is, is in `docs/go_live_report.md`. The plan and status are updated in `docs/project_status.md`.