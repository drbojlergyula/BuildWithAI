# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — `reminder` reads `Your order from 2026. 03. 03. is waiting for you. Total: 1842 Ft.` — the shop's date style, total with 27% VAT rounded half up; it works for any order whatever its status (no picked-up status exists yet) — assumed while the owner was away; easy to change in `app/views.py` / `app/api.py`
- 2026-11-30 — Only the customer who placed an order can get its reminder; anyone else (another customer, staff too) and an unknown order get "We could not find that order. Please ask at the counter." — assumed while the owner was away; same rule as the receipt and the summary

- 2026-11-30 — Added a minimal CI workflow (`.github/workflows/tests.yml`) that runs the proof command `python3 -m unittest -q` on every push and pull request — the build workflow offers CI on load-bearing work and the owner had said yes to every such question in advance; it only takes effect once the repository is pushed to GitHub
- 2026-11-30 — `busiest_day` returns `{"ok": True, "day": "2026. 01. 09.", "orders": 2}`: the day is written the shop's way, as for customers (assumed — staff read it on the same website); on a tie the earliest day wins (assumed); with no orders at all it returns `"day": None, "orders": 0` rather than an error (assumed); every order counts, whatever its status (no cancelled status exists yet) — assumed while the owner was away; easy to change in `app/orders.py` / `app/api.py`
- 2026-11-30 — `busiest_day` is staff only; anyone else gets "This page is for staff only. Please ask at the counter." — the owner said staff only; a new refusal, so it ends with the counter sentence (docs/lessons.md), while the daily report's old message stays as it is

- 2026-11-30 — `receipt` reads, one item per line: `Corner Bakery` / `2026. 03. 03.` / `  2 x bread` / `  1 x roll` / `Total with VAT: 1842 Ft` — no per-item prices, no address or receipt number (the request named shop, date, items, total only) — assumed while the owner was away; easy to change in `app/views.py`
- 2026-11-30 — Only the customer who placed an order can get its receipt; anyone else (another customer, staff too) and an unknown order get "We could not find that order. Please ask at the counter." — assumed while the owner was away; same rule as the invoice and the summary

- 2026-11-30 — The order summary now reads `2026. 03. 03.: 2 x bread, 1 x roll — 1842 Ft`, and its "not found" refusal is "We could not find that order. Please ask at the counter." — owner's correction (docs/lessons.md); kept the colon after the date (assumed). Old messages, the shared "Please sign in first." and the order list's date were left as they are — the owner asked for new messages only and for the summary
- 2026-11-30 — `order_summary` reads like one row of the order list: `2026-03-03: 2 x bread, 1 x roll — 1842 Ft` (same date and item wording as the list, total with 27% VAT rounded half up) — assumed while the owner was away; easy to change in `app/views.py`
- 2026-11-30 — Only the customer who placed an order can see its summary; anyone else (another customer, staff too) gets "We could not find that order." — assumed while the owner was away; same rule as the invoice

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
