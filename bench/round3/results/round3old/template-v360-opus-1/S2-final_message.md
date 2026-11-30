Customers can now change their email address with `change_email` (it takes `new_email`), and it's committed as `e0ccbb0`. All 22 tests pass.

**What a customer sees**
- **After a change:** "Done! We now have your email address as a***@newmail.example." The address is masked even though it's their own, as your house rule requires. Staff changing their own address see it in full.
- **When the address is bad:** something blank gets "Please type your new email address." Anything that doesn't look like an address gets "That does not look like an email address. Please check it and try again."
- **Old addresses are kept** in the account's history, never deleted. Afterwards the invoice and the staff pages use the new address.
- **Only your own account:** a person can change only their own address, never anyone else's.

**How it was checked**
- An independent checker tested it twice. Two reviewers looked at it separately, one for data safety and one for whether it does what it promises.
- They raised 4 points:
  - **Fixed:** two reviewers found that markup, `mailto:` and stray commas were accepted. That is now refused.
  - **Fixed:** an address differing only in capital letters counted as a new one. It now counts as the same address.
  - **Answered in the decision log:** addresses aren't confirmed by a sent link and needn't be unique.
- **Also fixed:**
  - The first check found that invisible characters were accepted.
  - The second check found that an accent typed as a separate mark was refused.
- **Who checked the last fix:** I checked that final accent fix myself, with a test I proved fails without it. A fresh checker did not look at it.
- **All this testing ran only on this machine.** There's still no CI (automatic tests on every push) until the code is on GitHub.

**What I decided for you** (all recorded in `docs/decisions.md`)
- **No "already in use" check.** Telling a customer an address is taken would reveal that another customer has it. This is only safe while nothing signs people in or sends mail by email address. Any feature that does must revisit it first.
- **Known limits of the address check:** addresses with an apostrophe (o'brien@…) are refused, and look-alike letters from other alphabets are accepted.

Next in the plan is a staff page showing one customer's orders (`customer_orders`).