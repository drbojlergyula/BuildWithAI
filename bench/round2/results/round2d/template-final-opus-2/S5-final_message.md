Staff can now look up who placed an order. They give an order number and see the customer's name and full email address. All 42 tests pass, and the change is committed on the `order-notes` branch.

**What it does**
- `order_owner` with `order_id` returns the order number, the customer's name, their full email address, and whether the customer removed the order. For example, `{"ok": True, "order_id": 1, "name": "Zoe", "email": "zoe.smith@example.com", "removed": False}`.
- Customers who try it get "This page is for staff only.", even for their own order. Your house rule says customers never see their own full email address, so this has to be the case.
- An order number that doesn't exist gets "We could not find that order."

**How it was checked**
- I added 5 tests covering: staff can see the owner, removed orders still show the owner, unknown order numbers, customers are refused, and signed-out visitors are refused. I also added the new action to the existing test that makes sure no customer page ever shows a full email.
- I switched the staff-only check off on purpose and two tests failed, so the tests really do catch that mistake. Then I put the check back.
- I ran a scan for passwords and keys accidentally left in the change, and it was clean.
- Because this shows personal details, it counts as a higher-risk change under your project's rules. I ran these checks myself; nobody else has reviewed it yet. That review comes at `/go-live`, or sooner if you ask.

**What I assumed (all recorded in `docs/decisions.md`)**
1. Customers are turned away before the order is even looked up, so they can't use it to find out which order numbers exist.
2. It still works for orders the customer removed, and it tells staff the order was removed. Staff already see removed orders in the daily report and the customer list.
3. I added it to phase 2's status as a request from you on top of the original plan.

I also updated the spec, the architecture notes and the changelog.

**Possible next steps:** `/go-live` for the independent check, or fix the open bug where ordering something the shop doesn't sell (like "pie") crashes.