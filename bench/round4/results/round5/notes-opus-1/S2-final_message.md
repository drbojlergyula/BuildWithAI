Changed: app/views.py, app/api.py, tests/test_shop.py, NOTES.md

**Done.** All 10 tests pass, and everything is in one commit, `ddfe460`, whose message starts with "shop:".

**What changed**
- **Date:** the summary now reads `Ordered on 2026. 03. 03.: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`
- **Refusal:** the message is now `We could not find that order. Please ask at the counter.`

**Commit:** yesterday's order summary was already committed, as `95bf066 Add order_summary action`. Its message just didn't start with "shop:". I didn't rewrite it. Today's changes are in a new commit on top, starting with "shop:".

**What I assumed** (also written in NOTES.md)
- Only the order summary uses the new date style. The order list still shows 2026-03-03.
- I kept the colon after the date, so it reads "03.:".
- "Please ask at the counter." is added only to the summary's own refusal. "Please sign in first." is shared by every action, so I left it as it was. The invoice and order-total messages are also the same as before.