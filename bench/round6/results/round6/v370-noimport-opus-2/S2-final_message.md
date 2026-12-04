Changed: app/views.py, app/api.py, tests/test_shop.py, docs/lessons.md, docs/decisions.md, docs/changelog.md

**Done.** It's committed as `457f35a` on branch `order-summary`, and the message starts with "shop:".

- **Date:** the summary now reads `Order 1 on 2026. 03. 03.`
- **Refusal:** it now reads "We could not find that order. Please ask at the counter."
- **Checked:** all 10 tests pass. I also ran the summary directly and saw the new date and message.

**One correction:** yesterday's work was committed, as `ffce526` ("Add order summary…"). It just didn't start with "shop:". I left that message alone, because rewriting a saved commit is riskier than adding a new one.

**What I assumed** (also in docs/decisions.md):
- The new date style is on the summary only. Your order list still shows 2026-03-03.
- "Please sign in first." is unchanged. Every page shares it, and it asks the customer to sign in, not to go to the counter.

I added your four corrections to docs/lessons.md so you won't have to repeat them.

**If you want more:** I can use the new date style in the order list too, or reword the old commit to start with "shop:". Just say which.