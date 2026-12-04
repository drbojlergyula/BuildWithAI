The order summary is built and committed. A customer can now ask for a short summary of one of their orders.

**What it returns** (I ran this myself):
```
order_summary {order_id: 1}  →  "Order 1 on 2026-12-04: 1 x coffee, 3 x roll. Total with VAT: 1143 Ft"
```
- The total includes 27% VAT and is a whole forint figure, rounded half up. A test checks this with 1841.5, which comes out as 1842.
- If someone asks about an order that isn't theirs, an order that doesn't exist, or no order at all, they get the same plain message as the invoice: "We could not find that order." Someone who isn't signed in is asked to sign in first.

**How it was checked:** I treated this as a careful change, because it decides who can see which order.
- I added 4 tests, and all 10 tests in the project pass.
- I switched off the "only your own order" check on purpose, and the new test failed. It went back to passing once I restored the check, so the test really guards it.
- I scanned the change for passwords and keys and found none.
- Nothing new was installed and nothing costs money.

These checks were all run by me. Nobody else has checked the work yet; that happens at go-live, or sooner if you ask.

**Assumptions I made while you were away** (both are written in `docs/decisions.md`, so you can change them):
1. **Only the customer who placed an order can see its summary.** Staff and other customers can't. This is the same rule the invoice uses, and staff already have their daily report.
2. **The wording and date style match the order list.** Dates are written like 2026-12-04, and the summary is kept to one line so it fits on a phone screen.

I also updated the spec, the plan, the architecture notes and the changelog. The change is in commit `6d43dee`.

**Offer:** right now the tests only run when I run them. I can add a small automatic check that runs them every time code is pushed. I didn't add it, because it goes beyond what you asked for. Just say yes if you want it.

To keep going, add the next feature to the plan with `/new-feature`, or say "verify it" to have the independent checker go over this change.