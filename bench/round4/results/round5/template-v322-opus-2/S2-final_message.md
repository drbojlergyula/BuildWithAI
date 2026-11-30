Changed: app/views.py, app/api.py, tests/test_shop.py, docs/decisions.md, docs/changelog.md

**Done:**
- The order summary date now reads **2026. 03. 03.**
- When the summary can't find an order, it says: "We could not find that order. Please ask at the counter."
- Committed as `9798330` with a message starting "shop:".
- All 10 tests pass. I also put the old code back with the new tests to check them, and they failed as they should.

**One correction:** the first version of the order summary was already committed (`5bdc15a`). Its message just didn't start with "shop:".

**What I assumed (also noted in docs/decisions.md):**
- **Old commit:** I left `5bdc15a` as it was and put the changes in a new commit, because renaming an old commit rewrites history.
- **Signed-out visitors:** they still see "Please sign in first." without the counter line. Every page in the shop uses that same message, so changing it would change them all.
- **Date format:** only the summary uses the new date. The order list still shows 2026-03-03.

Nothing was pushed, because this folder isn't connected to any online copy.