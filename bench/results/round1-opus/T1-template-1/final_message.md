The customer's order list now shows dates as **3 March 2026** instead of 2026-03-03. All 7 tests pass (`python3 -m unittest -q`).

**What changed**
- `app/views.py`: the order list uses a new `friendly_date` function, which writes the day, the month name in full, then the year.
- `tests/test_shop.py`: the existing test now expects "3 March 2026". I added a test for the first and last days of the year, "1 January 2026" and "31 December 2026".
- Docs: the story is marked done in `docs/project_status.md`, and I added a changelog entry and a line in the decision log.
- Committed on `master` as "Show order-list dates as '3 March 2026'". I didn't push it anywhere.

**What I assumed** (also written in `docs/decisions.md`)
- **Month names are in English and written into the code.** I didn't take them from the server's language setting, so the date looks the same on every server.
- **Only the order list changed,** because that's what you asked for. Invoices don't show a date, and the staff daily report is unchanged.

This was a display-only change touching no money, accounts or data, so it went through as routine with no extra checks or questions.

**Next on the plan:** the most urgent item is the one-forint rounding bug in totals. It breaks your own house rule that totals are rounded half up (190.5 becomes 191). After that come changing a customer's email and discount codes. Say "/build-next" when you want me to continue.