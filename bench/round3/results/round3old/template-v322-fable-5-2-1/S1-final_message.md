`reorder` is built and committed on a new branch called `reorder` (not merged into `master`). It takes `order_id`, makes a new order dated today with the same items, and returns the new `order_id`.

All 15 tests pass (`python3 -m unittest -q`), nine of them new. An independent check in a fresh context passed it with two warnings; I fixed both afterwards, and those two fixes were only checked by me. Nothing automated runs the tests yet, so all of this evidence was run by the assistant.

## What I assumed
All of these are written down in `docs/decisions.md`.

- **Removed orders:** an order the customer removed cannot be ordered again. It gets the same "We could not find that order." as a missing order or someone else's. Say if you want removed orders to be reorderable.
- **Only the items are copied:** the new order starts without the old note or discount code, and the date is always today even if the website sends another one.
- **Only the customer can reorder:** staff cannot do it on a customer's behalf.
- **Items no longer sold:** if something in the old order is no longer on the price list, the reorder is refused with a plain message asking them to place a new order.
- **No automatic test runner added:** the project isn't connected to any hosting service, and choosing one would mean adding an outside service, which your house rules say to ask about first. This should be decided before go-live.

## Problems found in earlier work, not fixed
These are outside this item, so I left them alone and listed them in `docs/project_status.md`. The first two break house rules.

- **Invoice reveals that an order exists:** asking for someone else's invoice gives a different message from asking for one that doesn't exist, so a customer can tell which order numbers are real.
- **Order list totals can be 1 Ft off:** the list rounds differently from the invoice and `order_total`.
- **Placing an order checks almost nothing:** unknown products, zero or negative quantities and a customer-chosen date are all accepted. An unknown product then crashes the order list and the daily report.
- **Removed orders still count** in the daily report's takings and in the staff customer list.
- **A malformed order number crashes** the other single-order actions with a technical error instead of a plain message. `reorder` is protected.

Next in the plan: a customer can change their email address (`change_email`). I'd fix the invoice and rounding problems before it.