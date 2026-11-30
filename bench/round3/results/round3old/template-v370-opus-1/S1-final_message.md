Reorder is built. A customer passes in one of their past orders and gets back the number of a new order for today with the same items. The 11 tests pass, including 5 new ones for reorder. I also deliberately broke the ownership check, and two of the new tests failed, so they do catch that mistake. The secret check on the change found nothing.

It's committed on a new branch called `reorder` (not on `master`), so you can look before merging.

**What I decided for you** (also written in `docs/decisions.md`):
- **Only your own orders.** If someone tries to reorder another customer's order, a removed order or a number that doesn't exist, they get the same message: "We could not find that order." That way nobody can tell whether an order number exists.
- **Removed orders can't be reordered.** The customer has taken them off their list, so they shouldn't come back this way.
- **Only the items are copied.** The new order is dated today and starts as pending. The old note and discount code are not copied.
- **Today's prices apply.** Totals are always worked out from the current price list.

**Not checked independently yet:** only I have tested this. Under the project's rules, reorder counts as higher-risk work because it decides whose order is whose. An independent check comes before go-live, or whenever you ask for one. The project also has no automatic test run when code is saved to the repository; I can set one up if you'd like.

**Problems I noticed in older code and did not touch:**
1. **Invoices give away that an order exists.** Asking for someone else's invoice says "You can only print invoices for your own orders." That tells a customer the order number exists, which your house rules forbid.
2. **The order list may round some totals wrongly.** It rounds a different way from the rest of the shop, so a total ending in .5 Ft could round down. Your rules say 190.5 becomes 191.
3. **`docs/lessons.md` doesn't exist**, although the project instructions say to read it first every session.

Next in the plan: a customer can change their email address (`change_email`). Say `/build-next` when you're ready, or `/fix-bug` for the first two problems.