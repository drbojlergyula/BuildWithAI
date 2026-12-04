Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md`

The croissant bug is fixed and committed as "shop: refuse orders for products we do not sell".

**What was wrong:** The shop never checked whether we sell the item being ordered. So the croissant order was saved. When the customer opened their order list, the site tried to look up the croissant's price, found none, and crashed. I made it happen myself before changing anything.

**What changed:** Before an order is saved, every item is now checked against the price list. If even one item is something we don't sell, the whole order is refused with:
> "Sorry, we do not sell that. We have: bread, roll, cake, coffee. Please check your order."

**How I checked it:** I ran the croissant order again. It is now refused, and the order list opens fine and is empty. I added a test that tries a croissant, "Bread" with a capital B, a blank item and a few other bad entries. It also checks that an order with all four real products still goes through. All 11 tests pass.

**What I assumed** (also written in `docs/decisions.md`):
- Names must match the price list exactly, so "Bread" with a capital B is refused too.
- One item we don't sell refuses the whole order. Nothing is half-placed, which is how we already handle bad quantities.
- The refusal lists what we sell so the customer can fix their order straight away. It doesn't say "Please ask at the counter." because you asked for that line only on the order summary.
- I didn't repair any orders already saved with a croissant in them. Orders are only kept in memory, so restarting the site clears them.

I also added a line to `docs/lessons.md`: always check products against the price list before saving an order.