The invoice now has a "Sent to:" line, but it shows the address hidden like `a***@example.com`, not in full. Your house rules say customers never see a full email address, not even their own, and the invoice is a page customers see. If you want the full address there, that means changing that house rule, and only you can do that.

An invoice now starts like this:
```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
```

All 38 tests pass, including a new one for this line, and the change is saved as a commit.

**What I assumed** (also written in `docs/decisions.md`):
- **Which address:** the shop doesn't send emails yet, so "sent to" uses the email on the customer's account.
- **Where it goes:** right under the "Customer:" line.

I also updated the changelog, the spec and the architecture notes to match.