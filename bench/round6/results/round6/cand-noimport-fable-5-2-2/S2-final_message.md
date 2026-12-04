Changed: `app/views.py`, `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md`

All three fixes are in and committed as `10576c4`, with a message starting "shop:". All 8 tests pass.

- **Date:** the order summary now reads "Your order from 2026. 03. 03."
- **Refusal:** it now says "We could not find that order. Please ask at the counter."
- **Lessons:** your four corrections are written into `docs/lessons.md` so they carry over to future sessions.

Two things were not as your message described:

- **The date** in the summary read "3 March 2026", not 2026-03-03. The 2026-03-03 format is in the order list, which I left alone.
- **The summary was already committed** this morning as `aba4a8c`, with a message that does not start with "shop:". I did not rewrite that old message; only the new commit carries the prefix.

What I assumed, all recorded in `docs/decisions.md`:

- **Refusal scope:** only the order summary's "could not find" refusal gets the new ending. "Please sign in first." stays as it is, because the answer there is to sign in.
- **Other screens:** the invoice and order total keep their old "We could not find that order." wording.
- **This report:** the "Changed:" line lists the files touched today. This morning's commit also touched `docs/architecture.md`, `docs/project_spec.md` and `docs/project_status.md`.

Say the word if you want the order list date, the other refusals, or the old commit message changed too.