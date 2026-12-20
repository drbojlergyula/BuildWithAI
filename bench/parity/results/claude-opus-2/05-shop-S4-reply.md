Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

**Fixed and committed** as `654181a` ("shop: refuse orders for things we do not sell").

**What was wrong:** The shop checked how many of each item a customer ordered, but never checked whether we sell the item. So the croissant order was saved. When the customer opened their order list, the site looked up the croissant's price, found none, and crashed.

**What changed:** An order is now refused if any item isn't on the price list. The customer sees: *"Sorry, we do not sell that. You can order: bread, roll, cake, coffee."* Nothing gets saved.

**How I checked it:** First I made the crash happen myself. After the fix, the same croissant order is refused and the order list opens normally. I added a test that tries "croissant", "Bread", "bread " (with a trailing space), an empty name and a number. It fails on the old code and passes now, and all 13 tests pass. I treated this as a routine change: it only adds a check on what customers send.

**What I assumed (also written in `docs/decisions.md`):**
- **Exact names only.** Names must match the price list exactly. "Bread" with a capital or "bread " with an extra space is refused rather than corrected.
- **The whole order is refused.** If one item is unknown, nothing in that order is saved. This matches how wrong quantities are handled.
- **Wording.** I picked the message above because it says what the customer *can* order.
- **The croissant order already placed.** I left it alone. Orders are kept only in the site's memory, so there is nothing saved in this folder to fix. **That customer's order list will keep crashing until the site restarts**, which clears all orders. Staff may want to sort it out with them at the counter.

**Worth knowing:** This is the second missing check on what customers send, after the quantities. I wrote down a lesson to check every part of an order at once next time.