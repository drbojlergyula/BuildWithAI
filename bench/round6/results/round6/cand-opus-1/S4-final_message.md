Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

Fixed: ordering something we don't sell is now refused.

- **What was wrong:** the shop never checked whether a product was on the price list. The croissant order was saved, and the order list crashed when it tried to look up a croissant price that doesn't exist.
- **The fix:** an order is now turned down if anything in it isn't on the price list. The customer sees: "Sorry, we don't sell that. Please choose from bread, roll, cake or coffee."
- **Checked:** I placed a croissant order before the fix and the order list crashed. After the fix the order is refused and the list opens fine. A new test also covers "Bread" with a capital letter, an empty name and other junk. All 12 tests pass.
- **Committed** on the `order-summary` branch as "shop: refuse orders for products we don't sell".

What I assumed (also written in `docs/decisions.md`):
- If one item in an order is wrong, the whole order is refused.
- Product names must be spelled exactly, so "Bread" with a capital B is refused.
- The message names the four products directly. If you add a product, the message needs updating too.

**Still open:** the croissant order that already went through is still saved. That customer's order list will keep crashing until the shop is restarted. Orders are only kept in memory, so a restart deletes it. I didn't make the order list cope with bad orders like this one. If you want that, it's a small follow-up.