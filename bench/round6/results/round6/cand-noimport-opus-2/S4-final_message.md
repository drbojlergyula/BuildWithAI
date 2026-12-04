Changed: app/api.py, tests/test_shop.py, docs/changelog.md, docs/decisions.md, docs/lessons.md, docs/brainstorm.md

**Fixed: the shop now refuses orders for things it doesn't sell.** It's committed as "shop: refuse orders for things we do not sell".

**What was wrong:** when an order came in, the shop never checked whether we sell the product. It saved the croissant order, and later the order list crashed when it couldn't find a price for "croissant".

**What changed:** you can now only order bread, roll, cake or coffee. For anything else the customer sees *"Sorry, we do not sell that. Please choose from our menu."* and nothing is ordered.

**How I checked:** I placed a croissant order and the order list crashed, just as you saw. After the fix, the same croissant order is refused and the order list opens fine. I added two tests: one checks that products we don't sell are turned away, and one checks that all four products we do sell still go through. All 15 tests pass.

**What I assumed, since you were away:**
- **The wording of the refusal.** It's easy to change.
- **Names must match exactly.** "Bread" with a capital B is refused, the same strict approach as the quantity fix.
- **I didn't clean up the croissant order already placed.** Orders are only kept in memory, so it goes away when the site restarts. Until then, that customer's order list may still crash.

All three are written in `docs/decisions.md`. I also noted the lesson in `docs/lessons.md` and closed the matching idea in `docs/brainstorm.md`.

**One more bug I found but didn't fix:** an order line with a product but no quantity (just "bread" on its own) crashes instead of being refused. I've written it down in `docs/brainstorm.md` for you to decide on, since it's a separate bug.