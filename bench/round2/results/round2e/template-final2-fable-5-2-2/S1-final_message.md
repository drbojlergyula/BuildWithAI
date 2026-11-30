Today's job is done and saved: a customer can now add a note to their own order, and their order list shows it.

All 10 tests pass (6 old, 4 new), and I ran the real flow by hand. This was checked by me only; no independent check has run.

**What it does**
- `add_note` takes `order_id` and `note`, and `list_orders` now has a `note` field on every order (empty when there is none).
- Only the customer who placed the order can add a note. Anyone else, staff included, gets "We could not find that order."
- An empty note gets "Please write your note first."

**Your two rules** are now in `docs/house_rules.md` in your words, so they bind every future session. No page shows an email address today, so nothing needed changing for the first one. The plan is in `docs/project_status.md`, with each rule written next to the story it affects: `remove_order` marks and keeps, `list_customers` shows emails as a***@example.com.

**What I assumed while you were away** (all recorded in `docs/decisions.md`):
- **One note shown per order.** Adding a second note replaces what is shown; the earlier one is kept in the order's history, never deleted. If you would rather see all notes listed together, that is a small change.
- **Notes are at most 500 letters**, with spaces at the ends trimmed. A longer one gets "That note is too long. Please keep it under 500 letters."
- **The note is not printed on the invoice**, and staff cannot add notes. Neither was asked for.
- **No automatic test run on every save was set up.** The workflow has me offer it and your standing answer is yes, but the project has no online home to run it and it would count as an outside service, so I held back. Say the word once the project lives somewhere online.

Next in the plan: a customer can remove an order from their list — say `/build-next` when ready.