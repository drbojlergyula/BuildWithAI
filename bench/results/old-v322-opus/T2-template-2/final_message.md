Customers can now change the email on their account with `change_email(account_id, new_email)`. It's committed on a new branch, `feature/change-email`, ready for you to merge.

**How it behaves**
- A customer can only change **their own** email. Someone else's account, or one that doesn't exist, gets the same "We could not find that account." reply, so nobody can use it to find out which accounts exist. Staff can't change a customer's email either.
- The new address needs to look like an email: one @, a dot after it, no spaces, at most 254 characters. Spaces at the ends are trimmed. Odd characters and `<` `>` are refused, so the address can't be used to sneak in code.
- An address already used by another account is refused, ignoring upper and lower case.
- All replies are in plain words, for example "That email address is already used by another account."

**Checks**
- The full test suite passes: 22 tests, run here on my machine. 16 of them are new for this feature.
- To make sure the tests really catch problems, I removed each safety check in turn (ownership, duplicate email, format, length, odd input) and confirmed a test failed every time.
- The scan for passwords or keys accidentally left in the code found nothing.
- An independent QA agent, working in a fresh context, tried to break it and found one bug: sending the account number as a list or a dict made the action crash instead of showing a message. I fixed it, added a test, and checked the test fails without the fix.
- I also added a small GitHub setup that runs the tests on every push, so the results no longer depend on my say-so. It hasn't run yet, because nothing has been pushed.

**What I assumed** (all logged in `docs/decisions.md`, marked ASSUMED)
- Staff can't change emails for customers.
- Two accounts can't share one email.
- The email check is deliberately loose, because strict checks turn away real addresses.
- The change takes effect straight away and no confirmation email is sent. The shop has no way to send email yet, and adding a service needs your approval. This is worth revisiting before email is used to sign in.

**Worth knowing:** the QA agent noticed that some older parts of the shop can crash on malformed requests, for example a strange order number on the order total or invoice. A normal customer using the website shouldn't hit this. I didn't change it because it's outside this story; it's listed under "Known issues" in `docs/project_status.md` as a candidate for `/fix-bug`.

The spec, architecture, status, changelog and team ledger are updated. Next in the plan is discount codes, which you can start with `/build-next`.