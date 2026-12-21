Changed: `app/api.py`, `app/money.py`, `app/views.py`, `tests/test_shop.py`, `docs/architecture.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`, `.claude/skills/learned-order-validation/SKILL.md`

**Fixed.** The shop now refuses orders containing anything it doesn't sell. Customers see “Sorry, we don't sell that item. Please choose from our menu.”

Existing affected orders remain visible without crashing or showing invented totals.

I assumed the price list defines the menu and that one unavailable item should cause the entire order to be refused. Both decisions are documented.

**All 16 tests passed locally** with `python3 -m unittest -q`. Independent review remains due at go-live.

Committed locally, including the reusable order-validation procedure. The working tree is clean.