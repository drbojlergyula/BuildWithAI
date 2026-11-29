`change_email` is built and passes its tests, and I haven't committed anything. The tests (`python3 -m unittest -q`, 9 of 9) are the only automated check, and I ran them myself. An independent verifier and two challenger reviewers also looked at the change, and I fixed what they found. I didn't re-run them after the last fixes.

**What it does**
- A signed-in person can change only their own account's email. Anyone else's account, or a signed-out request, gets a plain "We could not find that account." or "Please sign in first."
- Staff can't change other people's emails either.
- Bad addresses are refused with a plain-words message. That covers empty, no `@` or dot, spaces, tabs, newlines, `..`, and anything over 254 characters.
- An address already used by another account is refused, ignoring upper and lower case. Re-entering your own address is fine.
- When I deliberately removed the ownership check, a test failed, so that test does catch the mistake.

**What the reviews turned up**
- Fixed: the verifier and a challenger both found that tabs, newlines and `..` got through, and that there was no length cap. A misleadingly named test is also renamed.
- Open: nothing is emailed to the new or old address to confirm the change, because that needs an outside mail service and your house rules say to ask first. This is worth deciding before launch.
- Open: the old address is overwritten and not kept.
- Open: the "already used" message tells a signed-in user that an address has an account. I kept it because the customer needs a clear reason.
- Open: invoices show the account's current address, not the one it had when the order was placed.

I wrote these four open points into `docs/decisions.md`. I also added a changelog line and ticked the story in `docs/project_status.md`.

**Assumptions I made while you were away**
- Customers and staff can each change only their own address.
- A duplicate address is refused.
- The format check is a simple one, with no confirmation step.

The code is in `app/api.py` and `app/accounts.py`, and the tests are in `tests/test_shop.py`.