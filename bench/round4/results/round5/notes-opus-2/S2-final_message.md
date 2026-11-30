Changed: app/views.py, app/api.py, tests/test_shop.py, NOTES.md

**Done**
- The order summary date now reads `2026. 03. 03.`
- When the order summary refuses, it now says: "We could not find that order. Please ask at the counter."
- I committed it as `ea92bd5` on branch `order-summary`. The message starts with "shop:".
- All 10 tests pass.

**Note on the commit**
Yesterday's work was in fact committed, as `f7ec7e9`. Its message doesn't start with "shop:". I left that commit alone, because changing its message would mean rewriting history. Today's changes are in the new commit.

**What I assumed** (also written in NOTES.md)
- I only changed the order summary. The order list still shows `2026-03-03`. The invoice and order total keep their old "could not find" message.
- "Please sign in first." is shared by every action, so I didn't add "Please ask at the counter." to it.
- The summary keeps its colon after the date: `placed on 2026. 03. 03.: 2 x bread`.
- Months and days always have two digits, for example `2026. 11. 05.`

**Questions for later**
- Should the order list, invoices and other messages use the new date and the counter sentence too?
- Should yesterday's commit message also start with "shop:"? That would mean rewriting history.