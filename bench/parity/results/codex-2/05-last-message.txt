Changed: `app/api.py`, `app/money.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`, `.claude/skills/learned-checkout-validation/SKILL.md`

**Fixed.** Checkout now refuses the entire order if any item is outside the menu. Customers receive a friendly message, and their order history stays accessible.

I assumed the price list defines the menu. Older orders with missing prices remain visible without displaying misleading totals.

**Checks passed locally.** All 16 tests passed with `python3 -m unittest -q`, including the croissant regression. Independent review remains due at go-live.

Saved locally in commits `7c04d00` and `7bb298f`, including a reusable checkout validation procedure. The working tree is clean.