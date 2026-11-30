Changed: `app/views.py`, `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`

Both wording changes are made and committed as `92c9d60`, with a message starting "shop:". All 8 tests pass (`python3 -m unittest -q`, run by me).

- **Date:** the order summary now reads `Order 1 — 2026. 03. 03.`
- **Refusal:** it now says "We could not find that order. Please ask at the counter."

Two things were not as your message described:

- **The date:** the summary read "3 March 2026", not "2026-03-03". The "2026-03-03" format is in the order list, which I left alone.
- **The commit:** yesterday's work was already committed (`1613d0b`), just without "shop:" at the start.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Old commit message kept.** I did not reword yesterday's commit, because that rewrites history. Only the new commit starts with "shop:", and I recorded "shop:" as the rule for commits from now on.
- **Signed-out message unchanged.** A signed-out customer asking for a summary still sees "Please sign in first." without the counter sentence, because that message is shared by every action.
- **Invoice and order total unchanged.** Their refusals still say only "We could not find that order."

If you want the order list date, the signed-out message or yesterday's commit message changed too, say so.