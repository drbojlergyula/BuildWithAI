Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/lessons.md`

**Fixed.** An order with a quantity like -2, 0 or 1.5 is now refused. The customer sees: "Each item needs a whole number of at least 1. Please check your order."

- **Cause:** The shop checked that an order had at least one item, but never checked the quantities. So -2 rolls went through with a total of -381 Ft. 0 and 1.5 also went through, and so did a yes/no value, which counted as 1.
- **Fix:** Before an order is saved, every quantity has to be a whole number of 1 or more. If any line fails, the whole order is refused, so nothing is saved halfway.
- **Checked:** I placed the bad orders before the fix and saw them go through, including the -381 Ft total. After the fix they are all refused, and a normal order of 3 rolls still works. I added a test for this, and all 10 tests pass.
- **Saved:** Committed as `shop: refuse orders whose quantities are not whole numbers above zero`. I also added a line to the lessons file: always check numbers customers send.

**What I assumed** (also written in `docs/decisions.md`):
- 2.0 and "3" written as text are refused too, not quietly turned into 2 or 3.
- There is no upper limit on how many of something a customer can order.
- The refusal message doesn't end with "Please ask at the counter." Your rule about that line was only for the order summary.

**Worth knowing:**
- Orders are kept only while the shop is running, so I had nothing saved to clean up. If yesterday's -2 order is still showing somewhere, staff should cancel it by hand.
- **A second bug I left alone:** an order for a product the shop doesn't sell (say "pizza") makes the shop crash instead of showing a friendly message. To keep this fix small and easy to review, I didn't fix it. Just say the word and I'll fix it the same way.