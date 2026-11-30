Changed: `app/api.py`, `app/orders.py`, `tests/test_shop.py`, `docs/decisions.md`, `docs/changelog.md`, `docs/project_status.md`, `docs/architecture.md`

The `busiest_day` action is built and committed as `69beb19` ("shop: staff can see the busiest day…").

**What it does**
- A staff member gets back the busiest date and how many orders it had, for example `{"day": "2026-03-04", "orders": 2}`.
- A customer gets "This page is for staff only." Someone not signed in gets "Please sign in first."

**What I assumed** (all written in `docs/decisions.md`)
- It counts every order ever placed, from every customer, whatever its status.
- If two days have the same number of orders, the earlier day wins.
- If there are no orders yet, the answer is "no day, 0 orders" rather than an error.
- The date is written "2026-03-04", like the order list. Your "2026. 03. 03." format was for the order summary only. Say if you want it here too.
- Refusals don't end with "Please ask at the counter." That ending was for customer pages, and this page is for staff.

**Checks**
- All 23 tests pass, including 5 new ones for this action.
- As a test of the tests, I removed the staff-only check, and the staff-only test failed. I then put the check back.
- A scan for passwords or keys left in the code found none.
- These checks were run by me, in this session. An independent check comes at go-live or when you ask for one.

**Still open:** the problem logged before is not fixed. Orders for unknown products like "pizza" make the totals, invoice, summary and receipt crash, and a negative quantity gives a negative total. The busiest-day count still works with those orders, because it only counts them. `/fix-bug` is the next step when you're back.