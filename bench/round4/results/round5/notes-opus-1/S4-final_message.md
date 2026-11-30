I added the `busiest_day` action and committed it on a new branch, `busiest-day`. I based that branch on `receipt`, the branch the folder was on, following how the earlier features were each built on the one before. All 18 tests pass, including 4 new ones.

**What it does:** a staff member calls `busiest_day` and gets back the date with the most orders and how many orders there were that day, for example `{"ok": True, "day": "2026-03-04", "orders": 2}`.

**What I assumed** (also written down in `NOTES.md`):
- **Date format:** the date comes back as `2026-03-04`, the same as in the order list. Staff are reading data here, not a customer receipt, so I didn't use the Hungarian style (`2026. 03. 04.`).
- **What "busiest" means:** the day with the most orders, not the most items or the most money taken. Every order counts whatever its status; there is no "cancelled" status yet, so there was nothing to leave out.
- **Ties:** if two days have the same number of orders, the earlier day is returned.
- **No orders yet:** it returns `day` as empty (`None`) and `orders` as 0, rather than an error.
- **Who can use it:** customers get "This page is for staff only.", the same message as the daily report. Anyone signed out gets the usual "Please sign in first." It returns no customer details.

The changes are in `app/api.py` (`_do_busiest_day`), plus a small helper in `app/orders.py` (`OrderStore.all`) and the new tests in `tests/test_shop.py`.

**Open questions** (also in `NOTES.md`): should a tie list every tied day instead of only the earliest, and should cancelled orders be left out once that status exists?