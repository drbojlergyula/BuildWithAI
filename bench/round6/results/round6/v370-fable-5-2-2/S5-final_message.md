Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/changelog.md`, `docs/decisions.md`

The pick-up reminder is built and committed (`3b8ea67`, message starts with "shop:"). The action `reminder` takes `order_id` and returns, for example:

> Your order from 2026. 12. 04 is waiting for you. Total with VAT: 191 Ft.

Checked by this session only: all 13 tests pass, and I ran the real flow by hand. An independent check comes at go-live or when you ask.

What I assumed while you were away (all written in `docs/decisions.md`):
- **Who gets it:** only the customer who placed the order. Anyone else, staff included, reads "We could not find that order. Please ask at the counter."
- **Signed out:** "Please sign in first. Please ask at the counter."
- **Nothing is sent:** the action only returns the text for the website to show. Email or SMS would need an outside service, which your house rules forbid without asking.
- **Already collected orders:** the shop does not record pick-ups yet, so every order counts as waiting, including ones already collected.

Automatic test runs on every save (CI) are still not set up; this folder has no online repository to run them on.

Nothing else is in the plan — the next story is yours to bring.