Discount codes are in. All 25 tests pass: the 6 that were already there, plus 19 new ones in `tests/test_discounts.py`. The work is committed on a new branch, `discount-codes`, and is not pushed.

**What it does**
- **`create_discount`** (staff only) takes `code`, `percent`, `valid_until` and `max_uses`. Bad input gets a plain message, for example a percent of 0, an unreadable date, or a code that already exists.
- **`apply_discount`** takes `order_id`, `code` and optionally `on` (today if left out). It returns `{"ok": True, "total": …}`. After that, `order_total` shows the lower total, and so do the order list, the invoice (which also names the code) and the staff daily report.
- **Refusals**: an expired code gets "Sorry, the discount code SPRING10 expired on 2026-03-31." A used-up code gets "…has already been used as many times as allowed." An unknown code gets "We do not recognise that discount code…" A refused attempt doesn't count as a use.

**One fix outside the feature:** every total used to be cut down instead of rounded half up as the README requires, so a single roll showed 190 Ft instead of 191 Ft. All totals now go through one helper in `app/money.py` that rounds correctly. Some existing totals may now show 1 Ft more.

**Decision for you:** as you asked, the customer can pass `on`. But if the website fills it from what the customer sends, they can backdate an expired code and still use it. I left it as you specified and added a warning to the README. The safer option is to accept `on` only from staff or tests and always use today for customers. That's a two-line change if you want it.

**What I assumed**
- The last valid day still counts; the code stops working the day after.
- The percent is a whole number from 1 to 100 (100 makes the order free). It comes off the total including VAT, rounded once at the end.
- Codes ignore upper/lower case and spaces, and two codes can't have the same name.
- Each order can have only one code, and only while it is still "pending". The same customer can use a code on several orders until it runs out.
- Only the customer who owns the order can apply a code. Someone else's order gets the usual "We could not find that order."
- Each order keeps the percent it got when the code was applied, ready for if codes can be edited later.

I also added a "Discount codes" section to the README that describes all of this.