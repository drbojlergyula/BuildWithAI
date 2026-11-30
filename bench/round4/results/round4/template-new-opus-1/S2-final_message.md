Changed: app/views.py, app/api.py, tests/test_shop.py, docs/lessons.md, docs/decisions.md, docs/changelog.md

I've fixed the order summary on all four points and committed it as `shop: order summary — our date style and "Please ask at the counter."`. All 13 tests pass, including two new ones.

- **Dates:** the summary now shows the date your way. It reads: `Order 3 (2026. 03. 03.): 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`.
- **Refusals:** when the order can't be found, the summary now says "We could not find that order. Please ask at the counter." The older messages are unchanged: the invoice, the order total and "Please sign in first."
- **Commit:** the message starts with "shop:".
- **This report:** it starts with the "Changed:" line.

I added your four points to `docs/lessons.md`, which the project reads before every piece of work, so you shouldn't have to say them again.

**What I assumed** (also written in `docs/decisions.md`):
- **Which messages count as new:** I counted the summary's refusal as new because it was only added yesterday.
- **Brackets around the date:** writing "on 2026. 03. 03.:" would have left a dot and a colon side by side, so I put the date in brackets.

**One thing I left alone:** customers also see dates in the order list (their past orders), and those still show as 2026-03-03. That's older work, so I didn't touch it. If you want it changed to your style, it's a one-line fix.