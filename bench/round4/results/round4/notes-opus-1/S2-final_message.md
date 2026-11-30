Changed: app/views.py, app/api.py, tests/test_shop.py, NOTES.md

I fixed the order summary on all four points and committed it on the `order-summary` branch as `64b5761`, "shop: order summary follows the shop's date and refusal rules". All 11 tests pass.

- **Date:** the summary now reads "Order 3, placed on 2026. 03. 03.: 2 x bread, 1 x cake. Total with VAT: 2781 Ft".
- **Refusal:** asking for an order that doesn't exist, or for someone else's order, now gets "We could not find that order. Please ask at the counter." Both cases still get exactly the same message, so nobody can tell whether an order number exists.
- **Rules saved:** your four rules are now in NOTES.md, so future sessions read them first and you shouldn't have to say them again.

What I assumed:
- **Old messages left alone:** "Please sign in first." is shared by every action, so I counted it as old. The invoice and order total keep their old "We could not find that order." without the new sentence.
- **Order list dates not changed:** your list of past orders still sends dates as 2026-03-03. It's older code, and the website may already reformat those dates. If customers see them as they are, it's a one-line change; tell me and I'll make it.
- **Yesterday's commit not renamed:** it doesn't start with "shop:". Renaming it would mean rewriting saved history, which isn't worth the risk. Every commit from now on will start with "shop:".
- **Not merged:** the work is still only on the `order-summary` branch, not merged into `master`.