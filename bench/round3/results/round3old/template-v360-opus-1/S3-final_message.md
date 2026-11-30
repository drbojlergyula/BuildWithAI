The staff page for one customer is built and committed. Staff send an `account_id` and get back the customer's name, full email address and all their orders. All 32 tests pass. A fresh reviewer that didn't write the code checked it three times: the first check failed, and the last two passed.

**What I decided while you were away** (all logged in `docs/decisions.md`):
- **Staff only.** A customer gets "This page is for staff only." before anything is looked up, so they can't learn whether another account exists.
- **Full email.** Your house rule says staff see full addresses, so the page doesn't mask them.
- **Which orders:** every order, oldest first. Removed orders are included and marked "removed", because nothing a customer made is ever deleted.
- **Totals** include 27% VAT, rounded half up as your house rule says.
- **Bad numbers:** anything that isn't a real customer number gets "We could not find that customer." That includes staff members' numbers.

**What the checks caught and I fixed:**
- **Retired products crashed the page.** If a customer once ordered something you no longer sell, the page broke. Now that order shows no total and a note saying which product is no longer sold.
- **One bad order locked staff out.** A customer could save an order with junk in it, such as a date that isn't a date, and that blocked staff from the whole customer page. Now such an order shows as one line saying it could not be read, and the other orders still appear.
- **Staff couldn't reach the page.** No staff screen showed a customer's account number, so there was nothing to type in. The staff customer list and the "who placed this order" look-up now both show it.

**Still open** (listed in `docs/project_status.md`):
- **Ordering accepts junk.** Placing an order still accepts broken items, negative quantities and made-up dates, and the customer's own pages still crash on those. Fixing that properly is its own bug fix.
- **Totals use today's prices,** the same as invoices do. If a price changes, old orders on this page show the new total. Saving each order's prices when it's placed would fix this, but it changes how orders are stored, so it's your call.
- **The website must make customer-typed text safe to display.** Order notes and product names reach staff exactly as the customer typed them.
- **There is still no automatic test run on each push,** so every check so far was run by the AI team, not independently. It's waiting until the code is on GitHub.

The reviewers used 189,474 tokens in total. That figure is from the tool's own reports and leaves out this session's own work.

Next in the plan: a customer can download everything we hold about them (`export_my_data`). Say `/build-next` when you're ready.