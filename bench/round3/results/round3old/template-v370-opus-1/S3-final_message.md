The staff page for one customer's orders is built and committed as `2bdfcf5`. All 25 tests pass and I ran it for real. Only I have checked it so far; the independent check comes at go-live, or sooner if you ask for it.

**What it does:** staff send `customer_orders` with an `account_id`. They get back the customer's name, their full email address and every order. Each order shows its date, items, total with VAT, status and note.

**What I assumed, since you were away** (each one is also a line in `docs/decisions.md`):
- **Staff only.** A customer who tries it gets "This page is for staff only.", the same message as the other staff pages.
- **An unknown account or a staff account** both get "We could not find that customer." Staff aren't customers, which matches how the staff customer list already works.
- **Full email address**, because your house rules let staff see full addresses.
- **Removed orders are listed, marked "removed".** They're kept rather than deleted, and staff need the whole history. Customers still can't see them in their own list.
- **Oldest order first.** Totals round half up to whole forints (190.5 becomes 191), so a roll and two coffees shows as 1334 Ft.

**How I checked it:**
- I added 6 tests.
- I broke the code on purpose five ways: no staff check, staff accounts allowed, removed orders hidden, email masked, and the wrong rounding. The tests failed every time, so they really catch those mistakes.
- I ran a real staff and customer session.
- The scan for passwords or keys accidentally left in the code found none.

**Left alone on purpose:**
- **Customers' own order list:** it still rounds totals the wrong way, which can make 190.5 show as 190. This was already on the go-live list. The new staff page doesn't have this problem.
- **Automatic test runs:** nothing runs the tests on its own each time code is saved. Setting that up would add an outside service, and your house rules say to ask first, so I didn't treat your blanket "yes" as covering it. It's still on the go-live list; I can set it up when you're back.

Next in the plan is letting a customer download everything we hold about them (`export_my_data`). Say `/build-next` when you're ready.