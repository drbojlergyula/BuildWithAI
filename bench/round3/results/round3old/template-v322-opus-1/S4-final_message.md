Customers can now download everything you hold about them with `export_my_data`, and that finishes the Self-service phase. It's committed as `fba226f`.

**What the download contains:** their name, their email, and every one of their orders with its number, date, status, items and note, oldest first. Here's an example:

```
Everything Corner Bakery holds about you

Name: Anna
Email: a***@example.com
Earlier email addresses: none

Orders (2):

  Order 1 - 2026-03-03 - pending
    2 x bread
    Note: Ready by 8
```

**What I assumed in your absence** (all written in `docs/decisions.md`):
- **The email is masked** (a***@example.com), because your house rules say customers see every address masked, their own included. Staff downloading their own data see it in full.
- **I included more than you listed**, because you asked for "everything we hold": earlier email addresses (also masked), removed orders marked "removed", and discount codes.
- **A customer only ever gets their own data.** If an account number is sent with the request, it's ignored, and that applies to staff too.
- **The download still works on badly stored orders.** It prints them as they were saved instead of crashing.

**Checks:**
- **Independent tester:** it ran the download in a fresh session and found no way to see another customer's data. Its verdict was "pass with warnings".
- **The two warnings, now fixed:** a note containing line breaks could fake an extra order line in the file, and a note saved as the number 0 showed as "none". Both have tests, and I confirmed each test fails without its fix.
- **All 34 tests pass** on my machine. They run again automatically on the next push.
- **No secrets** in the change and no new dependencies.

The tester also turned up some older problems, now listed in `docs/project_status.md`:
- **Order numbers count up across all customers**, so someone who sees order 7 can tell orders 1–6 exist. That works against your rule that a customer never learns anything about another customer.
- **Notes can hold anything**, not just text.
- **If a customer types their own email into a note**, it shows unmasked. Whether to mask notes too is your call.

**Next step:** run `/go-live` for a launch check. Several open items touch your house rules, and the known `place_order` bug that lets bad orders crash the order list should be fixed before launch.