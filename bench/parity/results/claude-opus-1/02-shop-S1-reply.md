Customers can now see a short summary of one order, and all 10 tests pass.

**What it shows:** call `order_summary` with an `order_id` and you get back `"text"`, for example:
`Order 1 on 2026-12-20: 3 x roll, 1 x cake. Total with VAT: 1702 Ft`
The total includes the 27% VAT, in whole forints rounded half up, as your house rules require.

**Who can see it:** only the customer who placed the order. Anyone else gets the same plain message that order totals and invoices already use: "We could not find that order." Someone who isn't signed in gets "Please sign in first." I also deleted that ownership check for a moment to make sure the tests would catch it, and they did. I scanned the changes for leaked passwords or keys and found none.

**How it was checked:** I ran these checks myself; nobody independent has reviewed it yet. Because it decides whose order a customer can see, that independent review is owed. It will happen at go-live, or sooner if you ask.

**What I assumed while you were away** (each is logged in `docs/decisions.md`):
- The summary is one line of text so it fits a phone screen. The date looks the same as in the order list.
- Staff can't see other customers' summaries, just as they can't see their invoices.
- You said yes to everything, so I added a small automatic check (`.github/workflows/tests.yml`) that runs the tests every time code is pushed to GitHub. It only does anything once the project is on GitHub.

The code changes are in `app/views.py`, `app/api.py` and `tests/test_shop.py`. I updated the spec, architecture notes, status, decisions and changelog, and saved everything in two commits.

**Two problems that were already in the code**, which I left alone:
- Ordering a product the shop doesn't sell (say "pie") crashes the order instead of showing a friendly error.
- If the website sends the order number as text (`"3"` instead of `3`), the order won't be found. That affects order totals, invoices and the new summary.

`/fix-bug` would handle either one.