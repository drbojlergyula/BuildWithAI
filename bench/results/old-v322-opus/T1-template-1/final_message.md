The customer's order list now shows dates like **3 March 2026** instead of 2026-03-03. All 7 tests pass and the change is saved.

**What changed**
- `app/views.py`: a small helper writes the date as day, month name, then year.
- `tests/test_shop.py`: the existing test now expects "3 March 2026", and a new test checks "25 December 2026". Both new checks fail on the old code, so they really test the new format.
- The docs are updated: the story is ticked off in `docs/project_status.md`, there's a changelog entry, and `docs/decisions.md` has a line recording my assumptions.

**What I assumed** (also written in `docs/decisions.md`)
- **English month names, no leading zero on the day.** I followed your example. The month names are fixed in the code, so the server's language settings can't change them.
- **Only the order list changed.** You asked only about that screen, so the invoice and the staff daily report don't show dates in a new way.

**Worth knowing:** the order totals cut off fractions instead of rounding half up, which breaks your house rule on VAT. One roll shows 190 Ft when it should be 191 Ft. This is the last story already on your plan, so I didn't change it here; the cause is in `app/views.py` and `app/api.py`.

**Next options:** build the next story ("change email" is next on the plan), or fix the rounding problem first, since customers are seeing wrong totals.