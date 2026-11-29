Discount codes are built, tested and committed (`8e75ad1`). There is one open question for you, below.

**What works now**
- **Creating codes:** only staff can use `create_discount`, with a code, a percentage, a last valid day and a maximum number of uses. Customers and signed-out visitors are refused.
- **Applying codes:** a customer uses `apply_discount` on one of their own orders. It returns the new total, and from then on the lower total shows in `order_total`, the order list, the invoice and the staff daily takings. A code can't be applied to someone else's order.
- **Refusals:** expired, used-up and unknown codes get a friendly message, for example "Sorry, that discount code ran out on 31 March 2026." or "Sorry, that discount code has been used up."
- **Rounding:** discounted totals follow your rule of whole forints, rounded half up (190.5 → 191).

**How it was checked**
- The tests pass: 28 in total, 22 of them new.
- I broke the code on purpose five ways (rounding, ownership, expiry, use limit, staff-only), and the tests caught every one.
- The scan for passwords or keys accidentally left in the code found nothing.
- An independent checker passed it twice, before and after fixes.
- Two separate reviewers looked for problems. They raised 7: I fixed 3, 3 are minor notes for later, and 1 is for you.

All of this was run here in this session. None has been confirmed by an automatic online check yet (see "Also added").

**Your decision:** `apply_discount` trusts the `on` date the customer sends. A customer who sends an earlier date can use an expired code. I kept it exactly as you described it. The fix would be to let only staff set `on`, or to refuse dates earlier than today. Until you decide, the website should never let a customer choose that date. It's the OPEN line at the top of `docs/decisions.md`.

**What I assumed** (all recorded in `docs/decisions.md`)
- One code per order.
- The percentage is a whole number from 1 to 100, so 100 makes the order free.
- The last valid day still counts.
- A use is counted only when the code is actually applied.
- Codes work in any upper or lower case and can only use letters, numbers and dashes, up to 30 characters.
- The invoice gets a "Discount code X: N% off" line.
- Staff can't apply codes on a customer's behalf.

**Also added**
- An automatic check that runs the tests on every push (your "yes" covered this). It needs the project to be on GitHub, and this repo isn't connected to GitHub yet, so it hasn't run.
- I fixed an old crash: an odd order number, such as a list, used to crash the order pages. It is now treated as "not found".

**Worth knowing:** until the separate rounding fix is done, orders without a discount are still rounded down. That can make a 1 Ft difference compared with discounted orders. All totals now go through one place, so that fix is a one-line change.

Next in the plan: that rounding fix ("one forint less"). Say `/build-next` when you're ready.