I've added the order summary. A signed-in customer can call `order_summary` with an `order_id` and get back text like:

> Order 1, 2026-12-04: 1 x bread, 2 x coffee. Total with VAT: 1969 Ft

**What was checked:** all 12 tests pass (`python3 -m unittest -q`). I also checked that the test would catch a mistake: with the "is this your order?" check removed, it failed. A live run showed the real customer getting the summary and a different customer being refused. The scan of the changes for secrets found nothing. Nobody independent has checked it yet; that happens at go-live, or sooner if you ask.

**What I assumed (all recorded in `docs/decisions.md`):**
- **Who can see it:** only the customer who placed the order. Other customers, and staff too, get "We could not find that order." The invoice and order total already work this way.
- **Wording:** the date is written as 2026-12-04, the same way the order list shows it. Items are listed as on the invoice. The total includes 27% VAT, rounded half up like every other total. A test checks this with one roll: 190.5 becomes 191.

**Committed** on a new branch, `order-summary`, not on `master`. Merge it when you're happy with it. I also updated the spec, the architecture notes, the project status and the changelog.

**Two problems I noticed in the existing code. I left them alone because they're outside this task:**
- Orders have a discount code field, but no total uses it. If discounts are supposed to work, every total is wrong, including the new summary.
- Ordering a product the shop doesn't sell isn't rejected. It probably crashes later when any total is worked out.

Either one can be the next fix with `/fix-bug`.