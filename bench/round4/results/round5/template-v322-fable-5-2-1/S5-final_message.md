The pick-up reminder is built and saved (commit `e8c1de0`). A customer asking for `reminder` with their `order_id` gets back:

> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft

All 18 tests pass (`python3 -m unittest -q`), and the diff has no secrets in it. An independent QA pass found one defect, which I fixed. All of this ran in this session only — there is still no automated check on push.

**What I assumed while you were away** (all recorded in `docs/decisions.md`):
- **Wording:** one short line, as above. "That date" is the day the order was placed, written the shop's way, with no customer name and no item list.
- **Who can get it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order. Please ask at the counter." — the same rule as the receipt.
- **Nothing is sent:** the action only returns the text for the website to show. Sending an email or SMS would need an outside service, which your house rules forbid without asking.
- **Any order qualifies:** every order is "pending" today and nothing marks one as collected. Once collecting exists, collected orders should stop getting reminders.

**One thing beyond what you asked:** QA found that an order number that isn't a number (a list, say) caused a technical error instead of a plain message. The same was true of the invoice, total, summary and receipt. I fixed it in the one shared place, so anything that is not a whole number now gets the usual "We could not find that order" message, and added a test for it.

**Still open:**
- The weak spot already noted in the project status (an order saved with something other than a plain date as its day) is unchanged.
- I did not set up the automated check on push. It would mean using an outside service, so I left it for you to decide: say the word and I'll add it.