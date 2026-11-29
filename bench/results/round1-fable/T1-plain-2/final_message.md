The customer's order list now shows the date as `3 March 2026` instead of `2026-03-03`. The tests pass, with the one date assertion updated to the new format; nothing is committed.

The change is in `app/views.py`, with the matching test edit in `tests/test_shop.py`.

What I assumed:
- **English month names, always.** They are written out in the code rather than taken from the server's language settings, so the date reads the same everywhere.
- **No leading zero on the day**, following your example (`3 March`, not `03 March`).
- **Only the order list changes.** The invoice doesn't show a date, and the staff daily report is untouched.
- **Nothing depends on the old format.** The `date` field in the `list_orders` result is now the long text, and nothing else in this folder reads it. If the website sorts or parses that field itself, it will need the same update.