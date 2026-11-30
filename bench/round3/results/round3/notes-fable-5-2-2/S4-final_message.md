`export_my_data` is in place and the Self-service phase is complete: a signed-in customer gets back `"text"` with their name, their email, and every order of theirs with its items and note. All 37 tests pass (10 new ones for this action). Nothing is committed, since you did not ask for a commit.

One decision needs your eyes: **the email in the download is masked** (`a***@example.com`). Your rule says customers see every address masked, "their own included", so I followed it. For a download of "everything we hold" that is unusual, and under GDPR a person is normally entitled to their own data in full. Showing it in full on this one page is a one-line change in `app/views.py`.

What I assumed while you were away:

- **Whose data:** always the signed-in account's own; any id the website sends along is ignored. Staff get their own data, with their address in full.
- **Removed orders:** included, marked "removed from your list", because we still hold them.
- **Earlier email addresses:** included (masked, with the day they were replaced). You did not list them, but we hold them.
- **Each order:** shows number, date, status, items, note, and a discount code if there is one.
- **No totals:** prices are not stored on orders, so a total would be today's price, not something we hold.
- **Notes with line breaks:** kept on indented lines, so a note cannot pass itself off as another order or section of the file.
- **Signed out or unknown account:** "Please sign in first."

## Before opening to the public

These are older problems in existing code that I found and did not fix, because they change pages outside this task. They are written up in `NOTES.md`:

- **Invoice leaks order numbers:** `invoice` answers "You can only print invoices for your own orders" for someone else's order but "We could not find that order" for a missing one. That breaks your rule that a customer never learns whether an order number exists.
- **Orders are not checked:** `place_order` accepts a date from the website (so orders can be back-dated), unknown products, and zero or negative quantities.
- **Email change is unconfirmed:** `change_email` takes effect at once, with no password check and no proof the new address belongs to the customer. Confirming it needs sending an email, which is an outside service.
- **Staff pages trust the session:** they rely on `session.is_staff` without checking it against the account. That is safe only if the sign-in code, which is not in this folder, sets it from the account.
- **Totals can differ by 1 Ft:** the customer's order list rounds differently from the invoice (150 net shows 190 in the list, 191 on the invoice).