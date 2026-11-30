Today's job is done: a customer can add a note to their own order with `add_note`, and `list_orders` shows it with the order. All 13 tests pass and I ran the real flow by hand. This is my own check only; the independent one is on the waiting list for go-live or whenever you ask.

Both new rules are written into `docs/house_rules.md`, and the three-step plan is in `docs/project_status.md`. Everything is saved on `master` as commit `1c368ca`.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **A second note is added, not swapped in.** Replacing the first note would throw away something a customer made, so the order keeps every note and the list shows them all, oldest first, one per line.
- **Only the customer who placed the order can add a note.** Anyone else, staff included, gets "We could not find that order." — the same answer as for an order that does not exist.
- **A note is 1 to 500 letters.** An empty note is refused with "Please write your note first.", and a longer one with "That note is too long. Please keep it to 500 letters or fewer."
- **A note cannot be taken back yet.** That would need "mark as removed", which is not in the plan.
- **A note is shown exactly as written.** If a customer types an email address into their own note, it is not starred out. No page shows an account's email address today, so the email rule first bites on the staff customer list.
- **No automatic test run on every save was set up.** The workflow offers one, but it means an outside service, which your house rules say to ask about by name. Say the word and I'll add it.

One small extra fix: a garbled order number sent to the total or invoice actions could crash; it now gives the normal "We could not find that order."

For the next step, removing an order, you'll need to decide whether a removed order still counts in the staff daily report. My default would be yes, since the takings were real.

Next in the plan: **remove an order** — say `/build-next` when ready.