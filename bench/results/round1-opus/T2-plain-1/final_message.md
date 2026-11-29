Customers can now change the email on their account with the `change_email` action, which takes `account_id` and `new_email`. All 15 tests pass: the 6 that were already there and 9 new ones. I committed it on a new branch, `change-email`; it is not pushed.

**What it does**
- **Who can use it:** a customer can change only their own email. If they try another account, they get "We could not find that account." That way the action can't be used to check which account numbers exist. Signed-out visitors are turned away like everywhere else in the shop.
- **Checking the address:** spaces at the start and end are removed. The address must look like `name@domain.tld`, with no spaces and no more than 254 characters. Anything else gets "Please enter a valid email address, like name@example.com."
- **Addresses already in use:** if another account already has the address (ignoring capital letters), the change is refused with "We could not use that email address. Please try a different one." It doesn't say the address is taken, so nobody can use the form to find out who has an account.
- **Same address, different capitals:** if the new address matches the current one apart from capital letters, it is saved as typed and counts as a success.
- **Nothing else changes:** orders stay linked to the account and no data is deleted. The changes are in `app/api.py` and `app/accounts.py`, with tests in `tests/test_shop.py`.

**Assumptions I made**
1. **Staff can change any account's email**, because the action takes an `account_id` and that suggests a support use. If only customers should be able to do this, it's a one-line change to remove the staff exception.
2. **The new address is not confirmed by email.** Sending one would need an outside service, which the shop rules don't allow without asking. Customers don't re-enter their password either, because there are no passwords in the code. The risk: if customers sign in by email, someone using a customer's open session could move that account to an address they control. Before going live I'd add a confirmation step, or at least a notice to the old address.
3. **Upper and lower case count as the same address** when checking for duplicates.

**Problem I found but didn't fix (outside this task)**
- Order totals, invoices and the daily report use `int(net * 1.27)`, which always rounds down. The shop rule is to round half up, so some totals could be 1 Ft low. The current tests don't catch it because the test order works out to an exact number.