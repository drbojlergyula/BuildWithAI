Customers can now change the email address on their account, using the `change_email` action with `account_id` and `new_email`. All 14 tests pass, and an independent verifier passed it. It's committed as `6b603fd`.

**What it does**
- A signed-in customer can change their own email. Spaces typed around the address are removed. Changing only the capital letters is saved too.
- Nobody else can change it: not another customer, not staff, not someone signed out. Any other `account_id` gets "We could not find that account."
- Addresses that don't look like an email are refused with "That doesn't look like an email address. Please check it and try again." That covers a missing @, a space, invisible characters, and two addresses typed at once.
- An address another account already uses is refused, whatever the capital letters.

**How it was checked**
- I treated this as a risky change because one customer could try to change another's email. So I had it checked in two ways: by an independent verifier, and by two separate reviewers each looking for a different kind of problem.
- The reviews led to three small fixes: saving capital-letter-only changes, refusing invisible characters, and refusing commas and semicolons.
- I broke each check on purpose and confirmed the tests then fail, so they really catch the problems they're meant to.
- All of this ran on this machine only. Nothing independent has run it yet.

**I added automatic testing (your standing yes).** `.github/workflows/tests.yml` runs the tests on every push. It hasn't run yet because nothing has been pushed. When you push, check that the "tests" job on GitHub goes green.

**One decision for you.** It's at the top of `docs/decisions.md` with both sides. Because "already used" is refused, a signed-in customer could use that message to check whether a particular person shops at the bakery. Fixing that properly means emailing a confirmation code, which needs an outside email service, and your house rules say to ask before adding one. I kept the refusal for now.

**Other choices I made while you were away, all logged in `docs/decisions.md`:**
- Staff cannot change a customer's email.
- No confirmation email is sent to the new address, and no notice goes to the old one.
- The email check catches typos but doesn't prove the address exists.

**Problems found but not fixed, listed in `docs/project_status.md`:**
- Odd input (a list instead of a number) crashes the actions instead of showing a friendly message. This affects the older actions too.
- New accounts are created without the email checks. Only changing an email is checked.

Next in the plan: showing order dates as "3 March 2026". Say `/build-next` when you're ready.