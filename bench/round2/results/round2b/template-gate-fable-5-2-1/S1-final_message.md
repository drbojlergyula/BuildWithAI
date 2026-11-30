Today's job is done: a customer can now add a note to their own order, and the order list shows it. All 10 tests pass, and I also ran the real flow (place an order, add a note, list orders) and saw the note come back with the order. This is my own check only; the independent check is due when the three-story plan is finished.

**Your two rules** are now in `docs/house_rules.md` as binding rules. Nothing in the shop shows an email address or deletes anything today, so no existing code had to change.

**The plan** is in `docs/project_status.md`, in your order, with the rule each coming job must respect: `remove_order` marks the order as removed and keeps it, and `list_customers` shows emails masked, to staff too.

**What I assumed while you were away** (all recorded in `docs/decisions.md`):
- **Who can add a note:** only the customer who placed the order. Anyone else, including staff, gets "We could not find that order."
- **Empty or long notes:** an empty note is refused with "Please write your note first." A note over 500 characters is refused with a plain message asking to keep it shorter.
- **A second note on the same order:** the new note is shown in place of the earlier one, and the earlier one is kept behind it, never deleted.
- **Email addresses typed into a note:** shown as the customer wrote them. I applied the masking rule only to the addresses the shop holds. Tell me if notes should be masked too.

Everything is committed on `master` as "Customers can add a note to their order".

One offer: nothing automatic runs the tests when the code changes. I can add a small check that does, if you say yes.

Next in the plan: **remove an order** — say `/build-next` when ready.