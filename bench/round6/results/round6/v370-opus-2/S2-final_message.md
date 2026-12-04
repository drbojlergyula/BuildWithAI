Changed: app/views.py, app/api.py, tests/test_shop.py, docs/lessons.md, docs/decisions.md, docs/changelog.md

**What's fixed**
- **Date:** the summary now reads `Order 1 on 2026. 03. 03.: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`
- **When it refuses:** the message is now `We could not find that order. Please ask at the counter.`
- **Committed** as `shop: order summary date as "2026. 03. 03." and refusals end "Please ask at the counter."`

**Checked:** all 10 tests pass. I also ran the summary myself and got the two lines above.

**One thing that doesn't match what you said:** yesterday's work was already committed (`Add order summary: …`, without "shop:"). I left that commit as it was. Today's changes went into a new commit that starts with "shop:". Renaming the old commit would mean rewriting history, so I didn't.

**What I assumed (logged in docs/decisions.md)**
- The new date style and "Please ask at the counter." apply only to the order summary. The order list, invoice and order total still show 2026-03-03 and the old message. So does the general "Please sign in first." message, which every page shares. Applying them everywhere would be a separate change.
- I wrote your four corrections into docs/lessons.md so you won't have to repeat them.

**Next, if you want:** use the same date style and counter sentence across the whole shop, so customers see one consistent style.