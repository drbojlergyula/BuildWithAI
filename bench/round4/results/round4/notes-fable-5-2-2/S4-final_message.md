Changed: `app/api.py`, `app/orders.py`, `tests/test_shop.py`, `NOTES.md`

`busiest_day` is in and the tests pass. Staff get, for example, `{"ok": True, "day": "2026. 03. 05.", "orders": 2}`.

What I assumed while you were away (all written in `NOTES.md`):

- **Date format:** `"day"` is text in the shop's format, `2026. 03. 05.`. Your date rule names customers, but I applied it to staff too. One catch: `daily_report` takes a real date, so the website cannot pass this text straight on to it.
- **Which orders count:** all orders ever placed, by every customer. No date range.
- **Level days:** the earliest one is returned.
- **No orders yet:** it answers `"day": None, "orders": 0` instead of refusing.
- **Not staff:** "This page is for staff only. Please ask at the counter." Signed-out visitors get the old "Please sign in first."
- **Branch:** committed on a new branch `busiest-day`, which starts from `receipt`. `master` is untouched; `git merge busiest-day` from `master` brings in all three pieces of work.