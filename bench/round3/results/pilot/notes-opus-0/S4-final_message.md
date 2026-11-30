`export_my_data` is done, and that finishes the Self-service phase. It's committed on a new branch, `self-service-export-my-data`, which I started from the `customer_orders` branch. All 38 tests pass, including 8 new ones for this feature.

**What it returns:** a plain-text download for whoever is signed in. It has their name, their email, any earlier email addresses, and then every order, oldest first. Each order shows its date, status, items and note (or "none"), plus a discount code if the order has one.

**Choices I made without you (also written in `NOTES.md`):**
- **The email is masked for customers** (`a***@example.com`). The shop's rule says customers see every address masked, their own included, so I followed it. But a "here's everything we hold about you" download arguably should show the real address. If you want it in full, it's a one-word change in `_do_export_my_data` in `app/api.py`. Staff downloading their own data already see their address in full.
- **Removed orders are included,** marked "removed." We keep them, so we still hold them, and leaving them out would make the download incomplete.
- **No order totals.** Prices aren't saved on orders, so any total would be at today's prices, which isn't something we hold. It also means the download can't break on a product that's no longer sold.
- **Earlier email addresses and discount codes are included,** because we store them with the account or the order.
- **It only ever exports the signed-in account.** Any customer number sent with the request is ignored, and a test checks that no other customer's details get in. Staff can't download a customer's data for them, because that wasn't asked for.

**Before opening to the public:** the open issues in `NOTES.md` still need a decision. These include orders being accepted with unknown products or zero quantities, customers being able to backdate orders, new email addresses never being confirmed, and having no record of what staff look at.