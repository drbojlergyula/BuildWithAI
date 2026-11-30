Customers can now add a note to their order, and their order list shows it. Your two rules are written into the house rules, and your three-step plan is in the project status.

**How notes work**
- A customer adds a note to one of their own orders. If they try someone else's order, they get "We could not find that order."
- A blank note is refused with "Please write your note first." A note longer than 500 characters is refused with a short, friendly message.
- The order list shows each order's newest note, plus all of its earlier notes.

**How your two rules shaped it**
- **No deleting:** adding a second note doesn't replace the first, because replacing it would delete something the customer wrote. Both are kept.
- **No full emails:** if a customer types an email address into a note, the list shows it as `k***@x.hu`. Their original words are still stored unchanged.

**Checks:** all 17 tests pass, 11 of them new. I broke the "only your own order" check on purpose to make sure a test catches it, and it does. I also tried it by hand and ran a scan for passwords or keys accidentally left in the code; it found none. Because this change decides who can write on whose order, it's on the "awaiting independent check" list. That second check happens at go-live or whenever you ask.

**What I assumed while you were away** (each is recorded in `docs/decisions.md`):
- An order with no note shows "no note" (technically `None`).
- Notes can be added to an order whatever its status.
- The 500-character limit is my choice; tell me if you want a different number.

**For the next two jobs:**
- **Remove an order:** it will be marked as removed and kept, never deleted. Still to decide: does a removed order still count in the staff daily report and takings? I'd say yes, since the bread was still baked.
- **Staff customer list:** emails will show as a***@example.com. Still to decide: do removed orders count in each customer's order total?

The work is saved in two commits on a new branch, `order-notes`, not on the main branch, so you can look before merging. Optional: I could set up automatic test runs every time code is saved to GitHub. Just say yes.

Next in the plan: removing an order from the list. Type `/build-next` when you're ready.