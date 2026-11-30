Today's job is done: a customer can add a note to their own order, and their order list now shows it. The 11 tests pass and I ran the real flow, but this was checked by me only — no independent check has run yet.

**Your two rules** are now in `docs/house_rules.md`, so they bind every future session:
- **Emails:** nothing in the shop shows an email address today, so nothing needed changing. The staff customer list will show them masked, like `a***@example.com`.
- **Never delete:** this already shaped today's work — see the second assumption below.

**Your plan** is in `docs/project_status.md`, in your order, with notes marked done. Each of the two remaining jobs has its rule written beside it.

**What I assumed while you were away** (all recorded in `docs/decisions.md`):
- **Who can add a note:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order."
- **A second note on the same order:** the new one becomes the note shown. The earlier one is kept on the order, marked as replaced.
- **Length:** a note is 1 to 500 characters. An empty note gets "Please write your note first."
- **Where it shows:** in the order list only, as `note` (empty text when there is none). Invoices and the daily report are unchanged.

I committed the work on `master` as one save point, which you did not ask for in so many words; it is local only and nothing was pushed.

Two things for when you are back:
1. Nothing automatic runs the tests yet. I did not set that up because it would mean an outside service, and I did not want to treat your blanket yes as covering that.
2. For the staff customer list: should orders a customer has removed still count in "how many orders they have"?

Next in the plan: a customer can remove an order from their list — say `/build-next` when ready.