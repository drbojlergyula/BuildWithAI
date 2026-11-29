Customers can now change their email with `change_email` (it takes `account_id` and `new_email`). The change is committed on `master`. The proof command (`python3 -m unittest -q`) passes with 14 tests. I ran it myself, and the repo has no CI. A separate verifier agent ran the real flow and passed it with warnings; I fixed those warnings and re-ran the tests, but it did not re-check the final version.

- **Whose email:** a customer can change only their own address, and staff are held to the same rule. Anyone else's account gets "We could not find that account."
- **Which addresses are refused:** badly formed ones, ones over 254 characters, ones with odd characters, and ones another account already uses (upper/lower case ignored). Each gets a plain-words message.
- **Review:** I ran two independent reviewers, one on account takeover and one on input checks. The first found no way to change or hijack someone else's email. The second found loose validation, no length limit and a duplicate check that could crash on odd stored data. I fixed all three and added tests.
- **Missing guard test:** I removed the "only your own account" check once to confirm the tests catch it. The tests failed as they should.
- **Docs:** the changelog, decisions, status and ledger are updated.

I made these assumptions while you were away, and each is logged in `docs/decisions.md`:
- **No confirmation email.** Sending one needs an outside email service, which your house rules forbid without asking. A typo that looks like a real address will therefore go unnoticed.
- **Duplicate-address message.** The "already used by another account" message lets a signed-in customer test whether an address is registered. I accepted that for a small shop.

Two things are waiting for you:
- Do you want a minimal CI workflow that runs the tests on each push? I did not add one, since CI config is a protected area.
- Do you want to approve an email service for confirmation emails?

Next in the plan is the discount codes story; the order-date and one-forint-rounding stories are also not started.