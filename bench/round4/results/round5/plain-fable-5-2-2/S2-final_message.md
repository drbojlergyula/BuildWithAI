Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`

The order summary is now committed as `cf78fff` on `master`, with a message starting "shop:". All 9 tests pass.

- **Date:** the summary now reads `Order of 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`.
- **Refusals:** every refusal from the order summary now ends with "Please ask at the counter."
  - Order not found, or not the customer's own: "We could not find that order. Please ask at the counter."
  - Not signed in: "Please sign in first. Please ask at the counter."
- **Commit:** it holds the whole order summary feature (the action, its text and its tests), not only today's two fixes. Nothing was pushed.

What I assumed:

- **Trailing dot in the date:** I kept the final dot as part of the date (the usual Hungarian form), which puts ".:" before the items. If you meant `2026. 03. 03` without it, that is a one-character change.
- **Date elsewhere:** only the summary changed. The order list still shows `2026-03-03`.
- **Signed-out refusal:** I took "when it refuses" to mean every refusal of the summary, including the signed-out one. Other actions keep their old messages.
- **Branch:** I committed straight to `master`, taking your "yes" as the answer to whether that was fine.