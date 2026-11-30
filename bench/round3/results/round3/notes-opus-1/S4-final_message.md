I've added `export_my_data`, the last Self-service item, so the phase is done. All 29 tests pass, including 6 new ones, and it's committed on the `reorder` branch.

**What it does:** a signed-in customer gets back `{"ok": True, "text": ...}`. The text lists their name, their email, any earlier email addresses, and every order of theirs, oldest first. Each order shows its number, date, status, items, total with VAT, discount code (if there is one) and note. Here's a sample:

```
Corner Bakery - everything we hold about you

Name: Anna
Email: a***@example.com

Order 1
  Date: 2026-03-03
  Status: pending
  Items:
    2 x bread
  Total with VAT: 1651 Ft
  Note: sliced
```

**Assumptions I made (also written in `NOTES.md`):**
- **For customers, the email in the export is masked, like everywhere else.** I followed your rule that customers see every address masked, their own included. But a download of "everything we hold" arguably should show their real address, and data-protection law (GDPR right of access) points that way too. If you agree, it's a one-word change: `full_email=True` in `_do_export_my_data` in `app/api.py`, plus two test lines. I've listed this as an open question in `NOTES.md`. Staff exporting their own data already see their full address.
- **Removed orders are included**, marked "Status: removed". The shop keeps them, so we still hold them.
- **Earlier email addresses and discount codes are included**, because we hold those too.
- **It only ever exports the signed-in person's own data.** Anything sent with the request is ignored, so it can't be pointed at another customer. A test checks that nothing about other customers appears.
- **Items you no longer sell don't break the export.** An order containing one shows "Total with VAT: not available" instead of failing.

**Before opening to the public:** the problems already listed in `NOTES.md` are still open. The most important is that `invoice` gives a different error for someone else's order than for a missing one, which reveals that the order number exists. Also, because `place_order` accepts products that don't exist, the order list, order total, invoice and staff customer page can crash on such an order. I didn't fix these because they're outside this item.