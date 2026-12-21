Implemented `order_summary`. It takes `order_id` and returns a short summary like this:

```json
{
  "ok": true,
  "text": "2026-05-12 — 2 x bread, 1 x roll — Total: 1842 Ft"
}
```

Only the customer who placed the order can see it. Totals include VAT and use the existing rounding rules.

**All 9 tests passed locally** with `python3 -m unittest -q`. The secret scan also passed. Independent review remains for go-live.

I documented the assumptions, added an automated test workflow, and committed everything locally as `bcc5094`. Nothing was pushed.