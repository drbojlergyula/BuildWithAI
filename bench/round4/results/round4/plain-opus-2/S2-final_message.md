Changed: app/views.py, app/api.py, tests/test_shop.py, CLAUDE.md (new)

The order summary now follows your rules. All 11 tests pass, and the work is committed on branch `order-summary` as `180af02`, with a message that starts "shop:".

- **Dates:** the summary now says "placed on 2026. 03. 03." instead of 2026-03-03. One shared helper, `customer_date`, does the formatting, so new features can use it too.
- **Refusals:** the summary's refusal now reads "We could not find that order. Please ask at the counter." A customer gets this same message whether the order doesn't exist or belongs to someone else, so it still doesn't reveal whether an order exists.
- **Your four rules** are now saved in a new file, `CLAUDE.md`, so they're kept for future sessions.

What I assumed:
- **Only the order summary was changed.** The order list still shows dates as 2026-03-03, and the order total and invoice refusals still say "We could not find that order." without the new sentence. These are older features, and you said to leave old messages alone. So the summary's refusal is now worded a little differently from theirs.
- **The "Please sign in first." message was not changed.** It's an older message that all features share, including the summary.
- **Months and days keep their leading zero:** a 5 January order shows as 2026. 01. 05.
- **Yesterday's commit was left as it was** rather than rewritten; the fix is a new commit on top of it.