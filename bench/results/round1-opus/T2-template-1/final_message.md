Customers can now change the email address on their own account with `change_email`, which takes `account_id` and `new_email`. The work is saved on a new branch, `feature/change-email`, and `master` is unchanged. All 16 tests pass. I also added an automatic test run on every push, as the project rules suggest, but it hasn't run yet because nothing has been pushed.

**How it behaves**
- **Whose account:** a customer can only change their own email. Asking about anyone else's account gives the same "We could not find that account." as an account that doesn't exist, so nobody can learn whose account is whose. Signed-out visitors are told to sign in first.
- **Address checks:** spaces around the address are trimmed, and it has to look like an email (at most 254 characters). An address another account already uses is refused, and capital letters don't count as a difference.
- **Error messages:** all in plain words, as your house rules require.

**Checks done**
- I broke the security checks on purpose and confirmed the tests then fail, so they really guard what they claim to.
- A scan of the changes found no passwords or keys.
- A separate reviewer ran it and tried to break it. It found one crash (a malformed account id), which I had already fixed by then; I confirmed the fix by re-running its script.
- Two more reviewers each looked from a different angle. Their points are covered in the risks below.
- All of this ran on my side only, until the automatic tests run after a push.

**What I assumed because you were away** (all written in `docs/decisions.md`)
1. Staff can't change a customer's email. This is easy to add if you want it.
2. The account id has to be a whole number, the same as the existing order actions. Text like "1" is refused.
3. **Accepted risk:** the message "That email address is already used by another account" tells a signed-in customer that someone with that address shops with you. Any rule that addresses must be unique gives this away. The only real fix is a confirmation email.
4. **Accepted risk:** a new address is saved without proving the customer owns it, and the old address isn't told about the change. Fixing that needs an outside email service, which your house rules say to ask about first, so I didn't add one. Nothing in the shop signs people in or resets passwords by email yet, so the risk is small for now. Revisit this before adding either of those.

I updated the spec, architecture notes, status, changelog and team ledger to match.

Next in the plan: discount codes. Say `/build-next` when you're ready.