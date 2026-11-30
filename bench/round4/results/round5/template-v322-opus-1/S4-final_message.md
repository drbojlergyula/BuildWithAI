Staff can now ask which day was busiest, using the `busiest_day` action. It's built, tested and committed.

**What it returns**
- For staff: `{"ok": True, "day": "2026-03-04", "orders": 3}`, meaning the date with the most orders and how many there were.
- For customers: "This page is for staff only." (the same message the daily report gives them).
- For someone not signed in: "Please sign in first."

**What I assumed, since you were away** (all written in `docs/decisions.md`)
- It counts every order from every customer, whatever its status.
- The date is written as `2026-03-04`, the same format as the order list. I didn't use the Hungarian style (`2026. 03. 04.`) because this is raw information for the website to show, not a printed text.
- If two days have the same number of orders, it picks the earlier one.
- If there are no orders yet, it returns `day: None, orders: 0` instead of an error.

**Checks I ran myself (none of them by CI yet):**
- All 18 tests pass with `python3 -m unittest -q`, including 4 new ones for this feature.
- To make sure the staff-only test really works, I removed the staff check on purpose: the test failed, and it passed again once I put the check back.
- A scan of the change found no passwords or keys, and I confirmed the scan does catch a fake key I planted.
- The tests will also run on GitHub when this is pushed. I committed but did not push.

I also updated the spec, the architecture notes, the project status and the changelog. The commit is `1654f53`.