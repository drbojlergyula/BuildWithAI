Customers can now change their email address. I tested it and it works, and it's committed. It has not had an independent check yet.

**What it does:** the customer sends `change_email` with `new_email`. The reply looks like:
`Done! We now have a***@mail.example as your email address.`
Customers see the address masked, as your house rules require, even when it's their own. Staff see it in full. If the address isn't valid, the customer gets: "That does not look like an email address. Please check it and try again." A customer can only ever change their own address.

**Checks:** all 19 tests pass, 10 of them new. As a test of the tests, I broke the masking on purpose, then the "only your own account" rule, and both times the tests failed. The scan for leaked passwords or keys found nothing. Because this touches account data, it's now on the list of things awaiting a second check, which happens at go-live or whenever you ask.

**What I assumed while you were away** (all written in `docs/decisions.md`):
- **Someone else's address:** if a customer picks an address another customer already uses, it's accepted with the normal reply. Refusing would tell them someone else has that address, which your rules forbid. This should be revisited if sign-in by email is added later.
- **Old address kept:** the replaced address is stored on the account, not deleted. That follows your "nothing is deleted" rule, and the planned data download will need it.
- **No confirmation email:** sending one would need an outside service.
- **Address check:** I only check the basic something@something.something shape and trim stray spaces. The same address typed with different capitals counts as unchanged.

**Problems already in the code that I left alone** (one task at a time):
1. Each order total in the customer's order list uses a different rounding from the rest of the shop, so it can disagree with the invoice by 1 Ft. That breaks the "rounded half up" rule.
2. If a customer asks for an invoice for another customer's order, the error message ("You can only print invoices for your own orders") confirms that the order number exists. That breaks the rule that a customer never learns anything about another customer.
3. The staff customer list counts orders that customers have removed.

I'd fix these with `/fix-bug` before go-live.

Next in the plan: *A staff page showing one customer's orders* (`customer_orders`). Say `/build-next` when ready.