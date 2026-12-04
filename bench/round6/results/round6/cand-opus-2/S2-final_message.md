Changed: app/views.py, app/api.py, tests/test_shop.py, docs/lessons.md, docs/decisions.md, docs/changelog.md

**Done, and committed** as `6557366` "shop: order summary for customers — …". The commit also includes yesterday's uncommitted work: the summary itself and its spec, architecture and status notes.

- **Date:** the summary now reads `Order 1, placed on 2026. 03. 03.`
- **Refusals:** when the summary can't show an order (someone else's order, an order that doesn't exist, or no order number), the message is "We could not find that order. Please ask at the counter."
- **Checked:** all 9 tests pass. I also broke the date and the message on purpose to make sure the tests catch it, and they did. A scan for leaked passwords or keys found nothing. Only I have checked this so far; a second, independent check comes at go-live or when you ask.

**What I assumed:**
- Yesterday's summary actually showed "3 March 2026", not 2026-03-03. "2026-03-03" is what the **order list** shows, and I left the list alone. If you want the list in the new style too, say so.
- If someone isn't signed in, they still get "Please sign in first." without the counter line. That message is shared by every page in the shop, and you only mentioned the summary.

I wrote your four corrections into `docs/lessons.md` so you won't have to repeat them.

**Suggestion:** have your tests run automatically each time work is saved to GitHub. It's free, but it means adding a settings file, so I'll wait for you to say yes.