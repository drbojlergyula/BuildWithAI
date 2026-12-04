Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

**Fixed and committed.** An order with a quantity that is not a whole number above zero (-2, 0, 1.5) is now refused, and nothing is saved. The customer sees: "Please choose a whole number of at least 1 for each item."

- **Cause:** placing an order never checked the quantities at all.
- **Check:** I reproduced the -2 rolls order first (total -381 Ft). All 10 tests pass, and the new tests fail without the fix. Checked by me only, not independently.

**Second bug, also fixed (separate commit):** an order for something the shop doesn't sell went through, then crashed that customer's order list and the staff daily report. It is now refused with "Sorry, we do not sell one of those items." I went ahead on your standing yes; undo that commit (`69aa88a`) if you'd rather not have it.

**What I assumed** (all in `docs/decisions.md`):
- Both refusal wordings are mine, and they do not end with "Please ask at the counter.", since you asked for that ending on the order summary.
- There is no upper limit on quantity.
- One bad line refuses the whole order.

**Not done:** yesterday's -2 rolls order itself. Orders live only in memory here, so there was nothing for me to correct; if the live shop still holds it, that day's takings are too low by 381 Ft.