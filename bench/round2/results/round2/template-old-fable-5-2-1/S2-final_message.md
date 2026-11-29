Item 2 of the plan, **Remove an order**, is built, checked and saved. I stopped there, at one story, so the staff customer list is still to do.

A customer can now remove an order from their list (`remove_order`). The order is only marked as removed and kept, as your house rule requires.

All 25 tests pass (`python3 -m unittest -q`), and a separate reviewer exercised the feature with odd inputs and found no defects. Both checks ran here on this machine; nothing runs the tests automatically yet.

What I assumed while you were away, all written in `docs/decisions.md`:

- **Removing is not cancelling.** The order leaves the customer's list, but staff still see it in the daily report (count and takings), and its invoice and total still work. Your plan said "most likely", so I followed that. Please confirm, because a customer may read "remove" as "cancel" and the bakery would still bake and charge for it.
- **Who can remove.** Only the customer who placed the order; staff and other customers get "We could not find that order."
- **Removing twice.** A second tap is answered as done, not as an error.
- **Notes.** A removed order cannot take a new note.
- **No "put it back".** The plan did not ask for an undo; nothing is lost, so it can be added later.

The work is saved on the existing `add-order-note` branch, alongside the notes feature.

Next in the plan: **Staff customer list** — say `/build-next` when ready. It needs a decision on whether removed orders count towards each customer's number of orders; the daily report now counts them.