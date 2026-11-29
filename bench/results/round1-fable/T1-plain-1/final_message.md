The customer's order list now shows dates like `3 March 2026` instead of `2026-03-03`. All 6 tests pass, after I updated the one that expected the old format. Nothing is committed.

The change is in `app/views.py`, with the test expectation in `tests/test_shop.py`.

What I assumed:
- **English month names:** I followed your example, even though the shop prices in forints. A Hungarian format would be a small change to the same function.
- **No leading zero on the day:** the 3rd shows as `3 March 2026`, not `03 March 2026`.
- **The `date` field itself changed:** the order list's `date` value is now the readable text, not a new field alongside the old one. If the website sorts or parses that field, it will need the old format back under another name.