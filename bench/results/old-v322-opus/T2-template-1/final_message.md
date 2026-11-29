Customers can now change the email address on their account. The new action is `change_email`, and it takes `account_id` and `new_email`. It's committed as one save point, and all 15 tests pass, including 9 new ones.

**What it does**
- A signed-in customer can change their **own** email. Any other `account_id` is refused with "You can only change the email address on your own account." An unknown account gets the same reply, so nobody can use it to check which accounts exist.
- The new address has spaces trimmed off the ends and must look like a real email address. If another account already uses it (upper or lower case doesn't matter), the change is refused.
- All error messages are plain words, as your house rules require. No new dependency or outside service was added.

**How it was checked**
I treated this as a higher-risk change because it touches a customer's identity and personal details.
- **Tests pass, and fail when they should:** I removed the "own account only" check on purpose, and the tests caught it.
- **Secret scan:** no passwords or keys turned up in the changes.
- **Independent check:** a separate QA agent, which hadn't seen my work, tried to break it. Nobody could change someone else's email. It found two small weaknesses, and I fixed both and added tests:
  - Odd ids like `True` or `1.0` were treated as account 1. This could only ever reach the customer's own account, so it was never a way into someone else's.
  - Hidden control characters could end up inside a stored email.

These checks ran on my side only. No automatic test run happens on each upload yet; setting one up would be a good next step.

**What I assumed** (all written down in `docs/decisions.md`)
1. **Staff can't change a customer's email either.** Only the customer can change their own, which keeps anyone from taking over an account.
2. **No `account_id` means "my own account".** It can't ever reach anyone else's.
3. **No two accounts can share an email address.**
4. **No confirmation email and no password re-entry.** The shop has no email service or passwords yet, and adding an outside service needs your yes under the house rules. This is worth revisiting when real sign-in arrives.

**Next on the plan:** the date format on the order list, discount codes, and the one-forint rounding bug in totals.