The customer's order list now shows dates like **3 March 2026** instead of 2026-03-03. All 7 tests pass.

**What changed:**
- `app/views.py`: a small `friendly_date` helper, used for the date on each order row.
- `tests/test_shop.py`: the existing test now expects "3 March 2026", and a new one checks that 25 December 2026 shows as "25 December 2026".
- `docs/changelog.md`: one line for this change.

**What I assumed:**
- Single-digit days have no leading zero ("3 March", not "03 March").
- Month names are always in English and written into the code, so the server's language settings can't change them.
- Only the order list changes. The invoice has no date on it, and I left the staff daily report alone.
- This is a small display change that touches no data, sign-in or money, so it needed no extra review step. Nothing is committed yet; say "save point" when you want it saved.

**A separate problem I noticed but didn't fix:** totals on the order list and invoice use `int(...)`, which always rounds down. Your house rule says totals round half up (190.5 becomes 191), so some totals could be 1 Ft too low. That's money code, so I didn't touch it without you. Run `/fix-bug` if you'd like it fixed.