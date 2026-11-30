I added the staff action `order_owner`. A staff member gives it an order number (`order_id`) and gets back the name and full email of the customer who placed it. Customers can't use it.

**What it does**
- **Staff:** gets `{"ok": True, "order_id": 7, "customer": {"name": "Anna", "email": "anna@example.com"}}`. The email isn't hidden, because the house rules let staff see full emails on staff pages.
- **A customer:** gets "This page is for staff only."
- **Someone not signed in:** gets "Please sign in first."
- **Staff with an order number that doesn't exist:** gets "We could not find that order."

The code is in `app/api.py` and `app/views.py`, with 7 new tests in `tests/test_shop.py`.

**How it was checked:** all 44 tests pass. I also broke the code three ways on purpose: no staff check, the wrong customer shown, and the email hidden. The tests caught all three. A scan of the changes found no passwords or keys. Because this page shows customers' personal details, it is listed under "Awaiting independent check" in `docs/project_status.md`. So far only I have checked it; the independent check comes at go-live or whenever you ask for it.

**What I assumed**, all written down in `docs/decisions.md`:
- A customer who tries it always gets "staff only", even with an order number that doesn't exist. That way customers can't find out which order numbers exist.
- It still works for orders a customer has removed from their list. Those orders are kept and staff still count them, so staff may need to know whose they are.
- It shows only the name and email (plus the order number), because that's what you asked for.

I also updated the spec, architecture, status (as Phase 2 story 4, done), decisions and changelog, and committed it all locally (`a7b7632`, `5fd587b`). Nothing was pushed.

Next, you could plan Phase 3 with `/new-feature`, or run `/go-live` to get the independent check on everything waiting.