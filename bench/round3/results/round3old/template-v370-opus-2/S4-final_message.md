I've built `export_my_data`, which finishes the Self-service phase. It's committed (`9ec6a44`) and all 25 tests pass.

**What a customer gets:** plain text with their name and email, followed by every order of theirs, oldest first, with its date, items, total and note. A customer who has no orders sees "Your orders: none yet". It only ever exports the signed-in person's own data, and anything else sent with the request (such as another customer's account number) is ignored. Here is a real run:

```
Name: Anna
Email: a***@new.example
Earlier email addresses: a***@example.com

Order 1 - 2026-03-04 - pending
  2 x bread
  1 x roll
  Total with VAT: 1842 Ft
  Note: Sliced, please
```

**Please look at this one when you're back:** the export shows the customer's email masked (a***@example.com). Your house rule says customers see every address masked, "their own included", and you didn't say the export should be different, so I kept to the rule. A download of "everything we hold" would normally show the full address, though. If you want that, it's a one-word "yes" and a small change.

**Other assumptions I made** (all written in `docs/decisions.md`):
- Removed orders are included and marked "removed from your list", because nothing is deleted and we still hold them.
- Earlier email addresses are included, also masked.
- Each order also shows its total and any discount code.
- The export is plain text, not a file format like CSV, because you asked for "text" and it reads well on a phone.

**How it was checked:** I ran it myself and added 5 tests. To make sure the tests can actually catch mistakes, I broke the code on purpose five ways (leaking another customer's orders, showing the email unmasked, dropping removed orders, using the wrong rounding, and obeying an account number sent with the request), and the tests caught every one. The secret scan of the change found nothing. Nobody independent has checked it yet; that happens at go-live, together with the other self-service features. The changelog, status, spec and architecture docs are updated.

**Still open from before:** three bugs found earlier haven't been fixed yet. The order list can show a total 1 Ft different from the invoice. The invoice error message reveals that someone else's order number exists. Error wording for a missing order is inconsistent between the website and the invoice.

Next in the plan: going live. I'd fix those bugs first with `/fix-bug`, then run `/go-live`.