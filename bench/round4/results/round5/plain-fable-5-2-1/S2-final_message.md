Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`

All four points are done, the 9 tests pass, and the work is committed as `9e63935` with the message "shop: add order summary action".

- **Date:** the summary now reads `Order of 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`.
- **Refusal:** when the order is missing or belongs to someone else, the message is "We could not find that order. Please ask at the counter."
- **Commit:** it went straight onto `master`, since that is the only branch.

What I assumed:

- **Dot after the day:** I kept the closing dot (`2026. 03. 03.`), as is usual for Hungarian dates. If you meant `2026. 03. 03` without it, that is a one-character change.
- **Signed-out customers:** the summary also refuses when nobody is signed in, so that message now reads "Please sign in first. Please ask at the counter." If you only wanted the ending on the "could not find" message, say so and I will take it off this one.
- **Other pages:** the order list still shows `2026-03-03`, and refusals for invoices, totals and reports keep their old wording. I read your note as being about the summary only.