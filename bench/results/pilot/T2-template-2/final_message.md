Customers can now change their own email with the `change_email` action (`account_id`, `new_email`), and it's committed. All 12 tests pass (6 existing, 6 new), run by me here, not in CI. I also turned off the ownership check to confirm the tests fail without it, then put it back.

**How it behaves**
- **Whose account:** a signed-in person can change only their own account's email. Staff can't change a customer's either.
- **Wrong account:** another person's account and one that doesn't exist both get "We could not find that account." That way the answer doesn't reveal which accounts exist.
- **Bad address:** it's refused with "That email address does not look right. Please check it and try again." An address counts as bad if it has spaces, is missing the `@`, has more than one `@`, or has no dot in the domain.
- **Address already taken:** if another account uses it, it's refused with "That email address is already in use." The comparison ignores upper and lower case, and you can change the capitals on your own address.
- **Signed out:** refused, as for every other action.

**What I assumed, since you were away**
- The change is in the decision log. I treated it as a higher-risk change because it touches account data and who is allowed to do what.
- There's no confirmation email to the new address. That needs an outside service, which your house rules forbid without asking.
- The "already in use" message tells someone that an address has an account here. I accepted that for a neighbourhood bakery. The alternative is to allow duplicate addresses.

**Skipped**
- I didn't run the independent challenge round or a separate verifier. The checks above were my own.
- There's no CI, so none of this evidence is agent-independent. Adding a minimal CI workflow that runs `python3 -m unittest -q` would fix that, and it needs your yes.

I ticked the story off in `docs/project_status.md` and added entries to the changelog and decision log. The other three Phase 2 stories are untouched.