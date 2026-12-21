Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/architecture.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md`, `docs/project_spec.md`, `docs/project_status.md`

- Dates now read `2026. 03. 03.`
- Every summary refusal ends with “Please ask at the counter.”
- All 10 tests passed locally.
- Committed as `da689c0` with the `shop:` prefix. Working tree is clean.

**Assumption:** Both corrections apply only to order summaries, including signed-out requests. Other screens remain unchanged.