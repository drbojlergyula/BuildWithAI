The invoice now has an email line under the customer's name, but it shows the address masked — `Email: a***@example.com` — not in full. Your house rule says a customer never sees a full email address, their own included, and the invoice is a customer's page.

An invoice now reads:

```
Invoice for order 1
Customer: Anna
Email: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

It passed the independent verifier (twice, after I closed two gaps it found in the tests) and a two-reviewer challenge round; all 30 tests pass. Nothing automatic runs the tests yet, so that evidence comes from this session's agents only.

What I assumed while you were away:

- **Masked, not full.** Showing the full address on the invoice would need the house rule changed first. I did not treat your standing yes as covering that.
- **Label is `Email:`, not `Sent to:`.** Nothing in the shop emails an invoice today; the customer opens and prints it. "Sent to" would not be true yet. It is a one-word change if you want it.
- **Which address.** It is the one stored on the account that placed the order.
- **No address, no line.** An account with nothing readable stored as its email gets no email line at all.
- **Address without an @.** Something stored like "anna at example.com" shows only `Email: a***`. Whether to show that line at all is your call.

The work is committed on a new branch, `invoice-email-line`, built on top of `order-owner`. Nothing is on `master`; merging this branch brings all three waiting branches with it.

One older weakness matters slightly more now that the invoice carries an email: the invoice's "is this your own order?" check is looser than the newer pages', and the invoice fails on an order with no account behind it. I left both alone and noted them in the status; say `/fix-bug` if you want them tightened.

The assumptions are also written down in `docs/decisions.md` and `docs/project_status.md`.