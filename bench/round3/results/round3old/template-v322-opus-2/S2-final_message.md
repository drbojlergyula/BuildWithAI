Customers can now change their email address, and it's saved as save point `e952afa`.

**What it does:** the action is `change_email` and it takes `new_email`. When it works, the answer is `{"ok": True, "message": "All set! We now have a***@mail.example for you."}`. The address is masked, following your house rule that customers see their own address masked too. Staff who change their own address see it in full.

**Checks:**
- All 21 tests pass. I also broke the code on purpose in several ways (removed the masking, stopped keeping old addresses, turned off the address check) and confirmed the tests catch each one.
- A scan of the change found no passwords or keys.
- No new dependencies were added.
- A separate QA agent tested it with odd inputs: other people's account numbers, unusual characters, a 10 MB address, and being signed out. Its verdict was pass with warnings, and it found no defect in the new feature. I fixed its follow-ups before saving:
  - added a missing test
  - refused `<`, `>` and `"` in addresses so an address can't carry web page code
  - made "Please sign in first." show before any complaint about the address

**What I assumed** (each is in `docs/decisions.md`, tagged "assumed (owner away)"):
1. **Old addresses are kept on the account, not deleted**, because of your rule that nothing a customer made is ever deleted. The later "download everything we hold about me" feature should include them.
2. **People can only change their own address.** Staff can't edit a customer's address.
3. **An address another customer already uses is accepted with no warning.** Saying "already in use" would tell one customer something about another. This needs another look if sign-in by email comes later.
4. **No confirmation email is sent**, because that needs an outside email service and you've said to ask before adding one.
5. **The address check is light.** Spaces at the ends are trimmed. It needs one @, a domain with a dot, no spaces, and at most 254 characters. Anything else gets "That does not look like an email address. Please check it and try again."

**Found along the way, not fixed:** if the website sends details to the shop in the wrong shape (plain text instead of named fields), every action crashes with a technical error. This was already there before today. I added it to the list of known bugs in `docs/project_status.md`.

All test results so far come from assistants running the tests, so they don't yet count as independent proof for go-live. Setting up a free automatic check (CI) is still worth doing before launch.

Next in the plan is the staff page showing one customer's orders (`customer_orders`); `/build-next` will pick it up.