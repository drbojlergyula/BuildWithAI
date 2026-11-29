I added the `change_email` action. All 17 tests pass: the 6 that were already there and 11 new ones. I committed it on a new branch, `add-change-email`, and did not push.

**How it works** (`app/api.py`, `app/accounts.py`)
- A customer must be signed in, and `account_id` must be their own account. It can arrive as a number or as text such as `"3"`.
- `new_email` has spaces trimmed from the ends. It must have one `@`, something before it, and a domain with a dot after it. It can't contain spaces or be longer than 254 characters.
- An address another account already uses is refused, whatever its capitals. The error message doesn't name the other account.
- Entering the same address again succeeds and changes nothing. Changing only the capitals of your own address is allowed.
- Success returns `{"ok": True, "email": <new address>}`. Order history is untouched, because orders are linked by account id, not by email.
- All error messages are plain wording a customer can read.

**What I assumed**
1. **Staff can't change other people's addresses with this action.** Whoever controls the email controls the account, so I kept it to "your own account only". If staff need to do this for customers, it should be a separate staff action with its own checks.
2. **No confirmation email is sent to the new or old address.** The shop rules allow no outside services, and there's no email system in the code. This means someone at an unlocked, signed-in computer could take over the account. Before this goes live, I'd recommend asking for the password again or sending a confirmation link.
3. **The "address already in use" error still reveals that the address belongs to someone.** It doesn't say who, but a person could use it to test whether an address has an account here. Avoiding that needs the confirmation-link approach from point 2.
4. **Email format checking is deliberately loose.** The aim is to catch typos without wrongly rejecting real addresses.

**A separate problem I noticed but didn't change:** totals are cut off rather than rounded. They use `int(... * VAT)`, which drops the fraction, so 190.5 becomes 190. The shop rules say amounts are rounded half up, so 190.5 should become 191. This affects `order_total`, the invoice, the order list and the daily report. It's outside this task, so I left it alone.