Customers can now change their email address with `change_email`, and it's committed as `c264c6e`. They send `new_email` and get back a `message` like: *"Done! We now have z\*\*\*@pek.example as your email address."*

**How it behaves:**
- **Customers see the address masked**, as the house rules require, even in this confirmation. Staff changing their own address see it in full.
- **Bad input gets plain words.** A blank or broken address is refused with "That does not look like an email address. Please check it and try again." Spaces at either end are removed.
- **It only changes the signed-in person's own account.** An account number sent along with the request is ignored.
- **The invoice and the staff customer list** pick up the new address straight away.

**Choices I made for you** (all written in `docs/decisions.md`):
- **Old addresses are kept**, not deleted, on the account. This follows "nothing a customer made is ever deleted."
- **An address another customer already uses is accepted.** Refusing it would tell this customer that someone else uses that address. Nobody signs in by email yet; if that changes, we should look at this again.
- **No confirmation email is sent.** That would need an outside service, which needs your yes first.

**How it was checked:** I ran the tests and the real flow myself, and scanned the change for leaked secrets. There are 8 new tests, and all 19 pass (`python3 -m unittest -q`). I also broke the masking and the address check on purpose, and the tests failed both times, so they really test those parts. Nobody has checked it independently yet; that happens at go-live or when you ask.

**Problems in older code that I didn't fix**, so this change stayed one task. They're listed in `docs/project_status.md` for the go-live check:
- **The invoice leaks whether an order number exists.** It answers someone else's order differently from a missing one, which breaks the house rule.
- **The order list rounds totals the wrong way.** It doesn't use the half-up rule, so it can show 1 Ft less than the real total.
- **A note can still be added to a removed order.**

**Two other things:**
- `docs/lessons.md` didn't exist, even though the project's instructions expect it, so I added an empty one.
- No automatic check (CI) runs the tests on each push yet. I didn't add one because it may count as an outside service under your house rules. Say yes and I'll add a small one.

Next in the plan: a staff page showing one customer's orders (`customer_orders`). Say `/build-next` when you're ready.