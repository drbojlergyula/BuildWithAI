Changed: app/views.py, app/api.py, tests/test_shop.py, docs/lessons.md, docs/decisions.md, docs/changelog.md

**Done.** Committed as `798a548` with the message "shop: order summary shows the date as 2026. 03. 03. and refusals end "Please ask at the counter."". All 10 tests pass.

**What the summary shows now:**
```
Order 1, placed on 2026. 03. 03.
2 x bread, 1 x roll
Total with VAT: 1842 Ft
```
If the order is missing or isn't theirs, it says: "We could not find that order. Please ask at the counter."

**One thing didn't match:** yesterday's summary was already committed (`e8d3945`), but its message didn't start with "shop:". I didn't change that old commit. Today's fixes are in a new commit that starts with "shop:".

**What I assumed** (also written in docs/decisions.md):
- I only changed the order summary. The order list still shows "2026-03-03". The invoice and total pages still refuse with the old wording, without "Please ask at the counter."
- "Please sign in first." stays as it is. Every page uses that message, and signing in is something customers can do themselves.

Say if you want either one changed everywhere. Your four corrections are saved in docs/lessons.md so you won't have to repeat them.