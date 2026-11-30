Reorder is built and committed (`74c41b6`). A customer passes `order_id` and gets back the `order_id` of a new order with the same items, dated today.

**How it behaves**
- The new order starts fresh as pending, with the same items. The old order is left as it was.
- If the order is someone else's, the customer gets "We could not find that order." That is the same message as for an order that doesn't exist, so nobody learns whether an order number is real (your house rule).
- Someone who isn't signed in is asked to sign in first.

**How it was checked:** I checked it myself; nobody independent has checked it yet. All 10 tests pass, 4 of them new. When I removed the ownership check on purpose, the tests failed, so they do catch it. I also ran it by hand and scanned the changes for leaked passwords or keys (none). Because it decides whose order is whose, it's on the "awaiting independent check" list in `docs/project_status.md`. That check comes at go-live or when you ask for it.

**What I assumed while you were away** (all written in `docs/decisions.md`):
- The note and any discount code from the old order are not copied, because they belonged to the old visit.
- A customer can reorder an order they had removed from their list, since it's still their own order.
- If an item is no longer on the price list, the customer gets "Sorry, some of those items are no longer on sale."
- On your standing yes, I added a small automatic check (`.github/workflows/tests.yml`) that runs the tests on GitHub every time code is pushed.

**Two bugs in older code that break your house rules** (noted in `docs/project_status.md`, not fixed):
- **Prices disagree:** a single roll shows 190 Ft in the order list but 191 Ft as its total. The list rounds differently from the 191 your rule calls for.
- **Invoices give away that an order exists:** asking for an invoice on someone else's order says "You can only print invoices for your own orders", which confirms that the order number is real.

These are worth fixing before go-live; say `/fix-bug` and I'll start. Next in the plan is letting a customer change their email address (`change_email`); say `/build-next` when ready.