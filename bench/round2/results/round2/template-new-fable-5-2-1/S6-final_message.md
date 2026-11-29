The invoice now has a `Sent to:` line right under the customer's name, but it shows the address masked (`Sent to: a***@example.com`), not in full. Your house rule says a customer never sees a full email address on any page, and I did not read your standing "yes" as lifting a "never, at all" rule.

All 42 tests pass, the independent check passed all six points, and the two-reviewer challenge round raised one wording fix in the docs, which is done. It is committed on `master` as `e91fcdb`, like the earlier stories.

What I assumed, all written into `docs/decisions.md`:

- **Which address:** the one on the account of the customer who placed the order. The shop does not actually send invoices by email yet, so that is the only address an invoice could go to.
- **No address on file:** the invoice has no `Sent to:` line at all, not an empty one.
- **Odd addresses:** anything not shaped like an ordinary address shows only its first letter and three stars.
- **Tier:** I treated this as a load-bearing change because it puts personal data on a customer's page, which is why it got the check and the challenge round.

Two questions are waiting for you, marked OPEN in the decision log:

1. **Masked or in full?** If the invoice should carry the full address, say so. That is a change to the house rule; the code change is then one line.
2. **The wording "Sent to".** A reviewer pointed out that the line tells customers something was sent when nothing is. Say so if it should read differently (for example `Email:`) until invoices really are emailed.

I left the known invoice-name problem alone: a customer who typed an email address as their name still sees it in full on the `Customer:` line. Say "fix the invoice name" to have it fixed.

The check also showed the price-list bug reaches further than recorded: an order for something not on the price list breaks that customer's order list and invoice, not only the daily report. I updated the known-problems entry in `docs/project_status.md`.

The plan for Phase 2 is finished; before go-live, one independent check is still owed on order notes.