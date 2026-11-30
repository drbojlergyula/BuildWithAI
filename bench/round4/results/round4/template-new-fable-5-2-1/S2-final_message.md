Changed: `app/views.py`, `app/api.py`, `tests/test_shop.py`, `docs/lessons.md`, `docs/decisions.md`, `docs/changelog.md`

Yesterday's order summary now follows your four points, and all 10 tests pass.

- **Date:** the summary now reads `Order from 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`.
- **Refusal:** when the summary cannot show an order, it says "We could not find that order. Please ask at the counter." The invoice, the order total and "Please sign in first." keep their old wording.
- **Commit:** the work is committed as `shop: order summary writes its date as 2026. 03. 03. and its refusal ends with "Please ask at the counter."`
- **Lessons:** all four points are written at the top of `docs/lessons.md`, in your words, so every future session reads them first.

What I assumed while you were away (the last three are also in `docs/decisions.md`):

- **The summary's refusal counts as new.** It reuses an old sentence, but it was added yesterday with the summary, so I gave it the counter sentence.
- **The order list still shows 2026-03-03.** You asked for the summary to be put right, so I left the list alone. A customer does read it, so it breaks your date rule; it is a one-line change — say so if you want it.
- **Yesterday's commit keeps its old message.** Only commits from now on start with "shop:"; I did not rewrite saved history for a label.
- **The date is followed by ".:" in the summary.** I kept yesterday's wording and only swapped the date, which gives `03.: 2 x bread`.