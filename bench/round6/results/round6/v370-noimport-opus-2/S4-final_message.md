Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

The croissant bug is fixed. Ordering something we don't sell is now refused, and the change is committed as "shop: refuse orders for things we do not sell".

**What was wrong:** The shop checked how many of each item a customer ordered, but never checked whether we sell the item. The croissant order was saved without a price. The site only noticed when it tried to add up the total for the order list, and that's why it crashed.

**What changed:** Every item in an order is now checked against our price list before the order is saved. If any item isn't something we sell, the whole order is refused, nothing is saved, and the customer sees:

> Sorry, we do not sell that. You can order bread, roll, cake or coffee.

The list of products comes from the price list, so it will stay correct when you add something new.

**How I checked it:** First I made the crash happen myself: I placed a croissant order and opening the order list failed. After the fix, the same croissant order is refused and the order list opens normally. I added a test that tries several things we don't sell (croissant, "Bread" with a capital B, a blank name) and confirms that bread, roll, cake and coffee still go through. All 12 tests pass.

**What I assumed (all written down in `docs/decisions.md`):**
- **Wording:** The refusal wording is my own. It doesn't repeat what the customer typed. It also doesn't end with "Please ask at the counter.", because the customer can fix the order themselves.
- **Spelling:** Names must match exactly, so "Bread" is refused rather than corrected. This matches how quantities are already handled and is easy to relax later.
- **The croissant order already placed:** I didn't repair it. Orders are only kept in memory, so it disappears when the shop restarts. Until then, that customer's order list will still crash, so a restart clears it.

This is the same bug I noted last time with "bagel" as the example, so that note is now resolved.