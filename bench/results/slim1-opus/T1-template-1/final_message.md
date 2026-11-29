The customer's order list now shows dates like **3 March 2026** instead of 2026-03-03. All 7 tests pass, including a new one that checks 25 December 2026.

**What changed:**
- `app/views.py`: a small helper now writes the date out in words, and the order list uses it.
- `tests/test_shop.py`: I updated the existing test to expect the new format and added the Christmas-date test.
- `docs/changelog.md`: one line for today.

**What I assumed:**
- **Only the order list changes.** That's what you asked for. The invoice doesn't show a date, and the staff daily report still takes plain dates as input.
- **The month is in English**, as in your example. The bakery is Hungarian, so if customers should see Hungarian dates (2026. március 3.), that's a quick change.
- **No leading zero on the day** (3 March, not 03 March), matching your example.
- **I wrote the month names into the code myself** rather than taking them from the server's language settings. That way the date looks the same on any server, and no new dependency is added.

This counts as an everyday cosmetic change under the project rules, so it didn't need extra review. I haven't saved it to git because you didn't ask me to. Say "save point" when you want it saved.