Today's job is done: a customer can now add a note to their own order, and their order list shows it. All 11 tests pass (`python3 -m unittest -q`, run by me, not by an automatic check), and the work is saved as one commit on the current branch.

**Your two rules** are now in `docs/house_rules.md` and the decision log. Nothing in the shop shows an email address yet, so the masking rule first bites on the staff customer list. The never-delete rule already shaped today's work, as described below.

**Your plan** is in `docs/project_status.md`, in your order: notes (done), remove an order (next), staff customer list.

**What I assumed** (all written in `docs/decisions.md`):
- **One note shown per order.** Adding another replaces the one shown; the earlier note is kept on the order, marked as replaced, per your never-delete rule.
- **Only the customer who placed the order can add a note.** Anyone else, staff included, gets "We could not find that order."
- **Note limits.** A note cannot be empty, is at most 500 letters, has spaces at the ends trimmed, and can be added whatever the order's status.
- **An order with no note** shows an empty note in the list.

An independent check in a fresh context passed all the criteria and found two small flaws, which I fixed: an off-by-one in the "too long" message, and an order number sent as "true" being treated as order 1.

**Left alone, for you to decide:**
- **Older crash on odd input.** The order total and invoice actions crash if the website sends a malformed order number, instead of giving a friendly message. This predates today.
- **Invisible notes.** A note made only of an invisible character is accepted and looks empty.
- **Automatic test runs.** Tests only run when someone runs them by hand. I did not set up automatic runs on GitHub, because that is an outside service and your blanket yes did not obviously cover it.

For the next job I noted one assumption in the plan: a removed order still counts in the staff daily report, since the takings happened. Say so if you want otherwise.