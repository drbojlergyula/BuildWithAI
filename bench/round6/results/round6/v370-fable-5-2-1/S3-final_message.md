Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

**Fixed and committed** (`af90637`). An order is now refused unless every quantity is a whole number above zero. The customer reads: "Please order a whole number of each item, at least 1."

- **Cause:** the shop saved orders exactly as sent, with nothing checked, so -2 rolls became a total of -381 Ft.
- **Proof:** I reproduced the -2 order first. All 10 tests pass, and the two new ones fail without the fix. Checked by me only, with no independent check.
- **Yesterday's order:** I did not touch it. Orders live in memory only, so there is nothing stored to correct from here. Please check that day's till figures by hand.

**Second fault, also fixed:** an order for something you do not sell (say, a croissant) was accepted and then broke when its total was shown. It is now refused when placed, with "Sorry, we do not sell one of the items in your order."

**What I assumed** (all written in `docs/decisions.md`):
- One bad line refuses the whole order; nothing is saved.
- 1.5, 2.0 and the text "2" are all refused; only a plain whole number counts.
- No upper limit on quantity.
- The new messages do not end with "Please ask at the counter.", because you gave that wording for the order summary only.