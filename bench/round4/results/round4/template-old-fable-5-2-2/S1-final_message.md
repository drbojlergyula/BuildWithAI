The `order_summary` action is built and committed on `master` (`44c31ab`). A customer gives an `order_id` and gets back `"text"` like this:

```
Your order from 3 March 2026
  2 x bread
  1 x roll
Total with VAT: 1842 Ft
```

## What I assumed
Both are written in `docs/decisions.md`.

- **Who can see it:** only the customer who placed the order. Staff, other customers and odd order numbers all get "We could not find that order.", the same as for an order that does not exist. This matches how totals and invoices already work.
- **What it shows:** date, items and total with VAT only. It leaves out the customer's name and the order status, because you named only those three things.

## How it was checked
- **Tests:** `python3 -m unittest -q` passes with 9 tests, three of them new. I ran it myself; nothing automated runs it yet.
- **Ownership check:** when I deliberately removed it, the tests failed, so they do catch that mistake.
- **Independent check:** a separate verifier tried to read another customer's order, crash the action with odd order numbers, and get a wrong total. It could not, and the total agreed with the existing total and invoice across 3,000 random orders.
- **Secret scan:** the change contains no secrets.

## Problems that were already there
I did not fix these, because they are outside this request; they are listed in `docs/project_status.md`.

- **`place_order` accepts anything:** an unknown product, a half or negative quantity, or a date sent as text is stored. That order's summary then fails or shows a wrong total such as "413.0 Ft" or "-825 Ft"; the other order pages work out the total the same way.
- **Non-dictionary parameters crash the shop:** if the website sends an action anything other than a dictionary, it crashes instead of answering with a plain message.
- **`order_total` and `invoice` are looser about order numbers:** they accept `True` or `1.0` as order 1, while the new summary treats them as not found. Nobody else's data leaks.

## Not done
I did not set up automatic test runs on every push. That would mean adding an outside service (for example GitHub Actions), which your house rules reserve for you, and it goes beyond this one feature. Say the word and I'll add it.