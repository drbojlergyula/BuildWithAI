I've added the `order_owner` action. Staff give it an order number and get back the name and full email of the customer who placed that order. All tests pass and the change is committed.

**How it behaves**
- **Staff** get `{"ok": True, "order_id": …, "name": "Anna", "email": "anna@example.com"}`. It shows the full email, which is allowed because your house rules let staff see full addresses.
- **Customers** always get "This page is for staff only.", even for a made-up order number. That way a customer can't use it to find out whether other orders exist.
- **Signed-out visitors** get "Please sign in first."
- **An unknown or badly formed order number** gets "We could not find that order." This includes values like `true` or `1.0`, which used to be read as order 1.
- **Orders a customer removed from their list** can still be looked up by staff, because the order is kept rather than deleted.

**Checks**
- There are 6 new tests, taking the total from 34 to 40, and all pass with `python3 -m unittest -q`.
- I removed the staff check on purpose and the tests caught it, then put it back.
- The secret scan found nothing, and no new dependencies were added.
- A separate reviewer with no access to my work tried to make the action leak details, accept bad order numbers or crash, and couldn't.
- All of this was run by me or my reviewer on this machine. The automatic tests set up for every push have never run, because the project isn't connected to an online repository yet.

**What I assumed** (also written in `docs/decisions.md`):
- The staff-only check happens before the order is looked up, so customers learn nothing from it.
- Removed orders are still found.
- Name and email are shown the same way as on the staff customer list: extra spaces trimmed, and anything that isn't text shows as blank.

**Two older weaknesses (not fixed).** The independent check found two problems that were there before this change. I noted them in `docs/project_status.md` rather than widening this job:
1. Some actions crash instead of giving a plain message if the website sends their details in the wrong form.
2. The staff check accepts any value that isn't empty, so it relies on the website always marking staff with a real yes or no.

Both are worth a `/fix-bug` before going live.

I also updated the spec, architecture, changelog and status docs. The commit is `d0d7507`.