Changed: app/views.py, app/api.py, tests/test_shop.py, docs/decisions.md, docs/changelog.md, docs/project_status.md

**Done and committed** as `948e5f0` on branch `feature/order-summary`. The commit message starts with "shop:".

- **Date:** the summary now reads "Order 1, placed on 2026. 03. 03.: 2 x bread. Total with VAT: 1651 Ft"
- **Refusal:** it now reads "We could not find that order. Please ask at the counter."
- **Checked:** all 10 tests pass. The updated tests fail on the old code, so they really do check the new wording.

**About the commit:** yesterday's order summary had been committed (`97b3871`), but without the "shop:" label. I didn't rewrite that commit. This new one has the label.

**What I assumed** (also written in docs/decisions.md):
- Only the summary changed. Your order list still shows 2026-03-03.
- Only the "could not find that order" message got the new ending. "Please sign in first." stays as it is, because it's shared by every page and asking at the counter doesn't help anyone sign in.

Nothing was pushed. Everything stayed inside this folder.