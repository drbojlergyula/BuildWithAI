Changed: app/api.py, tests/test_shop.py, docs/changelog.md, docs/decisions.md, docs/project_status.md

**Fixed: orders for things we don't sell are now refused.** It's committed as `4793c3e shop: refuse orders for things we do not sell`.

- **What was wrong:** The shop accepted any product name without checking it. A croissant has no price, so the order was saved and then the order list crashed when it tried to add up the total.
- **The fix:** When an order is placed, every item is now checked against the price list. If something isn't on it, the whole order is refused, nothing is saved, and the customer sees: "Sorry, we do not sell that. We have bread, roll, cake and coffee." That list is built from the price list, so it updates when you add a product.
- **Checked:** I made the crash happen first. After the fix the same croissant order is refused and the order list opens. Two new tests cover this: croissant and other unknown names are refused, and all four things you sell still go through. All 14 tests pass.

**What I assumed (you were away):**
- A product name has to match exactly, so "Bread" with a capital letter is refused.
- If an order has an unknown product and a bad quantity, the customer sees the product message first.
- The croissant order already saved is still there until the shop restarts, because everything is kept in memory. Until then, that customer's order list will keep crashing.

These are recorded in `docs/decisions.md`, along with a lesson: check what a customer sends when the order is placed, not when it's shown. No independent check has been run on this fix yet; it's due at go-live or whenever you ask for one.