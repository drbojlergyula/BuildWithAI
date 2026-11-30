**Remove an order** is built and committed (`a16b4e1`).

**What it does now**
- A customer can remove one of their own orders, and it disappears from their order list.
- Nothing is deleted. The order is only marked as removed, with the date, which keeps your house rule.
- Staff still see it: a removed order still counts in the daily report's order count and takings.
- The customer can still open the invoice for a removed order, but can't add new notes to it. If they try to remove it a second time, they're told "You have already removed this order."
- Other customers and staff can't remove someone else's order. They're told "We could not find that order."

**What I assumed while you were away** (all written in `docs/decisions.md`)
1. Removed orders still count in the daily report and takings. You'd already said yes in advance to everything that needed a yes, and this was the one open question on the plan.
2. Only the customer who placed an order can remove it. Staff can't, which matches how notes work.
3. There's no "undo" for now. It would be easy to add later, because nothing is deleted.

**How it was checked:** I ran the tests myself; no independent reviewer has checked it yet. All 27 tests pass, 10 of them new. I also broke the code on purpose three ways to make sure the new tests catch real mistakes:
- removed orders still showing in the list
- orders actually being deleted
- anyone being allowed to remove an order

The tests caught all three. A scan of the change found no secrets. The independent check comes before launch, or sooner if you ask.

Next in the plan: **Staff customer list**. One choice is still open there: whether removed orders count toward each customer's number of orders. Say `/build-next` when you're ready.