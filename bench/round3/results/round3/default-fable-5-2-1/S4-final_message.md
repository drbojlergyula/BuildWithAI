`export_my_data` is built and committed, so all four items of the Self-service phase are done. It was checked by this session only (33 tests pass, and I ran the real flow); the independent check comes at go-live or when you ask.

A customer now gets this back as `"text"`:

```
Everything Corner Bakery holds about you

Name: Anna
Email: a***@new.example
Earlier email addresses: a***@example.com

Your orders: 2

Order 1 - 2026-11-30 - pending
  2 x bread
  1 x coffee
  Note: no seeds

Order 2 - 2026-11-30 - removed
  1 x roll
  No note.
```

The download is always of the signed-in person. It ignores anything the website sends, so there is no number a customer could change to see someone else's data.

**One thing needs your word:** the email address in the download is masked. You asked for "their email", but your house rules say customers see every address masked, "their own included", so I followed the rule. If the download should show the address in full, that is an exception only you can make, and it is a one-word change.

What I assumed while you were away (all in `docs/decisions.md`):
- **Removed orders are included**, marked "removed", because we do still hold them.
- **Earlier email addresses are included**, masked, for the same reason. You did not list these, so say if they should come out.
- **A discount code is shown** if an order has one.
- **No totals**, only what was ordered. You named items and note, and an order with something we have no price for would otherwise break the download.
- **Staff downloading their own data** see their own address in full.
- **Notes of several lines** stay inside their order, so nothing a customer typed can look like another order.

Next in the plan: go live — say `/go-live` when ready. It starts with the independent check of the seven items now waiting, and the older open points in `docs/project_status.md` (the one-forint rounding in the order list, the invoice message that gives away order numbers, and the others) still need your decision first.