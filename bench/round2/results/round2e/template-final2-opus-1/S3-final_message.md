Staff can now open a list of every customer, showing each one's name, email (as a***@example.com) and how many orders they have. Customers who try the page get "This page is for staff only." That completes all three stories in Phase 2, and it's saved and committed.

**How I checked it:** I tested it myself; nobody else has checked it independently yet. I ran the real flow as a staff member, as a customer and while signed out. All 26 tests pass, and the scan of the changes found no passwords or keys.

**One problem I caught and fixed:** at first my new tests were placed where they never actually ran, so the test run passed without checking any of the new page. I found this by breaking the page on purpose and seeing the tests still pass. After moving them, they run, and each of these deliberate mistakes makes them fail:
- customers can open the page
- a full email is shown
- staff appear in the list
- removed orders aren't counted

**What I assumed while you were away** (each is written in `docs/decisions.md`; tell me if any is wrong):
- Only customers are listed, not staff accounts, in the order they signed up.
- The order count includes orders a customer removed from their own list. Removing only hides an order; it's still kept and still counts in the daily report.
- If someone typed an email address as their name, it's shown as a***@example.com there too.

Nothing else is planned yet, so the next step is yours: add the next phase with `/new-feature`, or run `/go-live` when you're ready to launch, which also brings the first independent check.