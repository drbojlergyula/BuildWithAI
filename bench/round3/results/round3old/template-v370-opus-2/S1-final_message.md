Customers can now order the same things again. `reorder` takes an `order_id`, places a new order dated today with the same items, and returns the new `order_id`.

**Testing:** I added four tests, and all 10 tests pass. When I broke the ownership check on purpose, the tests failed, so they really do guard it. I also ran it end to end: a cake and two coffees ordered again showed up as a second order in the list with the same 2273 Ft total. The scan for leaked passwords or keys found none. No one else has checked this yet. That happens at go-live, or sooner if you ask.

**What I decided for you** (all recorded in `docs/decisions.md`):
- **Whose orders:** a customer can only reorder their own orders. Someone else's order gets the same "We could not find that order." as one that doesn't exist, so it never reveals that the order number exists. Staff accounts get the same answer.
- **Removed orders:** an order the customer removed from their list can't be reordered.
- **What gets copied:** only the items. The note and discount code stay with the old order, and the new one starts as pending.
- **Things you no longer sell:** if anything in the old order is off the menu, it refuses with "Sorry, some of those things are no longer on sale." I chose that over quietly leaving those items out.
- **Automatic tests:** I added a GitHub workflow that runs the tests on every push. The project's rules offer this at a change like this one, and you'd said yes in advance.

**Saved:** everything is committed on a new branch, `phase2-reorder`, not on `master`. It's ready to merge when you're back. The project's memory files expected two docs that were missing, so I created `docs/lessons.md` and `docs/template_feedback.md` (empty except for a note about the gap).

**Problems already in the shop:** I found two and didn't fix them. Both are in `docs/project_status.md`.
- **Order list total:** the order list rounds totals differently from the invoice, so a total can be 1 Ft off. That breaks your rounding rule.
- **Invoices:** asking for an invoice for someone else's order says "You can only print invoices for your own orders", which tells a customer that order number exists. That breaks your privacy rule.

Both should be fixed before go-live.

Next in the plan: *a customer can change their email address* (`change_email`). Say `/build-next` when ready.