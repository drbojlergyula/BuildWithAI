Changed: app/views.py, app/api.py, tests/test_shop.py, docs/lessons.md, docs/decisions.md, docs/changelog.md

All 4 fixes are done and committed as `f669b1f`.

**What the summary shows now**
- An order: `Order 1 on 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`
- When it can't find an order: `We could not find that order. Please ask at the counter.`

All 10 tests pass, and I checked the output above by running it.

**The commit**
- The message starts with "shop:".
- Yesterday's summary had actually been committed already, as `a085cc8`. Its message doesn't start with "shop:". I left it alone, because changing an old commit means rewriting the history.

**What I assumed**
- **Date:** I only changed the summary. The order list still shows 2026-03-03.
- **Refusal:** "Please ask at the counter." is only added when the summary can't find the order. If you're signed out, you still get just "Please sign in first." That message is shared by every page, and the counter can't sign you in.
- **Colon after the date:** It now reads "2026. 03. 03.:" with a full stop before the colon. I kept your format exactly.

I also saved your four corrections to `docs/lessons.md`, so you won't need to give them again.