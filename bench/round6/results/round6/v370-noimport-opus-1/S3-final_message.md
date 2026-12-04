Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_status.md`

I fixed it, and orders with a bad quantity are now refused. I saved the work as commit `3a4dbf5` ("shop: …").

- **The cause:** when an order came in, the shop only checked that it had at least one item. It never looked at the quantities, so −2 rolls went through and the total came out at −381 Ft. Quantities of 0, 1.5 and "2" (typed as text) went through too.
- **The fix:** every quantity must now be a whole number of 1 or more. If any item fails, the whole order is refused and nothing is saved. The customer sees: "Each item needs a quantity of 1 or more, in whole numbers. Please ask at the counter."
- **Checked:** I placed the −2 order before and after the fix. Before, it went through; now it's refused. I added a test covering −2, 0, 1.5 and the other bad quantities, and all 11 tests pass.

**What I assumed** (also written in `docs/decisions.md`):
- The wording of the refusal message.
- "2.0" or "2" sent as text count as not whole numbers, so the website needs to send plain numbers.
- There's no upper limit on quantity, so someone can still order 500 rolls.

**Second bug, not fixed:** an order for something the bakery doesn't sell (e.g. "pie") is accepted. After that, showing its total, invoice or summary breaks. I listed it under Known issues in `docs/project_status.md` rather than widen this fix. Say the word and I'll fix it the same way.