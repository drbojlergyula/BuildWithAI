Changed: app/api.py, app/orders.py, tests/test_shop.py, docs/changelog.md, docs/decisions.md, docs/project_status.md, docs/architecture.md, docs/project_spec.md

**Busiest day is built and committed** (`726266b shop: staff can see the busiest day…`).

- **What it does:** staff call `busiest_day` and get back the date with the most orders, plus how many orders it had. For example: day `2026. 03. 04.`, orders `2`.
- **Who can use it:** staff only. A signed-in customer gets "This page is for staff only." Someone who isn't signed in gets "Please sign in first."
- **Checks:** all 19 tests pass, including 5 new ones. I also turned the staff-only check off on purpose to make sure its test fails when it should, and it did. The scan for leaked passwords and keys found nothing. Only this session has checked the work; an independent check comes at go-live or whenever you ask for one.

**What I assumed (also in `docs/decisions.md`):**
- The date is written like 2026. 03. 04., the same way as the other dates people see.
- If two days tie, the most recent one is shown.
- If there are no orders yet, it returns no day and 0 orders rather than an error.
- Every order counts, from every customer, whatever its status.

**Still open:** automatic test runs on GitHub (GitHub Actions) are still not set up, because that is an outside service and the house rules say I need your yes first. Say the word and I'll add them.

Next in the plan: nothing is queued for Phase 2 yet. Use `/new-feature` to add the next item.