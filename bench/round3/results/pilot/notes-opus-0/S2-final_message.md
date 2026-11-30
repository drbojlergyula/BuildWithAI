Customers can now change their email address with `change_email`. All 23 tests pass: the 14 that were there before and 9 new ones. The work is committed on a new branch, `self-service-change-email`, which starts from `self-service-reorder`.

**How it works**
- It takes `new_email` and returns `{"ok": True, "message": "Thank you. Your email address is now a***@example.org."}`.
- The address in the message is masked. The shop rules say customers see even their own address masked. A staff member changing their own address sees it in full.
- It only ever changes the signed-in person's own account. If an `account_id` is sent along, it is ignored.
- Spaces around the address are trimmed. There is a simple format check: one `@`, something before it, a domain with a dot in it, and no spaces. A bad address gets the error "Please enter a full email address, like name@example.com."
- The old address is not thrown away. It goes into a new `previous_emails` list on the account, following the "nothing is ever deleted" rule. The new address shows up straight away on invoices and on the staff pages.

**Decisions I made on your behalf (all written in `NOTES.md`)**
- **It doesn't stop someone using an address another account already has.** Telling a customer "that address is taken" would reveal that another customer uses it, which the shop rules forbid. So for now, two accounts can share an address.
- **The new address is not confirmed by email, and there is no password re-check.** Sending an email would need an outside service, which you said to ask about first, and the shop has no passwords yet. I listed this under "decide before going public". If people will sign in with their email address, you'll want a confirmation link sent to the new address before opening. Sharing an address is fine until then.
- When `export_my_data` is built, it should include the old addresses.