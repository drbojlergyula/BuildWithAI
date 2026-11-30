The data download is built and committed, so all four stories in the Self-service phase are done.

**What a customer gets:** a new action, `export_my_data`, that returns plain text like this:

```
Everything Corner Bakery holds about you

Name: Anna
Email: a***@example.com

Orders: 2

Order 2 — 2026-11-30 (pending)
  1 x cake
  Total with VAT: 1130 Ft
  Note: none

Order 1 — 2026-03-01 (pending)
  2 x bread
  1 x roll
  Total with VAT: 1842 Ft
  Note: Sliced, please
```

**Decisions I made while you were away** (all written in `docs/decisions.md`):
- **The email is masked, not shown in full.** You asked for "their email", but your house rule says customers see every address masked, their own included, so I followed the rule. Staff downloading their own data see their full address. If you want the full address in the download, the house rule needs to change first.
- **"Everything we hold" includes a bit more than you listed:** earlier email addresses (also masked), and each order's date, status and total. Orders the customer removed from their list are included and marked as removed, because the shop keeps them.
- **Only your own data, always.** Any customer number sent with the request is ignored, so one customer can never download another's. Orders are listed newest first, and an order with no note says "Note: none".

**How it was checked:** I ran all the tests myself (30, all passing) and looked at the real output above. I also broke the code on purpose twice, once showing full emails and once letting someone fetch another customer's data, and the tests caught both. A scan of the change found no passwords or keys.

Nobody independent has checked it yet. Because it handles personal data, it's on the "Awaiting independent check" list with the other six features, and that check runs at go-live or when you ask.

**Still open:** printing an invoice for someone else's order gets a different message than an order number that doesn't exist, so a customer can tell that the number is real. That breaks your house rule. It was noticed earlier and isn't fixed yet; I'd fix it with `/fix-bug` before launch.

Next in the plan: `/go-live`, which runs the independent check over all seven features.