The customer list for staff is built, independently checked and saved. Staff calling `list_customers` now get each customer's name, masked email (like a***@example.com) and number of orders; anyone else gets "This page is for staff only."

All 21 tests pass (`python3 -m unittest -q`), run by me and by the independent checker, not by an outside system. The checker tried 24 odd email shapes and none leaked a full address. It also found two sorting problems (a customer with a missing name crashed the list, and accented names sorted last), which I fixed and re-tested myself; the checker did not re-run after that fix.

What I assumed while you were away (all in the decision log):
- **Number of orders includes removed ones.** Removing only hides an order from the customer's own list, and the daily report already counts them. It is a one-line change if you want it the other way.
- **Customers only.** Staff accounts are not in the list.
- **Sorted by name**, ignoring capitals and accents, so Ágnes sits with the A's.
- **Odd emails show as just `***`.** If an address has no @ or nothing on one side of it, nothing of it is shown.

One thing beyond the story: I took your blanket yes as covering the open offer of automatic checks and added `.github/workflows/tests.yml`, in its own commit. It runs the tests on every save to GitHub, but this folder has no GitHub connection, so it does nothing yet and nothing was sent anywhere. Delete the file if you did not want it.

Phase 2's plan is now complete. The three known problems in `docs/project_status.md` are still open; `/fix-bug` on those is the sensible next step before `/go-live`.