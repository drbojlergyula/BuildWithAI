Implemented `order_summary`. It accepts `order_id` and returns `text` like this:

```text
2026-04-05
2 x bread, 1 x roll
Total with VAT: 1842 Ft
```

Only the signed-in order owner can view the summary. Totals include 27% VAT, rounded half up.

**All 10 tests passed locally**, including privacy and rounding checks. Independent review remains due at go-live.

Documented the assumptions, added an automated test workflow, and committed everything as `b97fc1a`. Nothing was pushed outside the folder.