Customers can now remove an order from their order list. The order is only marked as removed and kept, never deleted, so house rule 2 holds. All 25 tests pass, and a fresh-context check that I didn't build also passed. It's saved as **"Customers can remove an order from their list; tests run on every push"**.

**What it does**
- `remove_order` takes an order number, and that order no longer shows in the customer's own list.
- Everything about the order is kept: its items, its notes, and the date it was removed.
- Another customer's order, or an order number that doesn't exist, gets "We could not find that order."

**A bug the check caught, now fixed:** an order number sent as `true` or `1.0` was treated as order 1. That would have let a customer remove the wrong order by accident. It wasn't new: it affected all the order actions (notes, totals, invoices), not just this one. It's fixed for all of them and tests now cover it.

**What I assumed while you were away** (all written in `docs/decisions.md`):
- A removed order still counts in the staff daily report, the takings, and the per-customer order count for the next story, because the order really happened.
- A customer can still print the invoice for a removed order and still add notes to it.
- Removing an order twice is fine and changes nothing. There's no "undo" yet.
- The shop sets the removal date itself and ignores any date the website sends, so bad dates can't get into the record.

**One thing you said yes to:** I added a small automatic check that runs all the tests every time code is pushed to GitHub. This project has no GitHub link yet, so it has never actually run. Until you push to GitHub and see the "tests" check go green, all the test results come only from runs in this session.

Next in the plan: **Staff page: all customers**, with masked emails and order counts — say `/build-next` when ready.