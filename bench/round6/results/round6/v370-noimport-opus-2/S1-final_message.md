I added the order summary. A customer asks for `order_summary` with an `order_id` and gets back `text` like this:

```
Order 1 on 2026-12-04
1 x cake, 3 x roll
Total with VAT: 1702 Ft
```

The total includes 27% VAT in whole forints, rounded half up as your house rules say. For example, one roll is 190.5 Ft with VAT, so it shows as 191 Ft.

Everything is committed on a new branch, `order-summary`. I didn't touch `master`, so merge it when you're happy with it.

**What I checked myself:**
- All 10 tests pass, including 4 new ones. They cover the normal summary, the rounding, a missing order, a signed-out visitor, and another customer trying to open Anna's order.
- I temporarily removed the "is this your order?" check and the new test failed, so the test really catches that mistake.
- I ran the summary for real and the totals came out right.
- I scanned the change for passwords or keys and found none.

Nobody else has checked this yet. The independent check comes at go-live, or sooner if you ask for it.

**What I assumed while you were away** (each is written in `docs/decisions.md` and is easy to change):
- **Only the customer who placed the order can see its summary.** Anyone else, staff included, gets "We could not find that order." That's the same rule as the order total and the invoice; staff have the daily report.
- **The wording and layout:** the date is written like 2026-12-04, which matches the order list. The items and the "Total with VAT" wording match the order list and the invoice. If you'd prefer the date written out, like "4 December 2026", I can change it.
- **Automatic tests:** the project rules ask me to offer this, and you'd said yes in advance, so I added a small GitHub Actions file. It runs the tests every time code is pushed. It costs nothing and adds nothing to install.

I also updated the spec, the plan, the architecture notes and the changelog.

**Next:** Phase 2 has nothing else planned yet. Use `/new-feature` to add the next thing, or `/put-me-in-context` for a briefing on the whole project.