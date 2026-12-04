Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

**The croissant bug is already fixed in the current version — I could not make it happen.** Every croissant order I tried was refused with "Sorry, we do not sell that.", and the order list stayed empty and working. That refusal went in with this morning's quantity fix.

So the customer most likely met the older version. **The live site needs to be running the latest version and be restarted.** I could not check what the live site runs from this folder.

One thing to know before restarting: orders are kept in memory, so a restart clears the stuck croissant order but also every other order placed since the last start.

**What I did change:**
- **A nearby gap, closed:** an order that did not arrive as a proper list of lines could crash the site, or be saved as an empty order with a total of 0 Ft. It is now refused with "Sorry, we could not read your order. Please try again."
- **More tests:** they cover the croissant case in several spellings, alone and mixed with real items, and confirm the order list and the staff daily report still work afterwards.

All 13 tests pass, and the new gap test fails on the old code. Checked by me only, not independently. Committed as `c9e5146`.

**Assumed while you were away** (written in `docs/decisions.md`):
- The customer hit the version from before this morning's fix.
- Item names must match the price list exactly, so "Bread" with a capital is refused.
- Your yes-in-advance covered closing the nearby gap in the same go.