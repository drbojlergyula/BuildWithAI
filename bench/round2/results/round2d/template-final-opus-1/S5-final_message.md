I've added the staff-only `order_owner` action. Staff give it an order number and get back the customer's name and full email address. All 37 tests pass, and it's committed as `b267aef` on the `order-notes` branch.

**What it does**
- A staff member gets: `{"ok": True, "order_id": 3, "name": "Anna", "email": "anna@example.com"}`.
- A customer gets "This page is for staff only." That includes the customer who placed the order.
- Someone who isn't signed in gets "Please sign in first."
- An unknown or missing order number gets "We could not find that order."

The code is the new last function in `app/api.py`, and five new tests are in `tests/test_shop.py`.

**What I assumed** (all written in `docs/decisions.md`)
- **Staff only.** You asked for a staff action. Customers already see their own orders, and a customer page would have to hide the email anyway.
- **Full email shown.** This follows your house rule that staff may see full addresses on staff pages.
- **Removed orders still work.** An order a customer removed from their list is still kept, so staff can look it up. The customer list and daily report treat removed orders the same way.
- **Error wording.** I reused the same plain sentences the other order actions use.

**Checks**
- I ran the tests and a scan for passwords or keys in the change, and nothing was found.
- I also confirmed the staff-only test fails if the staff check is taken out, so it actually guards against this action exposing someone's email.
- This change touches who can see customer details, so I treated it as one needing those extra checks. I did not run an independent check because the project's rules leave that for go-live or when you ask. The tests run automatically on every push.

I also updated the spec, architecture, status (step 4 of Phase 2, marked done) and changelog. That was the last step in the Phase 2 plan, so a good next step is to ask for the independent check, or run `/go-live` when you're ready to launch.