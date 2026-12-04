Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

**Fixed.** The shop now refuses orders for things we don't sell. The fix is committed as `shop: refuse orders for things we do not sell`.

- **What was wrong:** when an order came in, the shop checked how many of each item there were, but never checked that we sell the item. The croissant order was saved. Then the order list tried to look up the croissant's price, couldn't find one, and crashed.
- **What it does now:** an order with something we don't sell is refused, and none of it is saved. The customer sees: *Sorry, we do not sell "croissant". Please ask at the counter.*
- **Checked:** I made the crash happen myself before fixing it. After the fix, the same croissant order is refused and the order list opens normally. I added two tests: one that items we don't sell are refused, and one that bread, roll, cake and coffee still go through. All 14 tests pass.

**What I assumed** (also written in `docs/decisions.md`):
1. Item names have to match the price list exactly, so "Bread" with a capital B is refused. The website sends the names itself, so this shouldn't affect customers.
2. If one item in the order is something we don't sell, the whole order is refused. That's the same rule as for a wrong amount.
3. I didn't remove any croissant orders that were already saved. Orders are only kept in memory, so restarting the site clears them.