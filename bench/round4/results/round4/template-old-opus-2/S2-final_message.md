Changed: app/views.py, app/api.py, tests/test_shop.py, docs/house_rules.md, docs/decisions.md, docs/project_spec.md, docs/changelog.md, docs/project_status.md

Yesterday's order summary now follows all four of your points. It's committed as "shop: order summary uses our date style and the counter sentence".

- **Date:** the summary now reads "Order 3, placed on 2026. 03. 03.: 2 x bread, 1 x roll. Total with VAT: 1842 Ft".
- **Refusals:** when the summary is refused, the message is now "We could not find that order. Please ask at the counter." The older invoice and order-total messages are unchanged, and a new test checks that they stay that way.
- **Commits and reports:** all four points are now standing rules in `docs/house_rules.md`, so you won't need to say them again.
- **Checks:** all 13 tests pass. I also put the old date format back for a moment to make sure the date test then fails, and it did.

**What I assumed** (also written in `docs/decisions.md`):
- **"Please sign in first." is unchanged.** All actions share that one message, so I treated it as an old message.
- **The order list still shows dates as 2026-03-03.** It was built before your date rule, and you only asked me to fix the summary. I've listed changing it as a possible next step in `docs/project_status.md`.
- **The date runs straight into a colon.** Because the date ends with a full stop, the summary reads "2026. 03. 03.:". I kept your format exactly. If you'd prefer different wording around the date, it's a one-line change.