Customers can now remove an order from their list. Removing only marks the order as removed; the order, its items and its notes are all kept, so the "never delete" house rule holds. It's committed as `c0debe0`.

**How it behaves:**
- The order disappears from the customer's order list.
- Only the customer who placed the order can remove it. Another customer, or staff, gets "We could not find that order."
- Removing the same order twice just says OK, so a double tap on a phone doesn't cause an error.

**What I decided on my own (written in `docs/decisions.md`):**
- **The staff daily report still counts removed orders**, in both the order count and the takings. This was the open question in the plan. The story says "remove from their list", not "cancel", so the order still happened.
- A proper "cancel order", where the bakery stops making it and it comes out of the takings, would be a separate feature. I put it in `docs/brainstorm.md`; it needs you to say how late a customer may still cancel.
- You can't add a note to a removed order. Its total and invoice stay available as a record.

**Checks:**
- All 22 tests pass, including 8 new ones for removing orders.
- When I deliberately broke the "only your own order" check, or swapped in a real delete, the tests failed. So they do catch those mistakes.
- I also ran the actual steps by hand: place an order, a stranger tries to remove it, the owner removes it, then the list and the daily report.
- The scan for passwords or keys accidentally left in the code found nothing.

Nobody else has checked this yet, only me. Because it decides who may change whose order, it's on the "awaiting independent check" list next to order notes. That check runs at go-live, or sooner if you ask for it.

Next in the plan: story 3, the staff page listing all customers with masked emails. Say `/build-next` when you're ready.