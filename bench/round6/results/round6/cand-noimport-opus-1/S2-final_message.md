Changed: app/views.py, app/api.py, tests/test_shop.py, docs/lessons.md, docs/decisions.md, docs/changelog.md

**What's different now**
- **Date:** the summary shows `Order 3, 2026. 03. 03.: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`
- **Refusal:** if it can't show the order, it now says `We could not find that order. Please ask at the counter.`
- **Commit:** it's committed as `61e5868`, and the message starts with `shop:`
- **Tests:** all 12 pass.

**About the commit**
- Yesterday's work had actually been committed already (`c6ee962`), but the message didn't start with "shop:".
- You said yes in advance, so I merged today's fixes into that commit and gave it the new "shop:" message. Now one commit holds the whole order summary.
- This branch was never pushed anywhere, so the change affects only this folder. If you ever need the old commit, git still has it as `c6ee962`.

**What I assumed** (also written in docs/decisions.md)
- I changed only the order summary. The order list, invoice and order total still show dates as 2026-03-03, and their messages don't mention the counter.
- When someone isn't signed in, the message is still just "Please sign in first." Every page shares that message, and "ask at the counter" doesn't help someone who only needs to sign in.

All four of your corrections are now in docs/lessons.md, so you won't have to repeat them.