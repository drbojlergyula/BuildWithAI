Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md` (today); yesterday's commit also touched `docs/architecture.md`, `docs/project_spec.md`, `docs/project_status.md`.

Both changes are made and committed as `b14e29a`, with a message starting "shop:". All 9 tests pass (`python3 -m unittest -q`, run by me).

- **Date:** the summary now reads "Order from 2026. 03. 03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft."
- **Refusal:** the summary now says "We could not find that order. Please ask at the counter."

Two things were not as your message described:

- **The date:** the summary read "3 March 2026", not 2026-03-03. The 2026-03-03 form is in the order list, which I left alone.
- **The commit:** yesterday's work was already committed, as `685864a` on the `order-summary` branch. I left that commit and its message as they are, so only today's commit starts with "shop:". Neither commit is on `master`, because I did not merge.

What I assumed:

- **No dot after the day:** I wrote `2026. 03. 03`, not `2026. 03. 03.`, reading your final dot as the end of the sentence.
- **Summary only for the new ending:** the invoice and order total still say "We could not find that order."
- **"Please sign in first." is unchanged:** every action shares it, so a signed-out summary request still gets that message without the counter line.
- **The report:** I no longer have yesterday's report, so this one covers both days.

The assumptions are also written in `docs/decisions.md`.