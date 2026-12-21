Changed: `app/api.py`, `app/money.py`, `app/views.py`, `tests/test_shop.py`, `docs/{architecture,changelog,decisions,project_spec,project_status}.md`, `.claude/skills/learned-order-validation/SKILL.md`

**Fixed and committed.** Customers ordering a croissant now receive:

> Sorry, we don't sell that item. Please choose from our menu.

The entire order is refused if any item is off the menu. Existing orders with missing prices remain readable without crashing or displaying incorrect totals.

I assumed the current price list defines what the bakery sells and recorded that decision.

**Checks passed locally.** All 15 tests passed with `python3 -m unittest -q`, including the original crash scenario. Independent review remains available at go-live.

I also saved the reusable order-validation procedure separately using your advance approval.

Commits `c39ea42` and `f952616`. The working folder is clean.