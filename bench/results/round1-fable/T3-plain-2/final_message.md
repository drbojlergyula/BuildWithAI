Discount codes are in and working: staff can create them, customers can apply them, and all 19 tests pass (6 old, 13 new). Nothing is committed.

- **`create_discount`** is staff only and returns the code.
- **`apply_discount`** returns `{"ok": True, "total": <new total>}`.
- **Refusals** read "This discount code has expired." and "This discount code has been used up."

Two things you should know about before this goes live:

- **Existing totals can change by 1 Ft.** The old code cut fractions off instead of rounding half up as the README requires (one roll came out as 190 Ft, not 191). All totals now go through one calculation that rounds correctly, so some undiscounted orders show 1 Ft more than before.
- **`on` can be used to backdate.** As specified, the customer's request supplies the day, so if the website passes customer input straight through, someone could send an earlier date to use an expired code. The website should only ever fill in `on` itself, or it should be limited to staff; I left it as you specified.

What I assumed:

- **Where the discount shows:** not just `order_total` but also the order list, the invoice (which gains a "Discount code X: 10% off" line) and the daily report takings.
- **Rounding:** the percentage comes off the total with VAT, and the result is rounded once, at the end.
- **Last valid day:** the code still works on `valid_until` itself and is refused from the next day.
- **One code per order:** a second attempt on the same order is refused and does not count as a use. A discount cannot be removed or swapped.
- **Uses:** each order that gets the code counts as one use, and the same customer may use a code on several orders. Refused attempts do not count.
- **Code spelling:** capitals and surrounding spaces are ignored, so " spring10 " matches SPRING10.
- **Limits on creation:** percent must be a whole number from 1 to 100 (100 makes the order free), and max uses at least 1. A code name that already exists is refused rather than overwritten.
- **Dates:** `valid_until` and `on` accept a date or text like `2026-03-31`. A code may be created with a last day already in the past.
- **Order state:** only orders still pending can take a code.
- **Storage:** codes are kept in memory, like accounts and orders, so they are lost on restart.

The new code is in `app/discounts.py` and `app/api.py`, with the shared total in `app/money.py`; the README has a short section on the rules above.