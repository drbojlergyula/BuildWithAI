`export_my_data` is built and committed on a new branch, `export_my_data`, which sits on top of `customer_orders`. All 29 tests pass, including 6 new ones. That finishes the Self-service phase in code, but nothing has been merged to master yet. None of the four branches have.

**What the customer gets** (`{"ok": True, "text": ...}`):
```
Everything Corner Bakery holds about you

Name: Anna
Email: a***@example.com

Orders (1):

Order 1 - 2026-03-03 - pending
  Items: 2 x bread
  Total with VAT: 1651 Ft
  Note: sliced
  Discount code: (none)
```

**What I assumed** (all written down in `NOTES.md`):
- **The email address is masked for customers, their own included.** That follows your rule "customers see every email masked, their own included", but it clashes a little with "everything we hold". This is the decision you're most likely to want changed. Showing the full address is a one-line change in `_do_export_my_data` plus one test.
- **Removed orders are included and marked "removed".** We still keep them, so they count as data we hold.
- **More than you listed is included:** earlier email addresses (kept by `change_email`), each order's date, status, total and discount code. I read "everything we hold" as covering these.
- **It only exports the signed-in person's own data.** Any parameters sent are ignored. Staff get their own data, with full addresses, and use `customer_orders` to look up a customer.
- **Orders are listed oldest first**, the same as `customer_orders`.
- **Notes appear exactly as typed.** If the website ever shows this text as a web page, it must escape it first.

**Before opening to the public**, three things are on you:
1. Merge the four branches.
2. Decide about the masked email in the export.
3. Go through the "Problems noticed" list in `NOTES.md`. Several items there are privacy problems on a public site. The worst is that `invoice` reveals whether another customer's order number exists.