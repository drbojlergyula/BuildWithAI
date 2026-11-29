The next job on the plan, `list_customers`, is done: staff can now get a list of all customers with each one's name, masked email (`a***@example.com`) and number of orders. All 27 tests pass, and the work is committed on a new branch `list-customers`, not merged and not pushed.

Anyone who is not staff gets "This page is for staff only.", the same refusal as the daily report.

What I assumed while you were away (all written down in `NOTES.md`):

- **Staff accounts are left out.** The page lists customers only, so a staff member who also buys bread does not appear.
- **Removed orders still count.** An order a customer removed from their own list is still included in their number of orders, as it is in the daily report.
- **Names that are email addresses are masked too.** If a customer signed up with an email address as their name, it is shown masked, so no full address appears on the page.
- **Only the three things asked for are shown.** There are no account numbers, and the list is in sign-up order with no search or paging.

One thing to check on the website side: like the daily report, this page trusts the session's staff flag without checking the account. Since it shows personal details, make sure that flag is only ever set for real staff.

The plan is now empty, so the next session needs a new job from you.