Changed: `app/api.py`, `app/orders.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`

Staff can now ask for the busiest day with the action `busiest_day`; it answers, for example, `"day": "2026. 03. 03."` and `"orders": 2`. All 16 tests pass, and it is committed as `8323e7d` on a new branch `busiest-day`. Only this session has checked it; no independent check has run.

What I assumed while you were away (all written in `docs/decisions.md`):
- **Date format:** the day is written 2026. 03. 03., like the order summary and the receipt.
- **Not staff:** customers get "This page is for staff only.", the same words as the daily report, without "Please ask at the counter."
- **What counts:** every order ever placed, by every customer, whatever its status.
- **Tie:** when two days have the same number of orders, the earliest one wins.
- **No orders yet:** it answers with no day and 0 orders instead of refusing.
- **Branch:** the work sits on top of `receipt`; nothing is merged into `master`, since merging is your call.

One offer: nothing runs the tests automatically yet. I can add a small check that runs them on every push — say yes and I will.

Nothing else is in the plan — say `/new-feature` when you have the next thing.