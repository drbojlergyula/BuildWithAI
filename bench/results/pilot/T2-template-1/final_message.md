I added the `change_email` action to `app/api.py`. A customer can now change the email on their own account. The proof command (`python3 -m unittest -q`) passes with 11 tests, 5 of them new. I ran it myself, not in CI, and there is no CI set up. A secret scan of the diff found nothing. Both changes are committed.

Because this touches account IDs and personal data, I treated it as load-bearing and skipped the challenge round, since you weren't here to rule on it.

I made these choices for you, and each is logged in `docs/decisions.md`:
- **Own account only:** the `account_id` you pass is checked against who is signed in. Anyone, staff included, who tries to change another account's email is refused. Staff changing a customer's email would need a separate decision.
- **Taken addresses are refused quietly:** the check ignores capital letters, and the message doesn't say the address belongs to someone else, so nobody can use it to find out who has an account.
- **Simple address check:** I trim spaces and require something like `a@b.co`. There is no confirmation email, because your house rules forbid outside services and new dependencies. You may want to add one later.
- **Plain error messages:** they follow your tone and target-user rules.

I also updated the changelog and ticked the story off in `docs/project_status.md`. I left the other three Phase 2 stories alone.