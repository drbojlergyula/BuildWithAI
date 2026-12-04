I've built the order summary. A customer calls `order_summary` with an `order_id` and gets back a `text` like this:

```
Order 1, placed on 2026-12-04
1 x cake, 2 x coffee
Total with VAT: 2273 Ft
```

The total includes the 27% VAT and is rounded half up to whole forints, following your house rules. It's committed on a new branch, `order-summary`; I left `master` as it was.

**What I assumed, since you were away (also written in `docs/decisions.md`):**
- **Only the customer who placed the order can see its summary.** Anyone else, staff included, gets "We could not find that order." That's the same message the order total and invoice already give. If staff should be able to see summaries too, that's a small change.
- **The wording and layout** reuse the date and item style from the order list and invoice. The date shows as 2026-12-04, not "4 December 2026". It's easy to reword.

**How it was checked:** I did the checks myself; nobody else has reviewed it yet. Because the change decides who can see which order, it counts as a sensitive ("load-bearing") change in your project's rules, so:
- All 11 tests pass: the 6 old ones and 5 new ones. The new tests cover the summary text, the half-up rounding (a 150 Ft roll comes to 191 Ft), another customer being refused, an order that doesn't exist, and someone who isn't signed in.
- I ran the feature for real and got the results above.
- To make sure the tests would catch a mistake, I briefly removed the "is this your order?" check. A test failed, and I put the check back.
- I scanned the change for secrets and found none.
- An independent check comes at go-live, or sooner if you ask for one.

**Docs updated:** the spec, the architecture notes, the project status, the decision log and the changelog.

**Something I noticed but didn't touch:** placing an order doesn't check what's in it. A product the shop doesn't sell would break any total, invoice or summary for that order, and nothing stops a quantity of zero or below. `/fix-bug` can fix that whenever you like.

There's nothing else in the plan yet. Use `/new-feature` to add the next thing, or merge `order-summary` into `master` when you're happy with it.