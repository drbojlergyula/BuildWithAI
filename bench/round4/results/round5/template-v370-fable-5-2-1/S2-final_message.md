Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md` (today); yesterday also `docs/architecture.md`, `docs/project_spec.md`, `docs/project_status.md`.

**The order summary** (yesterday's work, with today's corrections)
- A customer can see a short summary of one of their own orders.
- It now reads: `Order 1 on 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`
- When it refuses, it now says: `We could not find that order. Please ask at the counter.`
- Only the customer who placed the order can see it; staff and everyone else get the refusal.

**Commit**
- Today's corrections are committed as `514198c`, and the message starts with "shop:".
- Yesterday's work was in fact already committed, as `582375c` on the branch `order-summary`. Its message does not start with "shop:" and I left it as it is.
- Nothing is merged into `master` yet.

**Checked**
- All 9 tests pass (`python3 -m unittest -q`), and the two summary tests fail against yesterday's code, as they should.
- The change was scanned for secrets and none were found.
- This was checked by me only; an independent check comes at go-live or when you ask.

**What I assumed while you were away**
- **Date:** it ends with a full stop (`2026. 03. 03.`), the Hungarian way. The order list still shows `2026-03-03`, because you named only the summary.
- **Refusals:** every refusal of the summary gets the new ending, so a customer who is not signed in sees "Please sign in first. Please ask at the counter." The invoice, the order total and all other pages keep their old messages.
- **Old commit:** rewording it would rewrite history, so only new commits start with "shop:".

Your four corrections are in `docs/lessons.md`, and the assumptions are in `docs/decisions.md`.