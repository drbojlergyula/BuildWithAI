The invoice now has a "Sent to:" line under the customer's name, but it shows the address masked (a***@example.com), not in full.

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

I masked it because your house rules say a customer must never, at all, see a full email address, their own included, and the invoice is a customer's page. I did not treat your blanket "yes" as permission to break that rule. If you do want the full address on invoices, tell me and I'll change the house rule and the invoice together.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Which address:** the one on the account of the customer who placed the order. The shop doesn't email invoices yet, so there is no record of where one was really sent.
- **Staff see it masked too:** this follows the earlier decision that the invoice stays masked for everyone.
- **No email on the account:** the invoice simply has no "Sent to" line.

All 50 tests pass (`python3 -m unittest -q`, run by me, not by an automatic check), including three new ones for this line. I also swapped in the unmasked address temporarily and confirmed the tests fail, so they would catch a leak. The change is committed on the `add-order-note` branch, with the changelog, status, spec and architecture docs updated.