Changed: app/views.py, app/api.py, tests/test_shop.py, docs/changelog.md, docs/decisions.md, docs/lessons.md

**Done.** All 10 tests pass, and the work is committed as `af3ce4e` on the `order-summary` branch.

- **Date:** the summary now reads `Order 1, 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`
- **Refusal:** if the order isn't found or belongs to someone else, the message is now "We could not find that order. Please ask at the counter."
- **Commit:** the message starts with "shop:"
- **Lessons:** your four corrections are now in `docs/lessons.md`, so you won't have to give them again.

**What I assumed** (also written in `docs/decisions.md`):
- **Yesterday's work was already committed** as `079025d`, but its message didn't start with "shop:". I left that commit as it was and put today's changes in a new commit. I didn't rewrite the old one, because changing past commits is hard to undo.
- **Only the summary changed.** The order list still shows dates as 2026-03-03.
- **"Please sign in first." was not changed.** Every page in the shop uses that message, not just the summary. Adding "Please ask at the counter." would change it everywhere. Tell me if you want that.