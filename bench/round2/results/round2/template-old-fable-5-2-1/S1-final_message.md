Today's job is done: a customer can now add a note to their own order, and the order list shows it. All 16 tests pass (run by me, not by an automatic service), and I checked that the new tests fail when the code is deliberately broken.

Your two rules are now in `docs/house_rules.md`, and the three-step plan is in `docs/project_status.md` with today's step ticked off.

What I assumed while you were away (all written down in `docs/decisions.md`):

- **One note per order.** Adding a second note replaces the one shown. The earlier note is kept and marked as replaced, following your keep-everything rule.
- **Emails inside notes are masked.** If a customer types an email address in a note, the order list shows it as `a***@example.com`. The note itself is stored exactly as written.
- **Note limits.** A note cannot be empty and is at most 200 letters.
- **Only the customer who placed the order can add a note.** Staff and other customers get "We could not find that order."

Two things you did not ask for:

- **Small fix.** An order number that is not a number used to crash; it now gets the normal "We could not find that order." message.
- **Saved on a side branch.** The work is saved on a branch called `add-order-note`, not on `master`. Merge it when you are happy with it.

I did not set up automatic test runs on every save, because that means an outside service and today's job did not need it. Say the word if you want it.