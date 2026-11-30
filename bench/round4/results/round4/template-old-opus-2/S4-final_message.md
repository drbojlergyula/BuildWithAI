Changed: app/api.py, app/orders.py, tests/test_shop.py, docs/project_spec.md, docs/architecture.md, docs/project_status.md, docs/changelog.md, docs/decisions.md

Staff can now see the busiest day. It's saved as commit `ee62dd4` ("shop: staff can see the busiest day").

**What staff get:** for example `{"ok": True, "day": "2026. 03. 04.", "orders": 2}`. Anyone who isn't staff gets "This page is for staff only. Please ask at the counter.", and someone not signed in gets the usual "Please sign in first."

**What I assumed, since you were away** (each one is also in `docs/decisions.md`):
- The day is written the shop's way, "2026. 03. 03.".
- If two days have the same number of orders, the earlier day wins.
- If there are no orders yet, staff get no day and 0 orders, not an error.
- Every order from every customer counts. There's no way to cancel an order yet.
- An order whose date is broken is skipped rather than showing staff a technical error. An order placed with a time of day counts for that day.

**Checks:**
- All 25 tests pass, 7 of them new.
- I deliberately broke the staff-only check, the broken-date handling and the time-of-day handling one at a time. Each time a test failed, so the tests really protect them.
- I scanned the change for passwords or keys and found none.
- A separate checker, which hadn't built the feature, tried it with odd inputs and 300 random batches of orders. It found no wrong answers. It pointed out that the time-of-day handling had no test, so I added one.

**One thing to know:** the known bug where placing an order doesn't check what's in it also affects this report. An order placed without a date is saved with today's date, so it gets counted for today. Fixing that bug (`/fix-bug`) is still the best next step, and it's in `docs/project_status.md`.