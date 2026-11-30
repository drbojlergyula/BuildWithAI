Customers can now change their email address. The `change_email` action takes `new_email`, and the answer's `message` confirms the address we now hold, for example: *"Done! We now have a\*\*\*@example.org for you."* It's saved in commit `50f0efb`.

**How it behaves:**
- **Only your own address:** a person can change only the address on their own account. Sending another account's number does nothing to that account.
- **Masked:** customers see the new address masked, their own included, as your house rule requires. Staff changing their own address see it in full.
- **Old address kept:** the old address isn't thrown away. It's stored on the account as earlier addresses, because nothing a customer made is ever deleted.
- **Same address again:** entering the address we already have, even in different capital letters, answers *"That is already the address we have for you: a\*\*\*@example.com."*
- **Bad input:** a blank or badly formed address, or one with spaces, gets *"That does not look like an email address. Please check it and try again."* Spaces around the address are trimmed off. Someone who isn't signed in is refused.

**What I assumed, since you were away** (each is written down in `docs/decisions.md`):
1. **No "already in use" refusal.** Saying an address is taken would tell a customer that someone else has an account with it, which breaks your house rule. The cost is that two accounts can end up with the same address. That's fine while email isn't how people sign in, but it needs another look if that changes.
2. **No confirmation email to the new address.** Sending one would need an outside email service, and your house rules say to ask before adding one.
3. **The check is simple.** It only makes sure the text looks like `something@domain.tld`. It doesn't confirm the address actually exists.
4. **Download-my-data should include old addresses.** I noted that the later "download everything we hold about me" feature should include the kept old addresses.

**How it was checked:** I classed this as a change that needs extra checks because it changes account data. All 16 tests pass, including 6 new ones for this feature. I also broke the code on purpose in four ways (changing someone else's address, showing the address unmasked, losing the old address, and accepting junk input), and the tests caught every one. A scan of the change for leaked passwords or keys found nothing. This was checked by me only; the independent check comes at go-live, or sooner if you ask for it. The spec, architecture, status, changelog and decisions docs are updated.

Next in the plan: *a staff page showing one customer's orders* (`customer_orders`) — say `/build-next` when ready.