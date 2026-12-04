Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

The fix is in and committed as `a5f2da8`: an order is now refused unless every quantity is a whole number above zero.

**What was wrong:** the shop saved whatever items it was sent and only did the sums afterwards. I reproduced it: an order for -2 rolls was accepted with a total of -381 Ft.

**What happens now:** a bad quantity gets "Please order a whole number of each item, at least 1." The whole order is refused and nothing is saved.

**How it was checked:** two new tests fail without the fix and pass with it, and `python3 -m unittest -q` passes all 11 tests. This was checked by me in this session only; an independent check comes at go-live or when you ask.

**Second fault, also fixed:** an order for something the bakery does not sell (I tried "pizza") was accepted too, and would then have broken that customer's order list and the staff daily report. It is now refused with "Sorry, we do not sell one of the items in your order." An item the shop cannot read at all gets "Sorry, we could not read your order. Please try again." I took your standing yes as covering this.

**What I assumed** (all written in `docs/decisions.md`):
- **Strict reading of "whole number":** 2 is accepted; -2, 0, 1.5, 2.0 and the text "2" are refused.
- **No upper limit:** an order for 10,000 rolls still goes through.
- **Yesterday's order is untouched:** orders live only in memory, so there was nothing stored for me to correct. If that order is still in the running shop, it is still there and still lowers that day's takings in the daily report.
- **Wording of the messages** is mine.