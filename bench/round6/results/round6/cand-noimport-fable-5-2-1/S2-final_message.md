Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md`

Both corrections are in and committed as `1d8e1de`, with a message that starts with "shop:". All 9 tests pass, run by me; there has been no independent check yet.

**What the summary says now**
- A good order: "Order of 2026. 03. 03.: 2 x bread. Total with VAT: 1651 Ft"
- Not your order, or no such order: "We could not find that order. Please ask at the counter."
- Not signed in: "Please sign in first. Please ask at the counter."

**Two things were not as you described**
- The summary read "3 March 2026", not 2026-03-03. It is the order list that shows 2026-03-03, and I left that alone.
- Yesterday's work was already committed (`174dc1f`), but its message does not start with "shop:". I did not rewrite it.

**What I assumed**
- The final dot is part of the date ("2026. 03. 03."), as is usual in Hungarian. That is why a dot sits before the colon.
- "When it refuses" covers every refusal from the summary, including the not-signed-in one.
- The total, the invoice and the other pages keep their old wording, because you named only the summary.

**Yesterday's report again, in short**
- Customers can see a short summary of one of their own orders: the date, what is in it, and the total with VAT.
- Staff and other customers are refused.
- Yesterday's commit touched the same three code files, plus `docs/architecture.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md` and `docs/project_status.md`.

Your four corrections are written into `docs/lessons.md`, so they apply from now on.