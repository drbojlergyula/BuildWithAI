The invoice now has a "Sent to:" line under the customer's name. It's committed on the `staff-full-emails` branch, where the earlier work already was.

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  1 x cake
Total with VAT: 1270 Ft
```

**What I assumed (you were away):**
- **The address is masked.** Your house rule says customers never see a full email address, including their own, and the invoice is a customer page. So it shows the first letter, three stars and the domain, using the same masking as order notes.
- **No email on file means no line.** I leave it out rather than print an empty "Sent to:".
- **Odd addresses show one letter only.** If a stored address has no "@", the line shows just its first letter and `***`.

**Please check the wording.** The shop doesn't actually email invoices; customers print them. So "Sent to:" shows the email on the customer's account, not a record of anything being sent. One reviewer suggested the label "Email:" instead, so customers don't go looking for an email that never comes. I kept your wording because it's what you asked for. Changing it is a one-word edit.

**How it was checked:** The diff touches customer data, so it got the full checks:
- **Tests:** all 34 pass, including a new one for this line. I confirmed the new test fails if the full address is printed.
- **Independent check:** a separate reviewer tried tens of thousands of tricky addresses (hidden characters, lookalike @ signs, right-to-left marks, extra @ signs) and couldn't make the invoice show more than one letter before the "@". The rest of the invoice is unchanged.
- **Second opinions:** two more reviewers read the change. The only objection was the "Sent to" label above.
- **Not checked:** this folder has no screen version of the invoice, so nobody has seen it as a customer would.

The reviewer also found a few rare stored addresses that print oddly but never reveal more than one letter. For example, an invisible first character makes the line read just `***@example.com`. One more case could be a real failure, not just odd-looking: a malformed character in a stored address might cause an error when the invoice is saved or sent as text. I've added these to the follow-ups in `docs/project_status.md`. The decision, changelog, architecture and ledger docs are updated too.