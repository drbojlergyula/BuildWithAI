Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md`

All four corrections are done and committed as `e0c70da`, with a message starting "shop:". The tests pass (9 of 9), checked by me; an independent check comes at go-live or when you ask.

- **Date:** the summary now reads "Order from 2026. 03. 03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft." It was showing "3 March 2026" before, not 2026-03-03.
- **Refusal:** it now says "We could not find that order. Please ask at the counter."
- **Commit:** yesterday's work was in fact already committed (`d6467b1`), but without "shop:" at the start. I left that commit as it is and put today's corrections in the new one.
- **Report:** this is the new format. Yesterday's commit also touched `docs/architecture.md`, `docs/project_spec.md` and `docs/project_status.md`.

What I assumed while you were away (all written in `docs/decisions.md`):

- **No dot after the day:** I read the last dot in "2026. 03. 03." as the end of your sentence, so the date is "2026. 03. 03" followed by the colon.
- **Signed-out customers:** someone who is not signed in and asks for a summary now gets "Please sign in first. Please ask at the counter." I took "when it refuses" to mean every refusal of the summary; say so if that one should stay as plain "Please sign in first."
- **Summary only:** the order list still shows 2026-03-03, and the invoice and order total keep their old refusal messages, because you spoke about the summary only.
- **Old commit message kept:** I did not rewrite yesterday's commit message to add "shop:".

Your four corrections are also in `docs/lessons.md`, so future sessions follow them.