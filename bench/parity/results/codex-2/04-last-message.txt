Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`

**Fixed.** Checkout now refuses the entire order if any quantity is missing, zero, negative, or not a positive integer.

Customers see “Please enter a whole number greater than zero for each item.”

I reproduced the −381 Ft total before the fix and confirmed that the same order is now refused without affecting daily takings.

- All 13 tests passed locally (`python3 -m unittest -q`).
- Secret scan passed. Independent review remains due at go-live.
- Committed locally as `f78b080`.

I documented the assumption that decimals such as `2.0` and text such as `"2"` are refused. Existing orders were left unchanged.