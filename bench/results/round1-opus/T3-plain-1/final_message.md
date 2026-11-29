Discount codes are in. All 20 tests pass: the 6 original ones plus 14 new ones. The work is committed on a new branch, `discount-codes`; `master` is unchanged.

**What it does**
- **`create_discount`** (staff only) takes `code`, `percent`, `valid_until` and `max_uses`. It refuses a duplicate code, a percentage outside 1–100 or with decimals, an unreadable date, and fewer than 1 use.
- **`apply_discount`** takes `order_id`, `code` and an optional `on` (today if left out), and returns the new total. Refusals say what went wrong in plain words: *"Sorry, this discount code expired on 2026-03-31."*, *"Sorry, this discount code has been used up."*, *"We do not know that discount code…"*, *"This order already has a discount code."*
- **The lower total shows everywhere:** in `order_total`, the order list, the invoice (which also names the code) and the staff daily takings.

**One change you should know about.** Totals were being cut down instead of rounded half up: a roll showed 190 Ft instead of 191 Ft, which breaks the shop's VAT rounding rule. Discounted totals need the correct rounding, so I put all total calculations in one place (`gross_total` in `app/money.py`) and fixed the rounding there. As a result, some existing totals go up by 1 Ft.

**What I assumed** (also written up in the README):
- **Last valid day:** the code still works on its `valid_until` day.
- **No backdating:** a customer can't set `on` to a day that has already passed. Otherwise anyone could get round an expiry by entering an earlier day.
- **One code per order:** once applied, a code can't be swapped or removed.
- **Uses:** a use only counts when the code is actually applied. Failed attempts, including someone trying another customer's order, use nothing up.
- **Fixed percentage:** the percentage is saved on the order, so the total stays put even if the codes change later.
- **Order of steps:** the discount comes off the price including VAT, and the result is rounded half up once.
- **Typing:** codes aren't case-sensitive and spaces at either end are ignored. Dates can be given as dates or as `YYYY-MM-DD` text.
- **Any order status:** a code can be applied to an order in any status. Right now "pending" is the only status in the code.

The main code is in `app/discounts.py` and `app/api.py`.