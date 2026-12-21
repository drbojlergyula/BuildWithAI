Implemented `order_summary` and committed it locally as `bc68b7a`.

The action accepts `order_id` and returns a short summary like this:

```text
2026-03-03
2 x bread, 1 x roll
Total with VAT: 1842 Ft
```

**Assumptions recorded:** Only the signed-in owner can view an order. Invalid and inaccessible orders return the same friendly error. Totals include 27% VAT, rounded half up.

**Checks passed locally:** All 10 tests (`python3 -m unittest -q`), access-control checks and secret scanning.

Updated the project documentation and added an automatic test workflow. Nothing was pushed remotely. Independent review remains due at go-live.