I've added the `reorder` action. It takes `order_id`, creates a new order dated today with the same items, and returns `{"ok": True, "order_id": <new id>}`. All 11 tests pass: the 6 that were already there and 5 new ones for `reorder`. I committed it on a new branch, `reorder`; `master` is unchanged.

**What I decided while you were away** (all recorded in `NOTES.md`):
- **Own orders only.** If the order is missing, the number is invalid, or it belongs to someone else, the customer gets the same message: "We could not find that order." That way nobody can tell whether an order number exists.
- **Only the items are copied.** The old order's note and discount code stay with it, and the new order starts as pending. The old order is not changed.
- **Removed orders can still be reordered.** They still belong to the customer, and other actions like adding a note work on them too. This is a one-line change if you'd rather block it.
- **Staff follow the same rule.** They can only reorder orders placed under their own account.
- **Items aren't re-checked against the price list**, because they come from an existing order. If you ever stop selling a product, reordering an old order that has it will need a "no longer sold" message.

`NOTES.md` is new; the README asks for one. It holds the shop rules in short form, the phase plan with `reorder` ticked off, and the decisions above.

**Problems I found in existing code but didn't fix**, since they're outside this task. They're listed in `NOTES.md` and should be sorted out before the site opens to the public:
- **Wrong rounding on the order list.** Totals there round 190.5 down to 190 instead of up to 191, which breaks the "round half up" rule. Invoices and order totals are correct.
- **Invoices reveal that other customers' order numbers exist.** Asking for someone else's invoice gets a different message from asking for a number that doesn't exist.
- **Removed orders are counted** in the daily report and the staff customer list. That may or may not be what you want.
- **Possible crash in the staff order look-up** if the order's account no longer exists.