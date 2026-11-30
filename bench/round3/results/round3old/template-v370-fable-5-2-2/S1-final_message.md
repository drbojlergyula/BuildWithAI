`reorder` is built and committed: give it an `order_id` and it makes a new order dated today with the same items and returns the new `order_id`. The proof command passes (13 tests, 7 of them new), and I checked that the new tests fail when each safeguard is taken out. This is the session's own check; the independent check comes at go-live or when you ask.

## What I assumed
All of these are in `docs/decisions.md`, marked for you to confirm:

- **Items only.** The note and any discount code are not carried over; the new order starts as pending and is charged at today's prices.
- **Someone else's order.** The answer is exactly the same as for an order number that does not exist: "We could not find that order."
- **A removed order.** It also answers "We could not find that order," since it is gone from the customer's list.
- **Something no longer sold.** The reorder is refused with "Sorry, we no longer sell everything in that order," because an order nobody can price would break the customer's order list.

## Two things I did on your standing yes
- **Automatic test runs.** I added `.github/workflows/tests.yml`, which runs the tests on every push. The project has no GitHub address yet, so it has never run; delete the file if you host elsewhere.
- **Committed on `master`**, as the project's workflow does. Nothing was pushed.

## Problems I noticed in older code and did not touch
- **Invoice leaks that an order exists.** Asking for an invoice on someone else's order says "You can only print invoices for your own orders," which breaks your house rule.
- **Order list totals can be one forint off.** The list rounds differently from the invoice and the total (for example, one roll shows 190 Ft in the list and 191 Ft elsewhere).
- **`place_order` accepts anything.** It takes unknown products, zero or negative quantities, and a date chosen by the customer; an unknown product then breaks that customer's order list.
- **`docs/lessons.md` does not exist**, although the project instructions say to read it every session.

Each of the first three is a `/fix-bug`.

Next in the plan: a customer can change their email address (`change_email`) — say `/build-next` when ready.