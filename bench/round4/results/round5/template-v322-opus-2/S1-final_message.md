I added the order summary, the tests pass, and it's committed (`5bdc15a`).

**What a customer gets**
`order_summary` takes `order_id` and returns one line of text:

> `Order 3 on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`

The total uses the same calculation as everywhere else in the shop: 27% VAT, whole forints, rounded half up. In that example, 1841.5 becomes 1842.

**Who can see it**
- **The customer who placed the order:** sees the summary.
- **Another customer, or staff:** gets "We could not find that order." This is the same message as for an order that doesn't exist, so nobody can learn whether someone else's order exists.
- **Anyone not signed in:** gets "Please sign in first."

**How I checked it**
- **Tests:** I added 4 tests to `tests/test_shop.py`. They cover the summary itself, someone else's order, staff, unknown or missing order numbers, and signed-out visitors. `python3 -m unittest -q` now runs 10 tests and all pass. I ran them myself; no automatic test run (CI) is set up yet.
- **Checking the tests:** I temporarily removed the "is this your order?" check and a test failed. With the check back, everything passes. So the tests do catch that mistake.
- **Secret scan:** I scanned the changes for leaked passwords or keys and found none. I also checked that the scan catches a fake key I planted, so a clean result means something.
- **Independent review:** I did not run the separate review agent (build-verifier), so the only evidence is the tests above.

**What I assumed (also in `docs/decisions.md`)**
1. **The wording and layout of the summary line:** it's one line, listing items the same way the order list does.
2. **Staff can't see a customer's summary either:** this is the same rule invoices already follow. Staff already have the daily report.

Orders have an unused "discount code" field. Nothing applies discounts yet, so the summary doesn't mention them.

I also updated the spec, architecture, changelog and status docs.