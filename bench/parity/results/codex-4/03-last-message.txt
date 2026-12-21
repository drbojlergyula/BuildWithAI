Changed: app/api.py, app/views.py, tests/test_shop.py, docs/architecture.md, docs/changelog.md, docs/decisions.md, docs/lessons.md, docs/project_spec.md, docs/project_status.md

- Dates now read `2026. 03. 03.`
- Every summary refusal ends with “Please ask at the counter.”
- Assumed this includes signed-out customers. Other screens remain unchanged.

**Committed:** `da184fc` — `shop: format order summary dates with dots and direct refused customers to the counter`

All 10 local tests passed. Working tree is clean.