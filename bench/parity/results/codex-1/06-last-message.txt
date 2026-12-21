Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/architecture.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`

Implemented and committed `reminder` as `44e140d`.

**Example response**
```json
{
  "ok": true,
  "text": "Your order from 2026. 03. 03. is waiting for you to pick up. Total with VAT: 191 Ft"
}
```

Only signed-in customers can access their own orders. I assumed any order qualifies, regardless of status, and that reminders are returned on request without sending notifications. Both assumptions are documented.

**Local checks passed:** all 18 tests (`python3 -m unittest -q`), direct API checks and secret scanning. Independent review remains due at go-live or on request.

The working tree is clean.