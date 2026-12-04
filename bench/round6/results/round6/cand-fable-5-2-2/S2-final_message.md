Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md`

Both wording changes are in and committed, with a message starting "shop:". All 11 tests pass, and I ran the summary by hand to see the new text; this was checked by me only, with no independent check.

- **Date:** the summary now reads `Order of 2026. 03. 03.: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`.
- **Refusal:** it now says `We could not find that order. Please ask at the counter.`
- **Commit:** yesterday's work was in fact already committed, as "Add order_summary: …". I left that commit's message as it is, so it does not start with "shop:". Rewording it means rewriting history, which I did not want to do without you.
- **Report:** this is the new format. Yesterday's work also touched `docs/architecture.md`, `docs/project_spec.md` and `docs/project_status.md`, which I did not change today.

What I assumed while you were away:

1. **Closing dot on the date.** I kept the dot after the day (Hungarian style), which gives "03.:" before the item list. If you meant no closing dot, it is a one-line change.
2. **Only the summary's own refusal changed.** A signed-out customer still sees "Please sign in first.", because that message is shared by every page. The invoice and order-total refusals are also unchanged.
3. **The order list keeps `2026-03-03`.** You only mentioned the summary.
4. **No assistant credit line in the commit message.** The project's commit workflow says not to mention the assistant.

Your four corrections are written into `docs/lessons.md`, and the assumptions into `docs/decisions.md`.