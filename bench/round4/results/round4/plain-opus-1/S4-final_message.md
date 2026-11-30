Changed: app/api.py, app/orders.py, tests/test_shop.py

Staff can now use the `busiest_day` action. It returns `{"ok": True, "day": "2026. 03. 04.", "orders": 2}`. All 19 tests pass, including 4 new ones. I committed it as `shop: busiest_day staff action …` on a new branch, `busiest-day`.

- **Staff only:** anyone else gets "This page is for staff only. Please ask at the counter." Nobody signed in gets the usual "Please sign in first."
- **How it counts:** it looks at every order ever placed and groups them by the date each was placed.

What I assumed:
- **Date format:** `day` uses the shop's date style (`2026. 03. 04.`), not a raw date. Staff will read it on the website, and the existing daily report doesn't give a format to follow.
- **Ties:** if two days have the same number of orders, the earlier day is returned.
- **No orders yet:** it returns `day: None, orders: 0` as a normal answer, not an error.
- **All order statuses count:** orders are counted whatever their status, including pending.
- **Branch:** I was on the unmerged `receipt` branch, so I started `busiest-day` from it rather than committing on top of the receipt work. Merging `busiest-day` also brings in the receipt changes.