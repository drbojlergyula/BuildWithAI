Customers can now see a short summary of one of their orders. The action is `order_summary`: it takes `order_id` and returns `"text"`. All 10 tests pass, and the work is committed (`e8d3945`).

**What a customer sees** for 2 bread and 1 roll:
```
Order 1, placed on 2026-03-03
2 x bread, 1 x roll
Total with VAT: 1842 Ft
```
The total includes the 27% VAT, in whole forints rounded half up (1841.5 becomes 1842), as your house rules require.

**Who can see it:** only the customer who placed the order.
- Anyone else gets "We could not find that order.", the same message as for an order that doesn't exist. That covers other customers and staff. This way nobody can find out which order numbers exist.
- Someone who isn't signed in gets "Please sign in first."

**What I assumed, since you were away** (both written in `docs/decisions.md`):
1. Staff can't see a customer's summary either. The story says "a customer", and the invoice and order total already work this way.
2. The date is written as 2026-03-03, the same style as the order list. Changing it to something like "3 March 2026" is a one-line change.

**How it was checked:** this change decides who can see an order, so I treated it as one that needs more care. I ran the checks myself; no independent check has been done yet. That comes at go-live, or sooner if you ask for one.
- I added 4 tests: the summary itself, another customer and staff being refused, missing or unknown order numbers, and being signed out.
- To make sure the tests really catch a mistake, I briefly removed the "is this your order?" check. A test failed, so I put the check back.
- I scanned the changes for leaked passwords or keys and found none.

I also updated the spec, architecture, status, decisions and changelog.

**Decision for you:** nothing runs the tests automatically yet. I can add a small setup that runs them every time code is pushed. It's free and needs nothing installed, but it would live in project settings, so I'd rather you say yes first.