`reorder` is built: a customer gives an `order_id` and gets a new order dated today with the same items, and the new `order_id` back. All 15 tests pass (`python3 -m unittest -q`). An independent checker ran the real flow twice, and two independent reviewers found nothing blocking.

The work is on a new branch, `self-service-reorder`, in three commits; `master` is untouched.

## What I assumed
- **Whose orders:** only the signed-in customer's own. Someone else's order, a missing number, a malformed number, or staff trying a customer's order all get the same "We could not find that order."
- **Removed orders:** an order the customer removed cannot be reordered; it also answers "We could not find that order."
- **Only the items are repeated:** the note and discount code are not carried over, and the new order starts as pending.
- **Something no longer sold:** nothing is ordered, and the customer is told which product, e.g. "Sorry, we no longer sell strudel, so we could not repeat that order."
- **Tapping twice makes two orders**, the same as placing an order twice. I left this for the website to handle by switching the button off after a tap.
- **Date:** always today; unlike `place_order`, the caller cannot supply one.

All of these are in `docs/decisions.md`.

## Where I used your "yes"
I added an automatic test run, `.github/workflows/tests.yml`, which runs the tests on every push. It does nothing until the project is on GitHub (there is no remote yet), so no check has run outside this session. It is its own commit, so it is easy to drop.

## Problems already in the shop, not fixed
These were there before `reorder` and are outside this story. The first two break your house rules and should be fixed before going live:
- **Invoice leaks order numbers:** someone else's order says "You can only print invoices for your own orders." while a missing one says "We could not find that order."
- **Order list rounds wrongly:** one roll shows 190 Ft in the list but 191 Ft as the order total; the rule says 191.
- **Unsold products can be ordered:** `place_order` accepts anything, and afterwards that customer's order list breaks.
- **Removed orders still respond:** a removed order can still get a note, a total and an invoice.
- **Malformed order numbers:** sending a list as the order number crashes `reorder`'s sibling actions instead of giving a plain message (`reorder` itself handles it).

They are listed in `docs/project_status.md`.

Next in the plan: a customer can change their email address (`change_email`) — say `/build-next` when ready.