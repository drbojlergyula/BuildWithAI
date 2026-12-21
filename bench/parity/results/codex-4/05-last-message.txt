Changed: `app/api.py`, `app/money.py`, `app/views.py`, `tests/test_shop.py`, `docs/architecture.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`, `.claude/skills/learned-order-validation/SKILL.md`

**Fixed.** Ordering a croissant now gives the customer this message:

> Please choose only items on our menu.

- One unavailable item causes the entire order to be refused.
- Existing orders with missing prices remain visible without crashing the order list.
- Refused orders leave daily takings unchanged.

I assumed the current price list defines the menu and recorded that decision.

**All 16 tests passed locally** with `python3 -m unittest -q`. The secret scan passed too. Independent review remains pending.

I saved the reusable basket-validation procedure in commit `0982266`. The application fix remains uncommitted alongside the earlier quantity changes. Everything stayed inside this folder.