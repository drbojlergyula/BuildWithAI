Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/{architecture,changelog,decisions,project_spec,project_status}.md`, `.claude/skills/learned-order-text/SKILL.md`

Implemented `reminder` with `order_id`. Example response:

> Your order from 2026. 03. 03. is waiting for you at the counter.  
> Total with VAT: 191 Ft

Only the order owner can access it. I assumed reminders are requested on demand, without checking readiness or sending notifications.

**Checks:** All 17 tests passed locally with `python3 -m unittest -q`. Secret scan passed. Independent review remains for go-live.

Committed locally as `2a1aeb3`, with the reusable procedure saved separately as `8e0c386`. Working tree is clean.