Customers can now change the email address on their own account with `change_email` (`account_id`, `new_email`). The work is saved on a branch called `change-email`, not on master, so it is not the main version until you merge it.

The tests pass (`python3 -m unittest -q`: 17 tests, run by me, not by an independent system). An independent verifier passed the change and two reviewers raised no blockers. After their reports I made two small tightenings (one test, one address rule) and re-ran the tests myself; the verifier did not run again on those.

## How it behaves
- **Who can change it:** only the person signed in to that account. Another customer or staff gets "You can only change the email address on your own account."
- **Bad address:** refused with "That does not look like an email address. Please check it and try again."
- **Address already on another account:** refused with "We cannot use that email address. Please try a different one." Capital letters are ignored.
- **On success:** the new address is saved straight away and returned; orders and invoices are untouched.

## What I assumed while you were away
All of these are written in `docs/decisions.md`:
1. **Staff cannot change a customer's email for them.** The story says "their account", so I took the stricter reading.
2. **No confirmation email is sent** to the old or new address. Sending email needs an outside service, which your house rules forbid without asking. Nothing signs in by email or sends email today, so there is no harm yet, but this needs revisiting before email is used for sign-in or receipts.
3. **Two accounts cannot share an address.**
4. **Addresses with accented letters (such as `info@kávé.hu`) are refused for now.** One reviewer flagged this as a real, if rare, limitation for a Hungarian shop.
5. **`account_id` must be a number.** Text like `"1"` is refused.

## Reviewers' notes left open
The challenge round raised four notes: one fixed (the docs), three carried.
- **Registered addresses can be guessed.** A signed-in customer can still work out whether an address belongs to another account, because a taken address is refused and a free one is accepted. This cannot be fully closed without confirmation emails.
- **No confirmation email** (assumption 2) and **accented addresses** (assumption 4) are the other two.

## Two things you did not ask for
- **Automatic test runs:** the build workflow says to offer this, and your standing yes covered it, so I added `.github/workflows/tests.yml`. It runs the tests on every push once the project is on GitHub. It is its own commit, so it is easy to drop.
- **A rounding problem I did not touch:** the verifier noticed that totals are cut down rather than rounded half up, which your house rules require. This is the "one forint less" story already in your plan.

The verifier also found that any action crashes if the website sends something other than a dictionary as its parameters. This was already the case before this change and is not fixed.

Delegated work cost 106,291 tokens across three agent runs (delegated work only; my own session is not counted).

Next in the plan: the order-list date format, discount codes, and the one-forint rounding fix — say `/build-next` when ready.