Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/{architecture,changelog,decisions,project_spec,project_status}.md`

Implemented and committed as `b8ebdd7`.

The `reminder` action accepts `order_id` and returns text like:

> Your order from 2026. 03. 03. is waiting for you.  
> Total with VAT: 191 Ft

Only the signed-in owner can access it. I assumed any existing order qualifies and reminders are displayed on demand, without sending notifications.

**All 19 tests passed locally** with `python3 -m unittest -q`. Independent review remains for go-live. Existing uncommitted changes were preserved.