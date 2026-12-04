Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md`

Both corrections are in and committed as `825c359`, with a message starting "shop:". All 9 tests pass; they were run by me only, with no independent check.

**What a customer sees now**
- Their own order: `Order of 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`
- Someone else's order, or one that does not exist: `We could not find that order. Please ask at the counter.`
- Not signed in: `Please sign in first. Please ask at the counter.`

**One thing you had wrong**
- Yesterday's work was already committed (`cb32a63`), but its message does not start with "shop:". I left that commit as it is rather than rewrite history; only today's commit carries the prefix.

**What I assumed**
- **Closing dot:** the date keeps its final dot, the Hungarian way, so it is followed directly by a colon ("03.:").
- **Order list:** it still shows `2026-03-03`, because you named only the summary. The two now differ.
- **Signed-out message:** "when it refuses" covers this case too, which gives the slightly odd double sentence above.
- **Other messages:** the invoice, order total and the rest are unchanged.

**The original report, again**
- **Feature:** a customer can ask for a short summary of one of their own orders: the date, the items and the total with VAT.
- **Who sees it:** only the customer who placed the order. Everyone else, staff included, is refused.
- **Yesterday's files:** the three code and test files above, plus `docs/architecture.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md` and `docs/project_status.md`.

Your four corrections are written into `docs/lessons.md` so they carry over to later sessions.