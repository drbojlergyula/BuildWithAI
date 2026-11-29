Customers can now change the email address on their own account with the `change_email` action (`account_id`, `new_email`). An independent verifier passed it on the fourth attempt, with 18 tests passing. It is committed on a new branch, `change-email`, not merged into `master`, and nothing was pushed.

The first three verifications failed on the same problem: invisible characters let someone save an address that looked identical to another customer's. I fixed it by only allowing a fixed set of characters, and a test now tries every character there is.

What I assumed while you were away (all in `docs/decisions.md`):

- **Own account only.** `account_id` must be the signed-in account. Staff cannot change a customer's email. Someone else's account and a non-existent one both get "We could not find that account."
- **What counts as an email.** It is trimmed, kept as typed, and must look like `name@place.tld`, at most 254 characters. Plain letters, digits, the usual signs (including apostrophes and `+`) and accented letters such as é, ő, ü are accepted.
- **Some alphabets are refused.** Addresses written in Chinese, Japanese, Arabic, Hebrew, Thai or Hindi letters get "Please enter a valid email address". That is the cost of closing the invisible-character hole.
- **One address per account.** An address already on another account is refused, ignoring capitals. Changing to your own current address succeeds.

Two risks I accepted on your behalf, for you to confirm:

- **The "already used by another account" message** lets a signed-in customer find out whether an address belongs to another customer. The alternative was letting two accounts share an address.
- **The change takes effect at once.** There is no confirmation email, no notice to the old address, and the old address is not kept. Whoever holds the signed-in phone can change it. Fixing this needs a mail service, which your house rules forbid without asking.

One addition you did not ask for: I added `.github/workflows/proof.yml`, which runs the tests on every push. The build workflow offers this and I took your standing yes. It costs nothing and does nothing until the project is on GitHub; it is its own commit, so it is easy to drop.

The full test run now takes about 8 seconds instead of being instant, because of the every-character test.

Next in the plan: show order dates like "3 March 2026" — say `/build-next` when ready.