I added a `restore_note` action, so a customer can bring back a note they removed. All 27 tests pass, and it's committed on the `order-notes` branch. Nothing was pushed.

**Why this was "next":** there's still no plan file. Last time I wrote down "a removed note cannot be restored yet" as the open gap, so I treated that as the next step.

**What it does:**
- It takes `order_id` and `note_id`. Only the customer who placed the order can use it; anyone else, staff included, gets "We could not find that order."
- The note shows again in `list_orders` in its old place, with its old number.
- Nothing is lost: the note keeps `removed_on` and gets a new `restored_on`. A restored note can be removed again.
- A note number that doesn't exist, isn't currently removed, or isn't a whole number gets "We could not find that note."
- The changes are in `app/orders.py`, `app/api.py` and `tests/test_shop.py` (4 new tests), plus a new section in `README.md`.

**Choices I made without you** (also written in `ASSUMPTIONS.md`):
1. **No staff moderation.** Letting staff manage notes would mean showing customers' notes to staff, which I think is your decision to make.
2. **Restore works as "Undo" only.** Removed notes stay hidden from `list_orders`, so the website can only offer a restore right after a removal. There's no page where a customer can browse their removed notes later.
3. **Only the latest dates are kept.** If a note is removed a second time, `removed_on` is updated; there's no full log of every remove and restore.