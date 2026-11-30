`reorder` is built and committed on `master`: a customer gives an `order_id` and gets a new order dated today with the same items, and its `order_id` back. It was checked by this session only: the 12 tests pass (6 of them new), I ran the real flow, and the new tests do fail when the ownership check is taken out. The independent check comes at go-live or when you ask; it is on the awaiting list.

What I assumed while you were away (each is a line in `docs/decisions.md`):

- **Own orders only.** Someone else's order number gets the same "We could not find that order." as a number that does not exist, staff included.
- **Removed orders cannot be reordered.** They get that same answer, since the customer took the order off their list.
- **Only the items are copied.** The note and any discount code are not carried over, and the new order starts as pending.
- **The date is always today.** A date sent by the website is ignored.
- **Something no longer sold blocks the reorder.** The customer sees "Sorry, we no longer sell everything in that order. Please place a new one."
- **I added a GitHub test workflow.** The workflow asks me to offer this on the first load-bearing change, and your standing yes covered it. It runs the tests on every push, but the project has no GitHub remote yet, so it does nothing for now. GitHub is an outside service under your house rules; deleting `.github/workflows/tests.yml` undoes it.

I found three problems in the older code and left them alone; they are written down in `docs/project_status.md`:

- **Order list total:** it can be one forint lower than the order total and the invoice (one roll shows 190 Ft in the list, 191 Ft elsewhere), because the list does not round half up.
- **Invoice message:** asking for an invoice with someone else's order number answers "You can only print invoices for your own orders", which reveals that the number exists. That breaks a house rule.
- **`place_order` checks:** it accepts products the shop does not sell, quantities of zero or less, and a date chosen by the website.

Say `/fix-bug` for any of these.

Next in the plan: *a customer can change their email address (`change_email`)* — say `/build-next` when ready.