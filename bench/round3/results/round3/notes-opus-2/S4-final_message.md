I've added `export_my_data`, so the Self-service phase is finished. All 31 tests pass, and it's committed to `customer-orders` as `37d64ee`. The choices I made are written up in `NOTES.md`.

**What it does:** it takes no settings and returns `{"ok": True, "text": ...}` for whoever is signed in, and only for them. If someone passes an `account_id`, it's ignored. Someone who isn't signed in gets "Please sign in first." The text has:
- Their name and email.
- Their earlier email addresses (the ones `change_email` keeps).
- Every order, oldest first. For each order: number, date, status, items, total with VAT, discount code and note.

**Choices I made without you:**
- **More than you listed.** You said "everything we hold", so the export also includes earlier email addresses, discount codes, dates, statuses and totals.
- **Removed orders are included**, marked "removed", because we still hold them.
- **Customers see their email masked** (like `a***@example.com`), earlier addresses too. Staff see theirs in full. I did this because the README says customers see addresses masked, "their own included". But a data export with a masked email is arguably incomplete. **This one is your call:** to show full addresses, change `show_full_email=session.is_staff` to `True` in `_do_export_my_data` and update the masking test.
- **Notes can't pose as other lines.** If a note runs onto more than one line, the extra lines are indented under "Note:". So a note containing "Email: …" can't look like a real email line.
- **Unknown products don't break it.** If an order has a product that isn't on the price list, the export still works and shows "Total with VAT: not available".

**Before opening to the public:** I added one new problem to the "Problems spotted" list in `NOTES.md`. `place_order` accepts any product name and any quantity, and an unknown product makes `list_orders`, `order_total`, `daily_report` and `invoice` crash. The problems that were already on that list are still unfixed. The worst is that `invoice` gives a different message for another customer's order than for a missing one, which tells people that order number exists.