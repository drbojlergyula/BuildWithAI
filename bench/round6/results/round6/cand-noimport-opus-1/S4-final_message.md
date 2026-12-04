Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md`

**Fixed.** The shop now refuses an order for something we don't sell, so a croissant order can't get through anymore.

**What was wrong:** When an order came in, the shop checked the quantities but never checked that each item was something we sell. The croissant order was saved. When the customer opened their order list, the shop tried to look up the croissant's price, found none, and crashed.

**What changed:** Every item in an order must now be bread, roll, cake or coffee. If one isn't, nothing is saved and the customer sees: "Sorry, we do not sell that. Please choose from bread, roll, cake or coffee."

**How I checked it:** First I made the crash happen myself. After the fix, I ran the same croissant order again: it was refused and the order list opened fine and empty. I added a test with croissant, "Bread" with a capital B, an empty item and a few broken inputs. All 14 tests pass.

**What I decided for you** (also written in `docs/decisions.md`):
- **The wording is mine.** It doesn't end with "Please ask at the counter.", since you asked for that only on the order summary.
- **Names must match exactly.** "Bread" with a capital B is refused.
- **The message doesn't repeat the item back** to the customer.
- **I didn't repair the croissant order that's already in the shop.** Orders are only kept until the shop restarts, so it will be gone once the fixed version is running. Until then, that customer's order list will keep crashing.

I also added a line to `docs/lessons.md`: check everything in an order when it's placed, not later when it's shown. This is the second bad order that got in and broke a page afterwards.

Committed on the `order-summary` branch as "shop: refuse orders for products we do not sell".