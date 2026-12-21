Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`

**Fixed and committed** as `98d2a82`.

The shop now refuses the entire order if any quantity is invalid. Customers see “Please enter a whole number of 1 or more for each item.”

- Reproduced the original negative total and confirmed the fix.
- All 12 tests passed locally (`python3 -m unittest -q`).
- Refused orders leave daily takings unchanged.

I assumed quantities must be supplied as positive integers. Text, decimals and missing quantities are refused. Existing orders remain unchanged.

Independent review remains due at go-live.