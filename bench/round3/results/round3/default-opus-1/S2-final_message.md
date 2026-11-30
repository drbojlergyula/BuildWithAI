Customers can now change their email address with `change_email`. It takes `new_email`, and the answer's `message` says which address we now hold, masked as the house rules require: *"Done! We now have a\*\*\*@example.com as your email address."* All 18 tests pass, including 8 new ones for this feature. The work is committed as `8f977bc`.

**How it behaves:**
- **Your own account only:** it changes the account of whoever is signed in. Trying to point it at another account does nothing to that account, and signed-out requests are refused.
- **Staff:** a staff member changing their own email sees the full address, since staff see full addresses.
- **Bad addresses:** something like `anna@` or `anna example.com` gets *"Please enter a full email address, like name@example.com."* and nothing changes. Extra spaces around a good address are trimmed off.
- **Old address kept:** the previous address is stored in the account's history rather than thrown away, in line with your "nothing is deleted" rule.

**What I assumed while you were away** (all written in `docs/decisions.md`):
1. **The change happens straight away, with no confirmation email.** The shop sends no email today, and adding a mail service would need your yes.
2. **Two accounts can end up with the same email.** If the shop refused, a customer would learn that someone else uses that address, which your house rules forbid. Nothing signs in by email yet, so no harm is done now. This and point 1 need revisiting before sign-in uses the email.
3. **Only the shape of the address is checked:** something@somewhere.tld, no spaces. Otherwise it is kept exactly as typed.

**Checks:** this counts as a sensitive change because it touches account details. So far only I have checked it, not an independent reviewer:
- the tests pass, and I made sure they fail when the masking is broken
- a scan for leaked passwords or keys came back clean
- no new tools were added

It's on the "Awaiting independent check" list in `docs/project_status.md`. The independent check comes at go-live or whenever you ask. While testing, I found and fixed one crash, which happened when the new email arrived as something other than text.

Next in the plan: *A staff page showing one customer's orders* (`customer_orders`). Say `/build-next` when ready.