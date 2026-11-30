The staff customer list is built and committed: staff can open `list_customers` and see each customer's name, masked email (`a***@example.com`) and number of orders. It was checked by this session only; the independent check comes at go-live or when you ask.

What I ran:
- **Tests:** all 16 pass (`python3 -m unittest -q`), three of them new.
- **Broken on purpose:** showing the full email made the tests fail, and so did switching off the staff check.
- **Real flow:** a staff member gets the list with `a***@example.com`; a customer gets "This page is for staff only."
- **Secret scan of the change:** no matches.

What I assumed while you were away (all written in `docs/decisions.md`):
- **Who is listed:** customers only, not staff accounts.
- **Order count:** every order the customer placed, including ones they removed from their own list — the same way the daily report counts them.
- **Order of the list:** by name, A to Z, showing exactly name, email and orders.
- **Broken email addresses:** an address with no name before the @, or no domain, is shown as `***`.

No CI was added: it needs a code-hosting account, which is an outside service, so that offer still stands.

That was the last story in the Phase 2 plan. Three stories now sit on the awaiting-independent-check list (order notes, remove an order, staff customer list). Next is your call: ask for the independent check, run `/go-live`, or add something with `/new-feature`.