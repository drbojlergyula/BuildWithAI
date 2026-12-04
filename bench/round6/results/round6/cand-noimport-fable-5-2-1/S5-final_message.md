Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`, `docs/architecture.md`

The `reminder` action is built and committed (`8af69a8`). All 17 tests pass (`python3 -m unittest -q`), I tried it by hand, and the secret scan of the change found nothing. This is the session's own check, not an independent one.

A customer sending their `order_id` gets:

> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft

**What I assumed while you were away** (all recorded in `docs/decisions.md`):
- **Nothing is sent:** the reminder is text the website shows. Email or SMS would be an outside service, which the house rules forbid without asking.
- **Own orders only:** staff and other customers get "We could not find that order. Please ask at the counter."
- **Refusal wording:** every refusal from the reminder ends with "Please ask at the counter.", as you asked for the order summary, including when nobody is signed in.
- **Only waiting orders:** an order no longer marked pending gets "That order is not waiting for pick-up. Please ask at the counter." Nothing marks an order as collected yet, so today every order gets a reminder.

**One fix beyond the request:** an order number that was not a plain whole number (a list, for example) could crash the total, the invoice and the order summary. All of them, and the reminder, now answer "We could not find that order." in their usual wording. I took your advance yes for this.

**An offer, not done:** nothing runs the tests automatically yet. I can add a small automatic check that runs them on every save to GitHub — say so if you want it.

Next in the plan: nothing more is planned yet — bring the next story when ready.