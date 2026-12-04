Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

**Fixed and committed** (`2eeaefe`, on `master`). An order for -2 rolls is now refused, and nothing is saved.

- **Cause:** placing an order only checked that the basket was not empty; it never looked at the quantities.
- **Now:** every quantity must be a whole number, 1 or more. Otherwise the customer sees: "Please order a whole number of each item, at least 1."
- **Proof:** I reproduced the bug first (-2 rolls gave a total of -381 Ft). The two new tests fail on the old code and pass on the new; all 13 tests pass. Checked by me only, with no independent check yet.

**Also fixed on the way** (you said yes in advance): an order for something the shop does not sell, or one the shop cannot read, used to break that customer's order list. Both are now refused with a plain message.

**What I assumed** (all written in `docs/decisions.md`):
- 0, 1.5, 2.0 and the text "2" are refused too — only a plain whole number counts.
- One bad item refuses the whole order.
- There is no upper limit on quantity.
- The three new messages are my wording. They do not end with "Please ask at the counter.", because you gave that ending for the order summary only.

**Not done:** yesterday's -2 order itself. Orders are kept in memory only, so there is nothing stored for me to repair. If it was charged or written down at the till, that is yours to settle.