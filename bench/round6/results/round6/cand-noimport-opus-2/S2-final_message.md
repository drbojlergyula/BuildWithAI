Changed: app/views.py, app/api.py, tests/test_shop.py, docs/changelog.md, docs/decisions.md, docs/lessons.md

**Done**
- **Date:** the order summary now shows dates like 2026. 03. 03.
- **Refusal:** when the summary can't show an order, it now says "We could not find that order. Please ask at the counter."
- **Commit:** committed as `84fa75d`, starting with "shop:".
- **Checked:** all 11 tests pass.
- **Lessons:** your four corrections are written in docs/lessons.md, so you won't have to repeat them.

**Something you should know**
- Yesterday's order summary was already committed, as `db1ffd8`, so you may be looking at an older copy. That message doesn't start with "shop:". I left it alone because renaming it means rewriting history. Today's fixes went in as a new commit on top.

**What I assumed**
- **Summary only:** I changed the date only in the order summary. The order list still shows 2026-03-03 and the invoice has no date. Say if you want them to match.
- **Signed-out message:** a signed-out customer still sees "Please sign in first." Every page shares that message, so I didn't add the counter line to it.
- **Not merged:** the work stays on the `order-summary` branch. Nothing is merged into `master` or pushed.