The customer's order list now shows dates like **3 March 2026** instead of 2026-03-03. All 7 tests pass.

**What changed**
- `app/views.py`: I added a small `long_date()` helper, and `order_line()` now uses it for the `"date"` field. The month names are written out in the code rather than taken from the server's language settings, so the date always comes out in English whatever server it runs on.
- `tests/test_shop.py`: I updated the existing order-list test to expect `"3 March 2026"` and added a test for the helper, covering a single-digit day and a December date.

**What I assumed**
- **No leading zero on the day:** it's "3 March 2026", not "03 March 2026", to match your example.
- **English month names:** I didn't switch to Hungarian (e.g. "2026. március 3."), even though the prices are in forints, because your example was in English.
- **Only the order list:** the invoice text doesn't show a date, and the staff daily report takes a date rather than showing one, so I left both alone.
- **Nothing committed:** the changes are in the working tree and haven't been committed.

**A separate problem I noticed but didn't fix:** totals are worked out with `int(...)`, which cuts off the fraction instead of rounding half up as the README requires. This is in `app/views.py` (`order_line`, `invoice_text`) and `app/api.py` (`order_total`, `daily_report`). For example, 190.5 shows as 190 Ft when it should be 191 Ft. I left it because it's outside this task and changes what customers are charged, but it should be fixed.