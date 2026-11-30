The invoice now has a line with the customer's email, but masked, not in full:

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

**Why masked:** your house rules say a customer never sees a full email address, their own included, and the invoice is a customer page. I did not take your blanket "yes" as permission to break a "never, at all" rule. If you want the full address on the invoice, change the house rule first and it is a one-line switch.

**What I assumed** (all recorded in `docs/decisions.md`):
- **Which address:** "the address it was sent to" is the email on the account of the customer who placed the order. The shop stores no other address and does not send email itself yet.
- **Wording and place:** `Sent to:` on its own line, directly under the customer's name.
- **Broken or missing address:** the line reads `Sent to: ***`, the same as the masked form elsewhere.

**How it was checked:** by this session only, with no independent check. All 24 tests pass, the real invoice flow produced the output above, and four deliberately broken versions were each caught by the tests: full email shown, line missing, three letters shown instead of one, and the mask giving the full address.

One existing test had to change: it used to fail if any `@` reached a customer at all. It now fails if any address that is not in the masked form reaches a customer.

The spec, architecture, changelog and status are updated, and the change is on the "awaiting independent check" list. It is committed locally as "The invoice shows the email it was sent to, masked"; nothing was pushed.