The `reorder` action is done, and all 12 tests pass (6 of them new). I committed it on a new branch, `reorder`, and left `master` alone.

**How it works** (`app/api.py`, `_do_reorder`): it takes `order_id`, creates a new order dated today with the same items, and returns `{"ok": True, "order_id": <new id>}`. The old order is left exactly as it was.

**What I assumed, since you were away** (also written in `NOTES.md`):
- **Own orders only.** If the order doesn't exist, belongs to someone else, or was removed, the customer gets the same message: "We could not find that order." That way they can't tell whether another customer's order number exists.
- **Removed orders can't be reordered.** The customer took them off their list, so I treat them as gone.
- **Only the items are copied.** The new order starts as pending, with no note and no discount code.
- **Items we no longer sell block the reorder.** The customer gets a plain message explaining why. Without this, working out the total would crash later.
- **Staff follow the same rule.** They can reorder their own orders, but there's no "reorder for a customer" option because nobody asked for one.

**`NOTES.md`:** I created it, as the README asks. It holds your rules, the phase plan with item 1 ticked off, and the decisions above.

**Problems in the existing code that I found but did not fix**, since they're outside this item (listed in `NOTES.md`):
- `invoice` gives a different error for someone else's order than for a missing one. That tells a customer the order number exists, which breaks your privacy rule.
- The order list works out totals with ordinary rounding instead of the shop's round-half-up rule (`money.gross`), so a total can be off by 1 Ft.
- `place_order` doesn't check that the products exist or that quantities make sense.

The `invoice` leak should be fixed before the shop opens to the public.