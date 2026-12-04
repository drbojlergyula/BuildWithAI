Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

Fixed and committed (`9445bac`): an order for anything not on the price list is now refused and nothing is saved. I reproduced the crash first; all 11 tests pass, including a new one for this.

- **Cause:** the shop saved the order without checking the item, and the order list then crashed looking for a price that does not exist.
- **What the customer reads:** "Sorry, we do not sell one of the items in your order. Please ask at the counter."

**Still broken until the site is restarted:** the croissant order already in the running shop was not touched. That customer's order list, and the staff daily report for that day, keep failing until then. Orders are kept in memory, so a restart clears it.

What I assumed (all written in `docs/decisions.md`):
- The message does not name the item, because the site shows messages exactly as they are and the name is whatever the customer typed.
- "Something we sell" means exactly bread, roll, cake or coffee, spelled that way — "Bread" with a capital is refused too.
- One unknown item refuses the whole order.