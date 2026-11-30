`reorder` is built: it takes `order_id`, makes a new order dated today with the same items, and returns the new `order_id`. All 13 tests pass (`python3 -m unittest -q`), and a separate checker agent exercised it with its own hostile inputs and found it sound. Both checks ran on this machine only.

The work is committed on a new branch, `feature/reorder`, not on `master`.

## What I assumed
- **Other people's orders:** someone else's order, a missing order number and a badly formed one all give the same "We could not find that order." This follows your house rule about never revealing whether an order number exists. Staff cannot reorder a customer's order either.
- **Removed orders:** an order the customer removed cannot be reordered and answers the same way as a missing one.
- **What is copied:** only the items. The note and discount code stay with the old order; the new one starts as pending and is priced at today's prices.
- **Items no longer sold:** the reorder is refused with "Sorry, something in that order is no longer on sale."
- **Clicking twice:** makes two orders; I added no duplicate protection.

These are written into `docs/decisions.md`.

## Problems that were already there — not fixed
I left these alone because they are outside this item; the first two break a house rule.
- **Invoices reveal that someone else's order exists.** Another customer's order number gets "You can only print invoices for your own orders", while a missing one gets "We could not find that order."
- **The order list is 1 Ft low on some totals.** One roll shows 190 Ft in the list but 191 Ft on the invoice, because the list does its own rounding.
- **`place_order` accepts things you do not sell**, and quantities of zero or less. Such an order then crashes its own total and the staff daily report for that day.
- **A badly formed order number crashes the other order actions** instead of giving a plain-words message. `reorder` is guarded against this.
- **Notes and totals still work on removed orders**, although the list hides them.

They are listed in `docs/project_status.md` so they are not lost before go-live.

## One decision for you
I did not add an automatic test run (CI), although the project rules say to offer one. It would be an outside service, and I did not want to stretch your blanket yes that far. Say the word and I will add it.

Next in the plan: a customer can change their email address (`change_email`).