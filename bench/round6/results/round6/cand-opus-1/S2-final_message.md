Changed: app/views.py, app/api.py, tests/test_shop.py, docs/lessons.md, docs/decisions.md, docs/changelog.md

**Done**
- The summary date now reads `2026. 03. 03.`
- When the summary refuses, it says: "We could not find that order. Please ask at the counter."
- Committed as `4f1fbd4`, with a message that starts "shop:". All 10 tests pass.
- I added your four corrections to docs/lessons.md so you won't have to say them again.

**Worth knowing**
- Yesterday's summary was already committed, as `7b16e13` ("Add order_summary…"), but its message didn't start with "shop:". I put today's fixes in a new commit and left that one as it is. Rewriting it would mean changing history that's already saved.

**What I assumed (also in docs/decisions.md)**
- Only the summary changed. The order list still shows dates as 2026-03-03, and the invoice and order-total refusals stay the same.
- A customer who isn't signed in still sees "Please sign in first." That message is shared by every action, and signing in is the fix, so I left it alone.

Want either of those to change too? I can do it in a minute.