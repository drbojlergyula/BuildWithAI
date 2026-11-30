I built the next item on the plan: a **staff page listing all customers** (`list_customers`). It's committed as `7878691`, and a second commit, `5a934d8`, adds that commit to the list of work awaiting an independent check.

**What it does**
- Staff see each customer's name, email address and how many orders they have placed.
- Emails always show as a***@example.com, as your house rules require. Staff accounts don't appear in the list.
- If a customer or someone not signed in tries to open it, they get "This page is for staff only."

**How it was checked**
- I ran it myself, and all 34 tests pass, including 7 new ones for this page.
- To make sure the tests actually catch problems, I broke the page on purpose four ways: no staff check, full emails showing, removed orders not counted, and staff appearing in the list. The tests caught all four, and I then put the code back.
- I scanned the changes for passwords or keys and found none. Nothing new was installed and nothing costs money.
- This page shows customers' personal details, so it counts as a riskier change. A separate reviewer has not checked it yet. It's on the waiting list with the earlier work, and that check happens at go-live or whenever you ask.

**What I assumed while you were away** (all recorded in `docs/decisions.md`)
- **Orders a customer removed still count** in "how many orders". Removing only hides an order from the customer's own list; the order still exists and still counts in the daily report.
- **The list is sorted by name.**
- **Names are checked for email addresses too.** If someone typed an email as their name, it gets hidden the same way.

**Still waiting on you**
- The automatic test run on GitHub has still never run, because nothing has been pushed to GitHub yet.

That finishes Phase 2, and nothing else is planned yet. You can add the next feature with `/new-feature`, or run `/go-live` to get the independent check on everything built so far.