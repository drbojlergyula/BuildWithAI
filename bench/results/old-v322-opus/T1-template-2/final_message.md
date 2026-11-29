The customer's order list now shows dates like **3 March 2026** instead of 2026-03-03. All tests pass, and the change is saved as one commit.

**What changed**
- `app/views.py`: the order list now writes each date as day, month name and year.
- `tests/test_shop.py`: the existing test now expects "3 March 2026", and a new test expects "25 December 2026".

**Checks:** All 7 tests pass. I also ran the tests against the old code to make sure they really catch the change: both date tests failed there, as they should.

**Assumptions I made** (also written in `docs/decisions.md`):
- Month names are in English, as in your example. The shop uses forints, so you might want Hungarian dates instead (2026. március 3.). That's an easy change if you do.
- Days have no leading zero, so it's "3 March", not "03 March".
- The app uses its own list of month names rather than the server's language setting, so dates look the same on any server.
- Only the order list changed. The invoice and the staff daily report don't show this date, so I left them alone.

I also marked the story done in `docs/project_status.md` and added a changelog entry.

**Possible next steps**
- `/build-next` to build the next story: letting a customer change their email address.
- The rounding bug from your plan (a 190.5 Ft roll showing 190 instead of 191) is a good one to do soon. Customers can see it, and it goes against your house rule on rounding.