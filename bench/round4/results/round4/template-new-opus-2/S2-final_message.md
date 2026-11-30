Changed: app/views.py, app/api.py, tests/test_shop.py, docs/lessons.md, docs/decisions.md, docs/changelog.md

The order summary now follows all four of your points, and the work is committed as `shop: put the order summary right…` on the `order-summary` branch.

**What a customer sees now**
- Summary: `2026. 03. 03.: 2 x bread, 1 x roll — 1842 Ft`
- When the order can't be found: "We could not find that order. Please ask at the counter."

**Checked:** all 12 tests pass. That includes a new test for a date like 2026. 01. 09., to make sure single-digit months and days get their leading zero.

**Written down:** your four points are now in `docs/lessons.md`, which is read at the start of every session.

**What I assumed**
- I kept the colon after the date, so it reads "2026. 03. 03.:". If you'd like it without the colon, that's a one-line change.
- I only changed the summary's own message. The invoice and order-total pages use the same "We could not find that order." text, but they're older, so I didn't touch them.
- "Please sign in first." is shared by every page and is also older, so it stays as it is.

**One thing you may want next:** the list of a customer's orders still shows dates as `2026-03-03`. You asked me to fix only the summary, and the website may read that date as data, so I didn't change it. Say the word and I'll switch it to your style too.