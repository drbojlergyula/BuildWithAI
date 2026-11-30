Changed: `app/api.py`, `app/orders.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/project_status.md`, `docs/project_spec.md`, `docs/architecture.md`, `docs/decisions.md`, `.github/workflows/tests.yml` (new)

Staff can now see which day was busiest. The new action `busiest_day` returns, for example, `{"ok": True, "day": "2026. 01. 09.", "orders": 2}`. Anyone who isn't staff gets "This page is for staff only. Please ask at the counter." Someone who isn't signed in gets the usual "Please sign in first."

**What I assumed** (all written in `docs/decisions.md`, and easy to change):
- **Date style:** the day is written the shop's way (`2026. 01. 09.`). Your rule about dates is for customers, but staff read this on the same website.
- **Ties:** if two days have the same number of orders, the earlier day wins.
- **No orders yet:** it returns no day and `0` instead of an error.
- **What counts:** every order counts, from every customer. There's no "cancelled" status yet, so nothing is left out.
- **Automatic tests:** I added a small workflow that runs the tests whenever the code is pushed to GitHub. The project's process says to offer this, and you'd said yes in advance. It only starts working once the project is on GitHub, and it's in its own commit if you'd rather not have it.

**How I checked it:**
- All 23 tests pass, including 6 new ones for this action.
- I turned off the staff check on purpose and a test failed, so the test really guards it.
- I ran it for real: a staff member got the right day and count, and a customer was refused.
- I scanned the changes for leaked passwords or keys and found none.

Because this touches who can see what, it would normally get an independent check. That check comes at go-live or whenever you ask for it.

I made two commits: "shop: staff can see the busiest day" and "shop: run the tests automatically on every push".

Next: nothing else is planned in this phase, so `/new-feature` to add the next idea, or `/go-live` when you're ready to launch.