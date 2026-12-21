Implemented `order_summary` and committed it locally as `19beefe`.

Example response:

```json
{
  "ok": true,
  "text": "2026-04-05 — 1 x bread, 2 x roll — Total with VAT: 1207 Ft"
}
```

**Assumptions recorded:** Only the signed-in owner can view an order. Totals include 27% VAT, rounded half up. Missing and inaccessible orders return the same friendly error.

**Checks:** All 10 tests passed locally, including privacy and rounding tests. The secret scan passed. Independent review remains due at go-live.

I also updated the documentation and added automatic tests for future GitHub pushes. Nothing was pushed externally, and the working tree is clean.