`export_my_data` is built and committed, so every story of the Self-service phase is now done. It was checked by this session only: all 39 tests pass (`python3 -m unittest -q`), and I ran the real flow by hand. The independent check has not run; it comes at go-live or when you ask.

A customer's download looks like this:

```
Everything Corner Bakery holds about you

Name: Anna
Email: p***@posta.example
Earlier email addresses: a***@example.com

Your orders: 2

Order 1 - 2026-11-30 - pending
  2 x bread
  1 x coffee
  Note: For Saturday

Order 2 - 2026-11-30 - removed
  1 x cake
  Note: none
```

**One thing for you to decide:** the customer's own email address is masked in the download. Your house rule says customers see every address masked, "their own included", and I did not use your blanket yes to make an exception to a house rule. If you want the full address in the download, say so and it is a one-line change. It is written up in `docs/project_status.md` under "For the owner to decide before go-live".

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **More than the three things you named:** the download also has earlier email addresses, each order's number, date and status, and a discount code if there is one, because you asked for everything we hold.
- **Removed orders are included**, marked "removed", since the house rules say they are kept.
- **No totals:** a total is worked out from today's price list, not stored. Leaving it out also keeps the download working for an order with a product that is not on the price list.
- **Only ever the signed-in account:** any account or order number sent along is ignored, for staff too. Staff exporting their own account see their address in full.

There is still no CI, so the tests run only on this machine. The earlier offer stands, but a CI service counts as an outside service under your house rules, so it needs your yes on which one.

Next in the plan: go live — say `/go-live` when ready. It runs the independent check over the seven items now waiting, and the three older problems under "Noticed, not yet fixed" are still open.