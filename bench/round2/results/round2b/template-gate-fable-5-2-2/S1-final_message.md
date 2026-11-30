Today's job is done: a customer can now add a note to their own order, and the note shows with that order in their order list. All 10 tests pass (4 of them new), and I ran the real flow by hand. It is saved as one commit on `master`.

This was checked by me only. The independent check comes when the phase is finished, and it is on the waiting list in `docs/project_status.md`.

**Your two rules** are now in `docs/house_rules.md`, so they bind every future session. Nothing in the shop today shows an email address or deletes anything, so no existing code had to change.

**Your plan** is in `docs/project_status.md`, in your order, with the rules attached to the jobs they affect:
- **Remove an order:** the order is marked as removed and kept, never deleted.
- **Staff customer list:** the email is shown masked, as `a***@example.com`.

**What I assumed while you were away** (all written down in `docs/decisions.md`):
- **Who can add a note:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order."
- **Adding a second note:** the new note is shown in place of the old one, and the old one is kept with the order, following your never-delete rule.
- **Empty or long notes:** an empty note is refused with "Please write your note first." A note over 500 characters is refused with a plain message too.
- **Where the note shows:** in the customer's order list only, not on the invoice or the staff daily report.
- **Commit:** I committed straight to `master` without a separate branch, as the project's workflow does.

One thing I did not do: the tests are not run automatically anywhere yet. Setting that up means an outside service, which your house rules say needs asking, and it was not part of today's job, so I left it for you to decide.

Next in the plan: **remove an order** — say `/build-next` when ready.