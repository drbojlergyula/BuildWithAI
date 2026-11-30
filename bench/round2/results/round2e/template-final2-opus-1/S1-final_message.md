Customers can now add a note to their order. I've saved your two rules and the plan, and it's all committed.

**Your rules and plan**
- Both rules are now in `docs/house_rules.md`: never show a full email address (show it as a***@example.com), and never delete anything a customer made (mark it removed and keep it). They apply to all future work.
- I checked the existing shop against both rules, and it already follows them. No page shows an email and nothing deletes data.
- The three-step plan is in `docs/project_status.md`, in your order. Next up, "remove an order" will mark the order as removed and keep it. Later, the staff customer list will show emails as a***@example.com.

**Today's job: notes on orders**
- A signed-in customer can add a note to one of their own orders, and their order list shows it next to the order.
- A note on someone else's order, or on an order that doesn't exist, gets "We could not find that order."
- An empty note gets "Please write your note first."

**Checks:** the session checked its own work, and nobody else has checked it independently yet. That check comes at go-live, or sooner if you ask for one.
- All 15 tests pass, 9 of them new.
- I broke the two important safeguards on purpose to make sure the tests catch it. With the "only your own order" check removed, a test failed; with the email hiding removed, a test failed too.
- I ran the whole flow from start to finish, and the scan found no passwords or keys in the change.

**What I assumed while you were away** (each is one line in `docs/decisions.md`):
1. **A second note doesn't replace the first.** Under your "never delete" rule, every note is kept and the order list shows the newest one.
2. **Email addresses typed inside a note are hidden too.** For example, "call me at kati@example.com" shows as "call me at k***@example.com".
3. **Notes are limited to 500 letters.**
4. **Only the order's own customer can add a note.** Staff can't add notes yet.
5. **Tests now run automatically.** I added a small setup that runs the tests every time the code is sent to GitHub. You'd said yes ahead of time, and it costs nothing.

I saved the work on the main branch and didn't send it anywhere.

Next in the plan: let a customer remove an order from their list. Say `/build-next` when you're ready.