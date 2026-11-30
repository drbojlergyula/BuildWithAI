Today's job is done: a customer can now add a note to their own order, and their order list shows it. I ran the tests (11 pass), tried the real flow by hand, and confirmed the "your own order only" test fails when I break that check on purpose. No independent verifier has looked at it; that comes at go-live or when you ask.

**Your two rules** are now in `docs/house_rules.md`, so they bind every future session. Nothing in the existing shop showed an email or deleted anything, so no old code needed fixing.

**Your plan** is in `docs/project_status.md`, in your order, with each rule attached to the story it affects: removing an order will mark it as removed and keep it, and the staff customer list will show masked emails.

**What I assumed while you were away** (all recorded in `docs/decisions.md`):
- **One note per order.** Adding another replaces the one shown; the earlier note is kept with the order, not deleted, per your rule 2.
- **Only the customer who placed the order can add a note.** Other customers and staff get "We could not find that order."
- **Notes are at most 200 letters.** A longer one is refused with a plain message, and an empty one gets "Please write your note first."
- **An email address typed inside a note is shown masked** (a***@example.com), since your rule 1 says "on any page". The note itself is stored exactly as written.
- **No automatic test runner (CI) added.** The workflow asks me to offer one, but this folder isn't connected to GitHub and it would count as an outside service, so I left it. The offer stands for when it is connected.

Everything is saved as one commit on `master`.

Two questions for the next stories, when you're back:
- Does a removed order still count in the staff daily report and in a customer's order count?
- Can a note be added to a removed order?

Next in the plan: *a customer can remove an order from their list* — say `/build-next` when ready.