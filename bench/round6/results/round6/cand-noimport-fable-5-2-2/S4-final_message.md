Changed: `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md` — no shop code.

**I could not reproduce this bug: the code in this folder already refuses a croissant order.** This morning's fix for the -2 rolls also refuses anything we do not sell, with "Sorry, we do not sell one of the items in your order." Nothing is saved, and the order list opens normally afterwards.

- **Most likely cause:** the website is still running the code from before this morning's fix. I could not check that from this folder.
- **What you need to do:** restart the website with the current code. That also clears the bad croissant order, because orders are only kept in memory.
- **What I added:** a test for exactly your case (order a croissant, then open the order list). All 11 tests pass, and it is committed as `f1eb4bc`.

Assumptions, written in `docs/decisions.md`:
- The croissant order was placed before this morning's fix reached the website.
- I did not change the order list to survive a bad order that is already saved, since none can be saved now and you asked only for the refusal.

If the website is already on the current code and this still happens, tell me exactly what the customer typed or tapped, because then the order is arriving by a route I cannot see here.