Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_status.md`, `docs/project_spec.md`, `docs/architecture.md`

The receipt is built, works, and is committed (`6fa0412`, message starts with "shop:"). The session ran the tests (13 pass) and tried it by hand; no independent check has been run.

Action `receipt` takes `order_id` and returns `text` like this:

```
Corner Bakery
Date: 2026. 03. 03.
  2 x bread
  1 x coffee
Total with VAT: 2223 Ft
```

What I assumed (all written in `docs/decisions.md`):
- **Who can get it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order. Please ask at the counter."
- **Refusals:** every one ends with "Please ask at the counter.", the same as the order summary, including "Please sign in first. Please ask at the counter."
- **Contents:** only what you listed. No price per item, no order number, no customer name.

The order summary's own text is unchanged.

There is still no automatic test run on every save: the project has no online home, so there is nowhere for it to run.

Next in the plan: nothing yet — the plan is yours to bring.