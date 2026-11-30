Staff can now ask the shop which day was busiest, using the `busiest_day` action. It's saved as commit `7efd1c9` ("shop: staff can see the busiest day").

**What it does**
- A staff member gets back the date with the most orders and how many there were, for example `{"ok": True, "day": "2026-03-04", "orders": 2}`.
- Customers are refused with "This page is for staff only.", the same message the daily report uses. People who aren't signed in are told "Please sign in first."
- The answer is only a date and a number. It never shows who ordered or what they ordered.

**What I assumed while you were away** (all written in `docs/decisions.md`)
- **Date style:** the date reads like `2026-03-04`, the same as the order list. I didn't use the customer style `2026. 03. 03.` because this page is only for staff.
- **What counts:** every customer's orders count, whatever their status.
- **Ties:** if two days have the same number of orders, the earlier day wins.
- **No orders yet:** the day is empty and the count is 0, instead of an error message.
- **Automatic tests (CI):** I didn't set up automatic test runs. This project isn't connected to an online repository like GitHub, so they would never run. It's still on the known-issues list.

**How it was checked**
- I added 5 tests, and all 19 tests pass.
- I broke the code on purpose twice, once by removing the staff check and once by changing which day wins a tie. The new tests caught both.
- The scan for passwords or keys accidentally left in the code found nothing.
- The build-verifier checked it in a fresh session that didn't write the code. Every point passed: several customers, ties, an empty shop, customers and signed-out visitors refused, no customer details shown, and no data changed.
- All of these checks ran on my side. Nothing outside this session has re-run them, because there's no automatic testing yet.

**Worth knowing**
- The shop decides who is staff from the sign-in alone, as the daily report already does. Whatever signs people in must mark staff correctly.
- I couldn't check how the website shows the result, because the website isn't in this folder. It's worth a quick look at the busiest-day page when there are no orders yet, to make sure the empty result reads sensibly.

I also updated the spec, architecture, changelog and status docs.