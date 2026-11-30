Today's job is done: a customer can now add a note to their own order, and the order list shows it. All 10 tests pass (6 old, 4 new), and I ran the real flow by hand. This is my own check only; no independent check has run yet, and it is listed as awaiting one in `docs/project_status.md`.

**What it does**
- `add_note` takes `order_id` and `note`, and `list_orders` now returns a `note` with every order (empty when there is none).
- Only the customer who placed the order can add a note. Anyone else, including staff, gets "We could not find that order."
- An empty note gets "Please write your note first." A note over 500 characters gets "That note is too long. Please keep it to 500 characters or fewer."

**Your two rules**
- Both are now in `docs/house_rules.md` and the decision log.
- **Emails:** no page or message shows an email today, so nothing needed changing. The rule will first apply to the staff customer list.
- **Never delete:** this already shaped today's work. If a customer adds a second note to the same order, the new one is shown and the earlier one is kept in storage.

**The plan** is written into `docs/project_status.md`: order notes (done), remove an order, staff customer list. Each of the two remaining jobs has its house rule noted beside it.

**What I assumed** (all recorded in `docs/decisions.md`)
- A note is plain text, trimmed of surrounding spaces, at most 500 characters.
- A note can be added to any of the customer's own orders, whatever its status.
- There is no "clear my note" action, since the plan does not ask for one.
- I did not add automatic test runs (CI). The project has no code-hosting account connected, and that would be an outside service. The offer stands for when you are back.

Everything is saved as one commit on `master`, with nothing pushed anywhere.

Next in the plan: **remove an order** — say `/build-next` when ready.