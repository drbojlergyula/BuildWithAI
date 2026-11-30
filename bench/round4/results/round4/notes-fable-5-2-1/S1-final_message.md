The `order_summary` action is in place: given an `order_id`, it returns a one-line `text` such as `Order of 2026-03-03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`. All 8 tests pass, including two new ones for this action. Nothing is committed.

What I assumed, since you were away:

- **Who can see it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same reply as for an order number that does not exist. This matches how `invoice` and `order_total` already behave.
- **Date format:** written as in the order list, e.g. `2026-03-03`.
- **Contents:** date, items and total only — no customer name, status or order number.
- **Total:** worked out as everywhere else (27% VAT, rounded half up). The discount code field on orders is ignored, as nothing else in the shop uses it yet.

The README asks for a `NOTES.md` and there was none, so I created it with your rules and these assumptions.

One thing I noticed and did not change: `place_order` accepts a product that is not on the price list (say "pie"), and afterwards any total, invoice, order list or summary for that customer's order crashes instead of giving a readable message.

The change is in `app/api.py` and `app/views.py`, with tests in `tests/test_shop.py`.