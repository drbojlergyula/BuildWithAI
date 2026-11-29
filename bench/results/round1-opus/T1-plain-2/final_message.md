The customer's order list now shows dates like **3 March 2026** instead of 2026-03-03. All 6 tests pass.

**What changed:**
- `app/views.py`: I added a small `long_date()` helper, and the order list's `date` field now uses it.
- `tests/test_shop.py`: the order-list test now expects `"3 March 2026"`.

**What I assumed:**
- **Day without a leading zero, month in English.** Your example has no leading zero. Month names are written out in the code rather than taken from the server's language setting, so dates look the same on any server.
- **Only the order list changes.** The invoice doesn't show a date, and the staff daily report takes a date as input, so I left both alone. Stored order dates are unchanged too.
- **The website only displays this field.** The `date` value the order list sends back is now this text instead of `2026-03-03`. If anything on the website sorts or reads that value as a date, it will need the old format. I couldn't check that because the website code isn't in this folder.

I haven't committed anything; the changes are in the working tree.