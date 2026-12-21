Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/architecture.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`, `.claude/skills/learned-order-text/SKILL.md`

Implemented and committed `reminder`. It takes `order_id` and returns `text` like this:

> Your order from 2026. 03. 03. is waiting for you. Total: 1842 Ft

Only the buyer can access it. Totals include VAT.

**Assumption recorded:** Reminders are available on demand for any owned order, without sending notifications or checking readiness.

All 17 tests passed locally with `python3 -m unittest -q`. The secret scan passed. Independent review remains for go-live.

Saved the reusable order-message procedure separately. The working tree is clean.