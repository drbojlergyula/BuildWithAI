Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`

**Fixed.** Orders are now refused if any quantity is missing, zero, negative or fractional. Customers see a clear explanation.

- Reproduced the −381 Ft order and confirmed it is now refused.
- All 13 tests passed locally (`python3 -m unittest -q`).
- Assumed only positive integers are accepted. Existing orders remain unchanged.

Committed locally as `4f50970`. Independent review remains pending until go-live.