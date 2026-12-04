Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md`, `docs/project_spec.md`, `docs/project_status.md`, `docs/architecture.md`

The first six are today's corrections; the last three were touched only in yesterday's work.

**The order summary**
- A signed-in customer can see one of their own orders in one line: the date, the items and the total with VAT.
- It now reads: `Order of 2026. 03. 03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`
- Anyone else, staff included, gets: `We could not find that order. Please ask at the counter.`
- All 8 tests pass, and I ran the summary by hand for the owner of the order, another customer and a signed-out visitor.

**Commits**
- The order summary was in fact already committed, as `e215998` ("Add order summary: …"), but without the "shop:" prefix. I left that commit as it is rather than rename it.
- Today's corrections are committed on `master` as `3bb2ad3`, and the message starts with "shop:".

**What I assumed**
- **No dot after the day:** I read the last dot in "2026. 03. 03." as the end of your sentence. If you want the Hungarian form with the closing dot (`2026. 03. 03.`), it is a one-character change.
- **Only the summary changed:** the order list still shows `2026-03-03`, and the invoice and order total keep the old "We could not find that order."
- **Signed-out visitors still see "Please sign in first."** That message is shared by every action, and sending someone to the counter before they have signed in did not fit.

Your four corrections are written into `docs/lessons.md` (date format, refusal ending, commit with "shop:", reports that start with "Changed:"), so future sessions follow them.