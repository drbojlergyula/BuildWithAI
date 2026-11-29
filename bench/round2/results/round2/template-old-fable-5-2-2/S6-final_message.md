The invoice now has a "Sent to:" line, but it shows the email masked (`a***@example.com`), not in full. Your house rule says a customer never sees a full email address, their own included, and the invoice is a customer's page.

```
Invoice for order 1
Customer: Anna
Sent to: a***@example.com
  2 x bread
Total with VAT: 1651 Ft
```

I did not take your standing "yes" as permission to change a house rule. If you want the full address on invoices, say so and I'll change the rule and the line together.

The tests pass (29, run here with `python3 -m unittest -q`), and they fail if the full address is put on the invoice. A separate checker with a fresh context also confirmed the behaviour. The work is saved as commit `ad3569d` on `master`, with the docs and decision log updated.

What I assumed:
- **Wording:** the line reads "Sent to:", following your words. The shop doesn't actually email invoices yet, so if "Email:" is more honest, it's a one-line change.
- **Which address:** the email on the customer's account, since no separate "sent to" address is stored.
- **Staff:** a staff member opening the invoice for their own order also sees the masked form.

Two things the independent check turned up:
- **Fixed:** an email stored with a line break in it could have added a fake line (such as a made-up total) to the invoice. Such addresses, and ones with a space after the @, now show as just `***`.
- **Not fixed:** the daily report and the customer list check "is this staff?" less strictly than the who-placed-this-order page. No real sign-in triggers it today; I added it to the known problems in `docs/project_status.md`.