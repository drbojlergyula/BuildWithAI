Customers can now change their email address. I committed it locally as `3b6b36a` and didn't push, because you asked me to work only inside this folder. That also means the automatic test run on GitHub hasn't checked it yet.

**How it works:** `change_email` takes `new_email` and changes the address of whoever is signed in. The answer looks like `{"ok": True, "message": "Done! We now have a***@example.com as your email address."}`. Staff changing their own address see it in full. Something that doesn't look like an email address gets: "That does not look like an email address. Please check it and try again."

**Checks:**
- **Tests:** all 18 pass, 7 of them new. I deliberately broke the address check, the masking and the keeping of old addresses one at a time, and the tests caught each one.
- **Secret scan:** found nothing in the change. I also confirmed it catches planted fake keys.
- **Independent check:** the build-verifier ran in a fresh context and gave PASS WITH WARNINGS. Its first warning was that invisible characters were accepted, which could disguise an address or spoil the masking. I fixed that and added tests for it.

**What I assumed** (all written down in `docs/decisions.md`):
- **Old addresses are kept, not overwritten.** This follows the house rule that nothing a customer made is deleted, and it will be useful for `export_my_data` later.
- **No check for an address another account already uses.** Answering "already in use" would tell a customer that another customer has that address. Two accounts can now share one address, which is harmless today because nobody signs in by email. It must be revisited before email sign-in or password reset is added.
- **Only your own address can be changed.** Staff can't change a customer's address.
- **Spaces around the address are trimmed.** Sending the same address again simply succeeds.

**Problems that were there before this change**, added to "Found along the way" in `docs/project_status.md`:
- If the website sends the request details in the wrong shape (for example a list), every action breaks with a technical error. One fix in `handle()` would cover all of them.
- The shared-address issue above, so it isn't forgotten.

Next in the plan: the staff page showing one customer's orders (`customer_orders`). Say `/build-next` when you're ready.