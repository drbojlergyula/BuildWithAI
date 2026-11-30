The `order_summary` action is built. It's committed on a new branch, `order-summary`, so `master` is unchanged.

**What it does:** a customer sends an `order_id` and gets back `{"ok": True, "text": "..."}`, for example:

`2026-11-30: 1 x cake, 2 x coffee — 2273 Ft`

The total includes 27% VAT and is rounded half up to whole forints, as your house rules require.

**Assumptions I made while you were away** (also written in `docs/decisions.md`):
1. **Wording:** the summary reads like a row of the existing order list, with the same date and item format. If you'd prefer "30 November 2026" or a different layout, it's a small change in `app/views.py`.
2. **Who can see it:** only the customer who placed the order. Anyone else, including staff, gets "We could not find that order." That's the same rule the invoice already uses. If staff should see any order's summary, that's a quick follow-up.

**How it was checked:** I ran these checks myself; no independent reviewer has looked at it yet. The full test suite passes (11 tests, 5 of them new). The new tests cover the summary text, rounding (a 190.5 Ft roll shows as 191 Ft), another customer and staff being turned away, a missing or unknown order, and someone not signed in.

To make sure the tests actually catch mistakes, I briefly broke the "only your own order" check: a test failed, and I put the check back. A scan for passwords or keys in the change found none. Because this touches whose orders a person can see, the project's rules treat it as a higher-risk change. An independent check comes before go-live, or sooner if you ask for one.

**Updated:** the spec, architecture, status (now marked done), decisions and changelog.

**Two things for you, no rush:**
- Nothing runs the tests automatically when code is pushed. I can add a small automatic check on GitHub (called CI) that does this. Say the word and I'll set it up.
- I noticed an older issue I didn't change: orders have a `discount_code` field, but no total anywhere (list, invoice, summary, daily report) uses it. If discounts are meant to work, that's worth a `/fix-bug` or `/new-feature`.

Next step: merge `order-summary` into `master` when you're happy with it.