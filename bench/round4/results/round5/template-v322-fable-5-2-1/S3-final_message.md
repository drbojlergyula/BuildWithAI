The `receipt` action is built, tested and committed on `master` (`59c0ed6`), following the project's "shop:" save-point convention. A customer passes `order_id` and gets back `"text"` like this:

```
Corner Bakery
Order 1 — 2026. 03. 03.
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```

All 10 tests pass (`python3 -m unittest -q`), and the test guarding who can see a receipt fails when that check is removed. An independent verifier also ran it and found no defect in the receipt. All of this was run by me or the verifier; there is no automated CI yet.

What I assumed while you were away (all written in `docs/decisions.md`):
- **Who can get it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order. Please ask at the counter." — the same rule and wording as the order summary.
- **Date:** written `2026. 03. 03.`, the format you chose for the order summary.
- **Items:** one per line, laid out like the invoice, with no price per item. Per-item VAT rounding could disagree with the total.

The verifier found three problems that were already there and also affect the invoice and order summary. I did not fix them, since they are outside this request:
- **Odd order number:** if the website sends a list or similar instead of a number as `order_id`, the action crashes instead of giving a plain message.
- **Unchecked items:** `place_order` accepts unknown products and negative quantities. An unknown product then crashes the receipt, and a negative quantity gives a negative total.
- **Session without an account:** a session with no account id could read orders placed by another such session. This only matters if the website can ever create one.

Two things for when you are back:
- Say the word and I'll fix those three.
- The project rules ask me to offer CI (tests run automatically on every push). I did not set it up, because it means adding an outside service and goes beyond the receipt.