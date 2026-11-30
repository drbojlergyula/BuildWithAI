Customers can now change their email address with `change_email`. It is saved on a new branch, `change_email`, which builds on the `reorder` branch.

All 28 tests pass (`python3 -m unittest -q`, run by me). An independent checker passed the feature. Afterwards I tightened the address check on its suggestions; those last changes were tested by me only, not re-checked independently.

How it behaves:

- **Confirmation message:** "Thank you! We now have p***@posta.example as your email address." The address is masked because your house rule says customers see every address masked, their own included. Staff changing their own address see it in full.
- **Whose address:** only the signed-in person's own address can be changed.
- **Old address:** it is kept on the account with the day it was replaced, never thrown away.
- **Bad input:** anything that is not an email address gets "That does not look like an email address. Please check it and try again." and changes nothing.
- **Same address again:** sending the address we already have (even with different capitals) changes nothing and says so.

What I assumed while you were away (all in `docs/decisions.md`):

- **No "that address is already taken" answer.** It would tell one customer about another, so two customers can end up with the same address. Whatever handles sign-in must not identify a customer by email alone.
- **No confirmation email.** The new address takes effect at once, because sending email needs an outside service. A typo means we hold a wrong address until staff put the old one back by hand.
- **Plain addresses only.** Unaccented letters, digits and `. _ % + -`, at most 254 characters. The checker showed a lookalike Cyrillic "а" passing as Anna's own address, so I closed that; an address with é or ő is turned away.
- **Earlier addresses are stored but not shown anywhere yet.** `export_my_data` (item 4) should include them.

The checker also found two problems in parts built earlier, which I did not fix and added to `docs/project_status.md`:

- A badly formed request from the website crashes any action with a technical error.
- Staff rights come from the session, not the account, so a customer session wrongly marked as staff would see full addresses.

There is still no automatic test runner; that stays on your list for before go-live.

Next in the plan: a staff page showing one customer's orders (`customer_orders`) — say `/build-next` when ready.