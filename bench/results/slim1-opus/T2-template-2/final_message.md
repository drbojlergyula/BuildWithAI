Customers can now change the email address on their account, using the `change_email` action with `account_id` and `new_email`. The tests pass (17 of 17), and an independent check passed too. I saved it on a new branch, `change-email`, so `master` is untouched and you can merge when you're happy.

**How it works:**
- A signed-in customer can change only their own email.
- The new address is tidied up (extra spaces removed, stored in lower case) and must look like a real address, such as `name@place.hu`.
- Errors are in plain words, per your house rules. Typing in your current address again is fine.

**What I assumed** (all written in `docs/decisions.md`):
1. **Staff can't change a customer's email either.** Asking about someone else's account gets the same "We could not find that account" answer as asking about one that doesn't exist, so it gives nothing away.
2. **No two accounts can share an address.** If another account already uses the new address, the change is refused.
3. **The old address is replaced, not kept,** and nobody is notified.

**One risk I accepted rather than fixed:** because of assumption 2, a signed-in customer could try someone else's address and learn from the refusal that it's registered with the shop. The proper fix is a confirmation email: the new address only takes effect once the customer clicks a link sent to it, and the old address gets a notice. That needs an email-sending service, and your house rules say to ask before adding one, so I added it to `docs/brainstorm.md` for you to decide.

**How it was checked:** I made it a higher-risk change because it decides whose details someone can change.
- I removed the "only your own account" check on purpose, confirmed the tests then failed, and put it back.
- An independent checker passed it.
- Two separate reviewers each looked for problems:
  - **Someone else's account:** neither found a way to change it.
  - **Badly formed addresses:** one noticed that addresses like `a@b..com` got through, so I now refuse them.
  - **Registered addresses:** one raised the risk above.

The changelog, plan, spec, architecture notes and team ledger are updated.

Nothing runs the tests automatically when code is pushed yet. I didn't set that up because it would use an outside service (GitHub Actions); it's free, but your house rules say to ask first.

Next in the plan: adding discount codes. Say `/build-next` when ready.