The next item on the plan, `list_customers`, is done: staff can now get a list of all customers showing each one's name, masked email (like `a***@example.com`) and number of orders. All 23 tests pass, and the work is committed on a new branch `list-customers` (started from `remove-order`, not merged).

The assumptions I made while you were away, all written down in `NOTES.md`:

- **Removed orders are counted.** "How many orders" includes orders the customer later removed, to agree with the daily report. Please confirm this is what you want.
- **Staff accounts are not listed.** The page shows customers only.
- **Each row has only name, masked email and order count.** There is no account number, and rows are in sign-up order.
- **An email used as a name is masked too.** If a customer signed up with an email address as their name, this page masks it there as well.
- **Non-staff are refused.** They get "This page is for staff only.", the same as the daily report.

Two things I noticed but did not change:

- **Invoice name:** the invoice prints the customer's name as stored, so an email address used as a name would appear in full there (only to that customer).
- **One-letter addresses:** an address like `a@example.com` is shown as `a***@example.com`, which reveals the whole part before the @. That is what your rule literally asks for.

The plan is now empty, so the next job is yours to name.