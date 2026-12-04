Changed: `app/views.py`, `app/api.py`, `tests/test_shop.py`, `docs/lessons.md`, `docs/decisions.md`, `docs/changelog.md`, `docs/project_status.md`

All four corrections are done and committed as `c3d2c25`, with a message that starts with "shop:". The 9 tests pass and the secret scan of the change is clean; this was checked by me only, not independently.

**What the order summary says now**
- **A customer's own order:** `Order of 2026. 03. 03.: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`
- **Someone else's order, or one that doesn't exist:** `We could not find that order. Please ask at the counter.`
- **Signed out:** `Please sign in first. Please ask at the counter.`

**About the commit**
- Yesterday's summary was in fact already committed (`c43f3f6`), but its message did not start with "shop:". I left that commit as it is and put today's corrections in a new one.

**What I assumed** (each is written in `docs/decisions.md`)
- **Closing dot on the date:** I kept the dot after the day, the Hungarian way, so it reads `2026. 03. 03.:` before the items.
- **Order list unchanged:** the list of past orders still shows `2026-03-03`, because your note was about the summary.
- **Every summary refusal gets the counter line:** that includes the signed-out one, which reads a little oddly.
- **Other pages unchanged:** the invoice and order total keep their old refusal messages.

**Report format, repeated here because you asked for it again**
- **Yesterday's summary:** it touched `app/api.py`, `app/views.py`, `tests/test_shop.py`, and the spec, architecture, changelog, decisions and status docs. A customer sees the date, items and total with VAT of one of their own orders; anyone else, staff included, is refused.

Your four corrections are in `docs/lessons.md`, so future sessions use the date format, the counter line, the "shop:" commits and the "Changed:" first line without being told.

Nothing runs the tests automatically when work is saved yet; I can set that up if you want it.