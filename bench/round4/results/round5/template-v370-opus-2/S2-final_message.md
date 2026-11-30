Changed: app/api.py, app/views.py, tests/test_shop.py, docs/lessons.md, docs/changelog.md, docs/decisions.md, docs/project_status.md

**Done**
- The order summary date now reads **2026. 03. 03.**
- When the summary refuses, the message ends with **"Please ask at the counter."**
- Committed as `c73c717`, message starts with **"shop:"**.
- I added your four corrections to `docs/lessons.md` so I don't repeat these mistakes.

**About the commit**
Yesterday's summary was committed after all, as `0178f7a`, but the message didn't start with "shop:". I left that one alone, because changing it would mean rewriting history.

**Checks**
- All 13 tests pass.
- With the old code put back, 5 of them fail, so the tests do catch these changes.
- No passwords or keys are in the change.
- I ran these checks myself. An independent check comes at go-live, or sooner if you ask.

**What I assumed** (also written in `docs/decisions.md`)
1. The new date format is only in the order summary. Your order list still shows 2026-03-03.
2. A signed-out customer also gets the ending, so they see: "Please sign in first. Please ask at the counter."
3. Refusals everywhere else are unchanged.

**Still open**
Ordering an unknown product or a negative quantity still breaks the totals. That needs your decision, and `/fix-bug` is the next step.