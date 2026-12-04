Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_status.md`

Fixed. Ordering something we don't sell is now refused, and the crash can't happen any more.

- **What went wrong:** the shop saved the croissant order without checking our product list. When the order list worked out the total, there was no croissant price, so it crashed. The same order would also have broken the order total, the invoice and the summary.
- **The fix:** before saving, the shop checks every item against the price list (bread, roll, cake, coffee). If any item isn't on it, the whole order is refused and nothing is saved. The customer sees: "Sorry, we do not sell one of the items in your order. Please ask at the counter."
- **How I checked:** I placed a croissant order and saw the crash. After the fix, the same order is refused and the order list opens normally. I added a test that tries croissant, pie and other bad items, and confirms all four real products still go through. All 12 tests pass.
- **Saved:** committed as "shop: refuse orders for products the bakery does not sell". I also marked the "unsold product" known issue as fixed on the status page.

What I assumed (also written in `docs/decisions.md`):
- Product names must match the list exactly, so "Bread" with a capital letter is refused. The website has to send the names as they appear on the list.
- The message doesn't name the product. That avoids showing customers whatever odd text the website might send.
- I didn't repair any croissant order that's already saved. Orders only live in memory, so restarting the shop clears it.