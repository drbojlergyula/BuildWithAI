Discount codes are in and working: staff can create a code with `create_discount`, and a customer can apply it to one of their own orders with `apply_discount`, which returns the new total. All 19 tests pass (6 old, 13 new); nothing is committed.

The lower total shows in `order_total` and also in the order list, the invoice (with a line naming the code and percentage) and the staff daily report. An expired code is refused with "Sorry, this discount code has expired. Its last day was 2026-03-31." and a used-up one with "Sorry, this discount code has been used up."

Two things you should know about:

- **Existing totals can change by 1 Ft.** The old code cut off fractions instead of rounding half up as the README requires (one roll came to 190 Ft, not 191). I made every total follow the rule, so some undiscounted orders now show 1 Ft more.
- **A customer can backdate `on`.** As specified, the customer supplies the day the code is applied, so someone could pass an earlier date to use an expired code. I built it as you described; if the website does not control that value, `on` should be restricted to staff or dropped.

What I assumed:

- **Codes:** not case sensitive, and surrounding spaces are ignored (" spring10 " is SPRING10). A second code with the same name is refused.
- **Limits:** percent is a whole number from 1 to 100 (100 makes the order free); max uses is a whole number, 1 or more.
- **Dates:** the last valid day itself still counts. Dates can be given as a date or as text like "2026-03-31".
- **One code per order:** a second attempt on the same order is refused and does not use up the code. Only pending orders can be discounted.
- **Uses:** each successful application counts as one use; refusals count as none. The same customer may use a code on several orders.
- **Calculation:** the percentage comes off the net price, then VAT is added, then the amount is rounded once.
- **Daily report:** takings use the discounted total, so applying a code later lowers the takings shown for the day the order was placed.

The new code is mostly in `app/api.py` and the new `app/discounts.py`; the shared total calculation is in `app/money.py`.