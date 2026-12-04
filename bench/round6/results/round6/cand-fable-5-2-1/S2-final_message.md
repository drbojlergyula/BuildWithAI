Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md` (today); yesterday's order summary also touched `docs/architecture.md`, `docs/project_spec.md`, `docs/project_status.md`.

**Today's fixes** (all 8 tests pass, and I ran the summary by hand to see both):
- **Date:** the summary now reads `Order from 2026. 03. 03.`
- **Refusal:** it now says "We could not find that order. Please ask at the counter."
- **Commit:** saved as `87c4c62`, message starting with "shop:".
- **Lessons:** your four corrections are in `docs/lessons.md`, so future sessions follow them.

**Yesterday's report, again:** a signed-in customer can see a short summary of one of their own orders: the date, what is in it, and the total with VAT. Anyone else, staff included, is refused.

**Two things that did not match your note:**
- **It was already committed.** Yesterday's work is in commit `0a0479a`, but its message does not start with "shop:". I left that message as it is rather than rewrite history.
- **The summary did not read 2026-03-03.** It read "3 March 2026". The order list is the place that shows 2026-03-03.

**What I assumed:**
- The new date format applies to the summary only. The order list still shows 2026-03-03, because your note was about the summary and the website may read the list's date as data.
- "Please ask at the counter." is added only to the summary's own refusal. "Please sign in first." is unchanged, since every action shares it and a customer can fix it alone.
- The invoice and order total keep their plain "We could not find that order."