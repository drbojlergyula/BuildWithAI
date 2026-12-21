Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`

**Fixed.** The shop now refuses the entire order if any quantity is invalid. Previously, it only checked whether the basket was empty.

Customers now see “Please use a whole number greater than zero for each item.”

I assumed quantities must be positive integers. Decimals, text, missing quantities and booleans are refused. Existing orders remain unchanged.

**Checks passed locally.** All 13 tests passed with `python3 -m unittest -q`, including the original −2 rolls case. The secret scan also passed. Independent review remains for go-live.