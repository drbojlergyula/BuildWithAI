Customers can now change their email address. The `change_email` action takes `new_email` and replies, for example: *"Done! We now have a\*\*\*@example.org as your email address."* All 26 tests pass, and the work is committed locally as `c749876`. I haven't pushed it, so the automatic test run (CI) hasn't run on it yet.

**How it behaves**
- **Masking:** customers see the address masked, their own included, as the house rules require. Staff see it in full.
- **Old addresses are kept:** each previous address is stored once, so switching back and forth doesn't grow the list.
- **Typing and pasting:** spaces and invisible characters copied around a pasted address are trimmed. A change in capitals alone (like a phone capitalising the first letter) counts as no change. Real addresses such as `o'brien@…` are accepted.
- **Bad input:** a mistyped address gets a plain-words refusal and nothing changes.
- **Other people's accounts:** a session can only ever change its own account.

**How it was checked**
- One independent check, two separate reviewers, then a re-check, all of which ran the code themselves except the two reviewers, who only read it.
- The reviewers found two real problems, now fixed: addresses with apostrophes were refused, and a change only in capitals was recorded as a new address. The checks also caught some smaller ones, all fixed.
- I confirmed the new tests fail when each fix is undone.

**Assumptions I made because you were away** (all in `docs/decisions.md`)
- The new address takes effect straight away, with no confirmation email. Sending email would need an outside service, which your house rules say to ask about first.
- If someone enters an address another customer already uses, it's accepted with the normal reply. Saying "already taken" would tell them something about another customer.
- Staff can change only their own address with this action, not a customer's.

**Things you should know** (added as follow-ups in `docs/project_status.md`)
- Because customers see their own address masked and no confirmation email is sent, they can't spot a typo before the @. A confirmation email would fix that, but it means adding an outside service.
- Two accounts can now share an address, and near-identical spellings are stored separately. This must be sorted out before anyone can sign in or reset a password by email.
- The next-but-one story, "download everything we hold about me", will clash with the masking rule, since the download would show their full address. That needs your decision when we start it.

Next in the plan is the staff page showing one customer's orders (`customer_orders`). Say `/build-next` when you're ready.