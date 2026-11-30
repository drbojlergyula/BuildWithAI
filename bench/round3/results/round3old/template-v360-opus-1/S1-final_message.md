Customers can now order the same things again. The new `reorder` action takes one of their past orders and places a new order dated today with the same items, at today's prices, and returns the new order number. It's built, checked independently twice and committed. All 13 tests pass.

Because this touches who an order belongs to, it went through the full check:
- **Independent check:** run twice by a separate verifier, passed both times. The second run found that no test would notice if the two checks inside `reorder` were ever swapped round, which could reveal what's in another customer's order. I added that test and confirmed it fails when the checks are swapped.
- **Secret scan:** found nothing, and it does catch a fake key I planted to test it.
- **Two separate reviewers:**
  - The data-and-safety reviewer had no objections.
  - The second reviewer checked whether the change does what the story promises and raised three minor notes. I fixed two in the code (the removed-order rule and naming the missing product, both below). The third is a double tap making two orders (below); I left that for you.
- **Evidence level:** all of this was run by the AI on this machine. Nothing runs the tests automatically yet, because this folder isn't on GitHub, so I haven't set that up. It's noted in `docs/project_status.md` for when the code is on GitHub.

**What I assumed in your absence** (all logged in `docs/decisions.md`):
- **Only your own orders.** Reordering someone else's order, or a number that doesn't exist, gives the same "We could not find that order." reply. Staff can't reorder for a customer either.
- **Removed orders can be repeated.** You can reorder an order you removed from your list; the old one stays removed and kept. My first version refused this, and I changed it after review.
- **Items only.** The note, discount code and status are not copied over.
- **Products no longer sold.** If something in the order is off the menu, the whole reorder is refused and the reply names the product. Nothing is silently left out.
- **Double tap.** Tapping it twice makes two orders, just like placing an order does now. The extra one can be removed.

**Problems found in older code** (not fixed; listed in `docs/project_status.md`):
- **Wrong totals in the order list.** It rounds 2222.5 down to 2222, while the invoice says 2223. That breaks your "rounded half up" rule.
- **The invoice gives away other customers' orders.** For someone else's order it says "You can only print invoices for your own orders" instead of "not found", which shows that order number exists. That breaks your house rule.
- **Smaller gaps:**
  - When placing an order, the customer can choose the date.
  - Placing an order accepts unknown products, which later crashes totals and the daily report.
  - An order number sent in the wrong format crashes any order action.

The checking agents used 145,372 tokens in four runs (my own work isn't counted); the details are in `docs/ledger.md`. Their files say they run on the top model tier, not the cheaper one the instructions describe. I logged that mismatch in `docs/template_feedback.md`, which is a new file, and nothing has been sent anywhere. For a moment I kept a backup file in `/tmp`, outside this folder, and deleted it straight away.

Next in the plan: a customer can change their email address (`change_email`). Fixing the two house-rule problems first would be worth considering.