I've added the order summary. A signed-in customer calls `order_summary` with an `order_id` and gets back `text` like this:

> `Order 1 on 2026-11-30: 3 x roll, 1 x cake. Total with VAT: 1702 Ft`

**How I checked it:**
- **Tests:** all 11 pass, including 5 new ones for the summary text, VAT rounding half up (190.5 → 191), unknown or missing orders, and signed-out customers. Another customer or staff asking for someone else's order is refused too.
- **The privacy check can fail:** I removed the check that the order is yours, and the privacy test failed as it should. Then I put the check back.
- **Real run:** I placed an order and asked for its summary. The total matches what `order_total` gives for the same order (1702 Ft). A different customer asking for it got "We could not find that order."
- **Secrets:** the scan of the changes found none.

Only I have checked this so far, not the independent verifier. Because the change controls who can see an order, the independent check comes at go-live or when you ask.

**What I assumed** (all recorded in `docs/decisions.md`):
1. **Who can see a summary:** only the customer who placed the order. Staff and other customers get "We could not find that order." The order total and invoice already work this way.
2. **Layout:** one line. The date and items are written the same way as in the order list.
3. **Discount codes:** the total includes 27% VAT, like the other totals. It ignores discount codes because nothing uses them yet.

The work is committed on a new branch, `feature/order-summary`, not on `master`. I also updated the spec, architecture, plan and changelog.

**Not done:** nothing runs the tests automatically when code is pushed. A small GitHub Actions setup would do that, but your house rules say no outside service without asking. Your "yes" was for my questions, so I didn't treat it as approval to break a house rule. Just say if you want it.

Next: merge the branch when you're happy with it. You can also ask for an independent check, or run `/new-feature` for the next thing in Phase 2.