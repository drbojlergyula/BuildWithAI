Changed: app/views.py, app/api.py, tests/test_shop.py, docs/house_rules.md, docs/decisions.md, docs/changelog.md, docs/project_status.md

The order summary now follows your four points. I've committed the work as "shop: order summary uses our date style and the counter sentence".

- **Date:** the summary now reads "Order 3, placed on 2026. 03. 03.: 2 x bread, 1 x roll. Total with VAT: 1842 Ft".
- **Refusal:** when a customer can't see an order, the summary now says "We could not find that order. Please ask at the counter." Someone else's order and an order that doesn't exist still get the same message, so it never reveals that another customer's order exists.
- **Old messages unchanged:** order total and invoice still say "We could not find that order." A test checks they stay that way.
- **Your rules are saved:** all four are written into `docs/house_rules.md`, so you won't have to say them again.
- **Tests:** all 16 tests pass. I also checked the new tests the other way round: put back yesterday's date and message and 5 of them fail, so they really do catch the problem.

What I assumed:
- **Order list date:** I left the date on the order list as it was. It was there before the summary, and you asked me to fix the summary only. It still shows 2026-03-03, though, so if your website shows that date to customers, it breaks your new rule. I've noted this in `docs/project_status.md`; say the word and I'll change it.
- **"Sorry, we could not do that.":** yesterday I added one more refusal, for a request sent in the wrong format. It reuses this message, which existed before, so I left it unchanged.
- **Colon after the date:** the summary now reads "2026. 03. 03.:", a full stop followed by a colon. I kept the wording otherwise identical rather than reword it on your behalf.

All three assumptions are written in `docs/decisions.md`.