Changed: app/views.py, app/api.py, tests/test_shop.py, NOTES.md

I fixed yesterday's order summary to follow your four points and committed it as `592d3ab shop: order summary uses customer date format and counter sentence`. All 11 tests pass.

- **Date:** the summary now says "Order 3 on 2026. 03. 03.: 2 x bread, 1 x roll. Total with VAT: 1842 Ft". I added one small helper for this, `customer_date`, which new work can reuse.
- **Refusal:** if the order can't be shown, the message is now "We could not find that order. Please ask at the counter."
- **Your rules:** all four are written in NOTES.md, which is read at the start of every session, so you shouldn't need to say them again.

What I assumed:
- The summary's refusal counts as a new message, since the summary itself is new. Its first sentence is the same as the old order-total and invoice messages, but I left those two old messages as they are.
- The "Please sign in first." message is an old one shared by every action, so I didn't change it.
- I only fixed the order summary. The order list shown to customers still has dates like 2026-03-03. I left it because it's older work outside this task, and the website may already change the date format before customers see it. If customers see that date as it is, it should be changed too. This is listed as an open question in NOTES.md.