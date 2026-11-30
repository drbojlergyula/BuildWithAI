Reorder is built. A customer can now order the same things again: they give the order number and get back the number of a new order, dated today, with the same items. All 14 tests pass, including 8 new ones for reorder. The secret scan found nothing. A separate QA agent tried to break it and passed it on the second check.

**Where it is:** I saved it as commit `80805aa` on a new branch called `reorder`, so the main line (`master`) is unchanged. You can look at it before merging.

**What the QA agent caught:** if items arrive the way a web form sends them, the new and old orders shared the same items, so changing one would have changed the other. It also found that "1.0" was being read as order 1. I fixed both and added tests that fail if either bug comes back.

**What I assumed, since you were away** (each one is in `docs/decisions.md` and easy to change):
- **Copies the items only.** The new order starts as pending and doesn't copy the note or discount code. A note is about that day's order, and a discount code may be one-time.
- **Priced at today's prices.** Totals always come from the current price list, which is what the till will charge.
- **No reordering a removed order.** It gets the same "We could not find that order." answer as a missing one.
- **Only the customer's own orders.** Another customer's order looks exactly like one that doesn't exist, as your rule requires. Staff can't reorder for a customer either.

**Older problems found along the way.** I didn't fix these, so this change stays reviewable. They're listed in `docs/project_status.md`, and two break your house rules, so they should be fixed before go-live:
- **Wrong total in the order list:** one roll shows 190 Ft in the list but 191 Ft as its total.
- **Invoices give something away:** asking for another customer's invoice gets a different message from asking for one that doesn't exist, so it reveals that the order exists.
- **Also listed:** customers can backdate an order, bad items (unknown products, negative quantities) are accepted, and removed orders still accept notes.

All the checks so far were run by AI agents. Nothing runs the tests automatically yet (no CI), so at go-live these checks won't count as independent proof. A free GitHub workflow that runs the tests on every push would fix that.

**Next:** fix the two house-rule problems, then build `change_email`.