I added the `change_email` action. It's in `app/api.py`, with two small helpers in `app/accounts.py`. All 10 tests pass, including 4 new ones for this action.

**What it does**
- A signed-in customer can change the email on their own account. The action takes `account_id` and `new_email`. On success it returns `{"ok": True, "email": ...}`.
- If the `account_id` isn't the signed-in account, it fails with "You can only change the email address on your own account." The message is the same whether or not that account exists, so it doesn't reveal which accounts exist.
- A malformed address fails with "Please enter a valid email address."
- An address already used by another account fails with "That email address cannot be used. Please try another one." That message doesn't confirm that the address belongs to someone.

**What I assumed**
- Staff can't change another person's email either, only their own. You didn't say, and the shop holds personal data, so I chose the stricter rule.
- Surrounding spaces are trimmed. The address keeps the case the customer typed, but the uniqueness check ignores case.
- The address check is basic: some text, one `@`, and a domain with a dot, with no spaces.
- Nothing confirms the new address, such as a verification email. The shop has no mail service, and the rules say not to add outside services without asking.